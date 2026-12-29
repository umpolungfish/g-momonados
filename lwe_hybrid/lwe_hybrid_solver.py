#!/usr/bin/env python3
"""
lwe_hybrid_solver.py
Full-function Hybrid Lattice Solver:
  Dual BKZ-beta (arbitrary full-rank submatrix)
  + Multi-Arm FSPLIT + Chunked CUDA/NumPy SIXTEEN_3 Crowley Sieve
  + FFUSE Primal BKZ Babai + Local Perturbation Recovery
  + Lean 4 Witness Emission.

Augmented Version Features:
  - Structured logging & granular phase metrics tracking
  - Dataclass configuration validation
  - Graceful tqdm integration for progress bars
  - Enhanced type hinting, docstrings, and CLI flags
  - Robust directory handling for Lean 4 witness emission
"""
import argparse
import ctypes
import itertools
import json
import logging
import math
import os
import sys
import time
from dataclasses import dataclass
from typing import List, Optional, Tuple
import numpy as np

# Optional tqdm for progress bars
try:
    from tqdm import tqdm
except ImportError:
    def tqdm(iterable, *args, **kwargs):
        return iterable

# =============================================================================
# Logging Setup
# =============================================================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger("lwe_hybrid_solver")


@dataclass
class HybridConfig:
    q: int = 3329
    secret_bound: int = 1        # alphabet {-B_s, ..., +B_s} -> radix = 2*B_s + 1
    error_bound: int = 2         # full L_inf bound for FFUSE validation
    sigma_e_nom: float = 0.75    # nominal per-coord noise std dev
    bkz_block_size: int = 20
    d_enum: int = 0              # 0 = auto-select via Gaussian heuristic + gpu_budget
    m_dual: int = 16             # number of linearly independent short dual rows to keep
    nom_sigma_mult: float = 1.45
    crowley_mult: float = 2.0
    max_crowley_frac: float = 0.65
    tier2_max_rows: int = 2        # max sparse-overflow (tier-2) rows per survivor
    tier2_ext_mult: float = 1.5    # beta_ext = ceil(tier2_ext_mult * beta_crowley)
    ring_n: int = 0                # >0: negacyclic block size for dual shift expansion
    gpu_budget_states: int = 2_000_000
    chunk_size: int = 4_194_304
    cuda_lib_path: str = "./liblwe_hybrid.so"

    def __post_init__(self):
        if self.q <= 0:
            raise ValueError("q must be a positive integer")
        if self.secret_bound < 0:
            raise ValueError("secret_bound must be non-negative")
        if self.error_bound < 0:
            raise ValueError("error_bound must be non-negative")
        if self.bkz_block_size < 2:
            raise ValueError("bkz_block_size must be >= 2")
        if self.ring_n < 0:
            raise ValueError("ring_n must be non-negative")


@dataclass
class HybridSolution:
    s: np.ndarray
    e: np.ndarray
    d_red: int
    d_enum: int
    state_mask: int
    crowley_hits: int
    tier2_hits: int
    zfc_survivors: int
    sixteen3_survivors: int
    elapsed_sec: float


@dataclass
class SolverMetrics:
    dual_bkz_sec: float = 0.0
    primal_bkz_sec: float = 0.0
    table_build_sec: float = 0.0
    sweep_sec: float = 0.0
    babai_sec: float = 0.0
    total_sec: float = 0.0
    
    def log_summary(self) -> None:
        logger.info("--- Solver Metrics Summary ---")
        logger.info(f"Dual BKZ Time:   {self.dual_bkz_sec:7.3f}s")
        logger.info(f"Primal BKZ Time: {self.primal_bkz_sec:7.3f}s")
        logger.info(f"Table Build Time:{self.table_build_sec:7.3f}s")
        logger.info(f"Sweep Time:      {self.sweep_sec:7.3f}s")
        logger.info(f"Babai Time:      {self.babai_sec:7.3f}s")
        logger.info(f"Total Time:      {self.total_sec:7.3f}s")
        logger.info("------------------------------")


def cmod(x: np.ndarray, q: int) -> np.ndarray:
    """Centered modulo reduction mapping to [-q/2, q/2)."""
    r = np.mod(x, q)
    return np.where(r > q // 2, r - q, r)


def mod_inv(a: int, q: int) -> int:
    return pow(int(a % q), -1, int(q))


# =============================================================================
# 1. General F_q Pivoting & Dual / Primal q-ary Lattice Builders
# =============================================================================

def fq_rref_pivots(M_in: np.ndarray, q: int) -> Tuple[np.ndarray, List[int]]:
    """Full-pivoted Gauss-Jordan RREF over F_q; returns (RREF, pivot_col_indices)."""
    M = np.mod(M_in.copy(), q)
    rows, cols = M.shape
    pivs: List[int] = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.where(M[r:, c] != 0)[0]
        if nz.size == 0:
            continue
        p = r + int(nz[0])
        if p != r:
            M[[r, p]] = M[[p, r]]
        inv_p = mod_inv(int(M[r, c]), q)
        M[r] = (M[r] * inv_p) % q
        for i in range(rows):
            if i != r and M[i, c] != 0:
                M[i] = (M[i] - M[i, c] * M[r]) % q
        pivs.append(c)
        r += 1
    return M, pivs


def build_dual_qary_basis(A1: np.ndarray, q: int) -> Tuple[np.ndarray, List[int]]:
    """
    Exact Z-basis of Lambda_q^perp(A1) = { y in Z^m : y^T A1 = 0 mod q }
    for ANY A1 (m x d1), selecting an invertible rank-r row subset automatically.
    """
    m, d1 = A1.shape
    rref_AT, piv_rows = fq_rref_pivots(A1.T, q)
    rk = len(piv_rows)
    piv_set = set(piv_rows)
    free_rows = [i for i in range(m) if i not in piv_set]

    basis: List[np.ndarray] = []
    for pr in piv_rows:
        v = np.zeros(m, dtype=np.int64)
        v[pr] = q
        basis.append(v)

    for j in free_rows:
        v = np.zeros(m, dtype=np.int64)
        for k, pr in enumerate(piv_rows):
            v[pr] = int(cmod(-rref_AT[k, j], q))
        v[j] = 1
        basis.append(v)

    B_dual = np.vstack(basis)
    assert B_dual.shape == (m, m)
    assert np.all((B_dual @ A1) % q == 0)
    return B_dual, piv_rows


def fq_matrix_inverse(M_in: np.ndarray, q: int) -> np.ndarray:
    """Inverse of a square matrix over F_q by Gauss-Jordan on [M | I]."""
    n = M_in.shape[0]
    aug = np.hstack([np.mod(M_in.copy(), q), np.eye(n, dtype=np.int64)])
    for col in range(n):
        nz = np.where(aug[col:, col] != 0)[0]
        if nz.size == 0:
            raise ValueError("Singular matrix in F_q inverse.")
        p = col + int(nz[0])
        if p != col:
            aug[[col, p]] = aug[[p, col]]
        inv_p = mod_inv(int(aug[col, col]), q)
        aug[col] = (aug[col] * inv_p) % q
        for r in range(n):
            if r != col and aug[r, col] != 0:
                aug[r] = (aug[r] - aug[r, col] * aug[col]) % q
    return aug[:, n:]


def build_primal_qary_basis(A1: np.ndarray, q: int, piv_rows: List[int]) -> Tuple[np.ndarray, np.ndarray]:
    """Square Z-basis of { w in Z^m : w = A1 s mod q }."""
    m, d1 = A1.shape
    if len(piv_rows) != d1:
        raise ValueError("A1 does not have full column rank d1; no square primal basis.")
    Binv = fq_matrix_inverse(np.mod(A1[piv_rows, :], q), q)
    Aprime = np.mod(A1 @ Binv, q)
    piv_set = set(piv_rows)
    basis: List[np.ndarray] = []
    for j in range(d1):
        basis.append(Aprime[:, j].astype(np.int64).copy())
    for i in range(m):
        if i not in piv_set:
            v = np.zeros(m, dtype=np.int64)
            v[i] = q
            basis.append(v)
    B = np.vstack(basis)
    assert B.shape == (m, m)
    assert np.all((np.mod(A1 @ Binv, q).T - B[:d1]) % q == 0)
    return B, Binv


def solve_linear_mod_q(A1: np.ndarray, target: np.ndarray, piv_rows: List[int], q: int) -> np.ndarray:
    """Solve A1[piv_rows] * s1 = target[piv_rows] mod q."""
    sub_A = np.mod(A1[piv_rows, :], q)
    sub_b = np.mod(target[piv_rows], q)
    rk = len(piv_rows)
    aug = np.hstack([sub_A, sub_b[:, None]])
    M = aug.copy()
    for col in range(A1.shape[1]):
        if col >= rk:
            break
        nz = np.where(M[col:, col] != 0)[0]
        if nz.size == 0:
            raise ValueError("Rank-deficient A1 submatrix in FFUSE solve.")
        p = col + int(nz[0])
        if p != col:
            M[[col, p]] = M[[p, col]]
        inv_p = mod_inv(int(M[col, col]), q)
        M[col] = (M[col] * inv_p) % q
        for r in range(rk):
            if r != col and M[r, col] != 0:
                M[r] = (M[r] - M[r, col] * M[col]) % q
    return cmod(M[:A1.shape[1], -1], q)


# =============================================================================
# 2. Lattice Reduction Engine (fpylll BKZ + Pure-Python LLL & Schnorr-Euchner BKZ)
# =============================================================================

def gram_schmidt(B: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    n = B.shape[0]
    Qmat, R = np.linalg.qr(B.astype(np.float64).T)
    diag_R = np.diag(R)
    B_star = (Qmat * diag_R).T.copy()
    norm_sq = diag_R ** 2
    with np.errstate(divide="ignore", invalid="ignore"):
        mu = np.where(diag_R[None, :] != 0, R.T / np.where(diag_R == 0, 1.0, diag_R)[None, :], 0.0)
    mu = np.tril(mu)
    np.fill_diagonal(mu, 1.0)
    return B_star, mu, norm_sq


def lll_reduce(B_in: np.ndarray, delta: float = 0.99, start_k: int = 1) -> np.ndarray:
    B = B_in.astype(np.int64).copy()
    n = B.shape[0]
    B_star, mu, norm_sq = gram_schmidt(B)
    k = max(1, start_k)
    while k < n:
        for j in range(k - 1, -1, -1):
            if abs(mu[k, j]) > 0.5:
                c = int(round(mu[k, j]))
                if c != 0:
                    B[k] -= c * B[j]
                    B_star, mu, norm_sq = gram_schmidt(B)
        if norm_sq[k] >= (delta - mu[k, k - 1] ** 2) * norm_sq[k - 1]:
            k += 1
        else:
            B[[k, k - 1]] = B[[k - 1, k]]
            B_star, mu, norm_sq = gram_schmidt(B)
            k = max(k - 1, 1)
    return B


def schnorr_euchner_svp(mu: np.ndarray, norm_sq: np.ndarray, j0: int, j1: int) -> Optional[Tuple[np.ndarray, float]]:
    """Exact projected SVP enumeration inside block [j0..j1] with the
    first coefficient fixed to 1 (Fincke-Pohst backward search)."""
    k_len = j1 - j0 + 1
    if k_len < 2 or norm_sq[j0] <= 0:
        return None
    best: List[float] = [float(norm_sq[j0]) * 0.999999]
    bestv: List[Optional[np.ndarray]] = [None]
    v = np.zeros(k_len, dtype=np.int64)
    v[0] = 1
    steps = [0]

    def rec(t: int, cost: float) -> None:
        steps[0] += 1
        if steps[0] > 4_000_000 or cost >= best[0]:
            return
        if t == 0:
            s = 1.0 + sum(float(mu[j0 + s, j0]) * float(v[s]) for s in range(1, k_len))
            tot = cost + s * s * float(norm_sq[j0])
            if tot < best[0]:
                best[0] = tot
                bestv[0] = v.copy()
            return
        center = -sum(float(mu[j0 + s, j0 + t]) * float(v[s]) for s in range(t + 1, k_len))
        start = int(round(center))
        d = 0
        while True:
            if d >= 1 and cost + (d - 0.5) ** 2 * float(norm_sq[j0 + t]) >= best[0]:
                break
            cands = [start] if d == 0 else [start + d, start - d]
            for c in cands:
                dc = (float(c) - center) ** 2 * float(norm_sq[j0 + t])
                if cost + dc < best[0]:
                    v[t] = c
                    rec(t - 1, cost + dc)
            d += 1
            if d > 100000:
                break

    rec(k_len - 1, 0.0)
    if bestv[0] is None:
        return None
    return bestv[0], best[0]


def _solver_lib_path() -> str:
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "liblwe_hybrid.so")


def _native_bkz_reduce(B_in: np.ndarray, block_size: int, max_tours: int):
    """Native C++ BKZ in liblwe_hybrid.so (lwe_bkz_reduce_i64), or None."""
    path = _solver_lib_path()
    if not os.path.exists(path):
        return None
    try:
        lib = ctypes.CDLL(path)
        fn = lib.lwe_bkz_reduce_i64
        fn.restype = ctypes.c_int
        fn.argtypes = [ctypes.POINTER(ctypes.c_int64), ctypes.c_int, ctypes.c_int,
                       ctypes.c_int, ctypes.c_int, ctypes.c_double]
        B = np.ascontiguousarray(B_in, dtype=np.int64)
        n, m = B.shape
        rc = fn(B.ctypes.data_as(ctypes.POINTER(ctypes.c_int64)), int(n), int(m),
                int(block_size), int(max_tours), 0.99)
        if rc != 0:
            return None
        return B.copy()
    except Exception:
        return None


def bkz_reduce(B_in: np.ndarray, block_size: int = 20, max_tours: int = 6) -> np.ndarray:
    try:
        from fpylll import IntegerMatrix, BKZ
        M = IntegerMatrix.from_matrix(B_in.tolist())
        param = BKZ.Param(block_size=min(block_size, B_in.shape[0]), max_loops=max_tours)
        BKZ.reduction(M, param)
        return np.array([[int(M[i, j]) for j in range(M.ncols)] for i in range(M.nrows)], dtype=np.int64)
    except ImportError:
        native = _native_bkz_reduce(B_in, block_size, max_tours)
        if native is not None:
            return native
        B = lll_reduce(B_in)
        n = B.shape[0]
        beta = min(block_size, n)
        if beta <= 2:
            return B
        for _ in range(max_tours):
            clean = True
            for j0 in range(n - 1):
                j1 = min(j0 + beta - 1, n - 1)
                B_star, mu, norm_sq = gram_schmidt(B)
                res = schnorr_euchner_svp(mu, norm_sq, j0, j1)
                if res is not None:
                    coeff, proj_cost = res
                    if int(coeff[0]) == 1 and len(coeff) == j1 - j0 + 1 and proj_cost < float(norm_sq[j0]):
                        new_vec = sum(int(coeff[t]) * B[j0 + t] for t in range(len(coeff)))
                        B[j0] = new_vec
                        B = lll_reduce(B)
                        clean = False
            if clean:
                break
        return B


def select_independent_short_rows(B: np.ndarray, m_dual: int) -> np.ndarray:
    """Select up to m_dual shortest linearly independent vectors over R."""
    norms = np.linalg.norm(B.astype(np.float64), axis=1)
    order = np.argsort(norms)
    chosen: List[np.ndarray] = []
    ortho_basis: List[np.ndarray] = []
    for idx in order:
        v = B[idx].astype(np.float64).copy()
        for u in ortho_basis:
            v -= np.dot(v, u) * u
        nv = np.linalg.norm(v)
        if nv > 1e-8:
            chosen.append(B[idx])
            ortho_basis.append(v / nv)
            if len(chosen) == m_dual:
                break
    return np.vstack(chosen)


def expand_negacyclic_dual(Y: np.ndarray, A1: np.ndarray, q: int, ring_n: int) -> np.ndarray:
    """Negacyclic syzygy expansion of dual rows."""
    m = Y.shape[1]
    if ring_n <= 1 or m % ring_n != 0:
        return Y
    nblk = m // ring_n
    blocks = Y.reshape(Y.shape[0], nblk, ring_n)
    cands = [Y]
    for k in range(1, ring_n):
        shifted = np.empty_like(blocks)
        shifted[:, :, k:] = blocks[:, :, :ring_n - k]
        shifted[:, :, :k] = -blocks[:, :, ring_n - k:]
        cands.append(shifted.reshape(Y.shape[0], m))
    cand = np.vstack(cands)
    keep = np.all(np.mod(cand @ A1, q) == 0, axis=1)
    res = cand[keep]
    if res.shape[0] == 0:
        logger.warning("Negacyclic expansion dropped all rows. Falling back to original dual basis.")
        return Y
    return res


def babai_precompute(B: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """One-time Gram-Schmidt of a basis for repeated Babai calls."""
    B_star, _, norm_sq = gram_schmidt(B)
    return B_star, norm_sq


def babai_nearest_plane(B: np.ndarray, t: np.ndarray,
                        gs: Optional[Tuple[np.ndarray, np.ndarray]] = None) -> np.ndarray:
    if gs is None:
        B_star, norm_sq = babai_precompute(B)
    else:
        B_star, norm_sq = gs
    w = t.astype(np.float64).copy()
    for i in range(B.shape[0] - 1, -1, -1):
        if norm_sq[i] > 1e-12:
            c = int(round(np.dot(w, B_star[i]) / norm_sq[i]))
            w -= c * B[i]
    return np.round(t - w).astype(np.int64)


# =============================================================================
# 3. Split Optimizer & Multi-Arm FSPLIT Table Construction
# =============================================================================

def optimize_hybrid_split(m: int, d: int, cfg: HybridConfig) -> Tuple[int, int]:
    if cfg.d_enum > 0:
        d_enum = min(cfg.d_enum, d - 1)
        return d - d_enum, d_enum
    radix = 2 * cfg.secret_bound + 1
    max_d_enum = max(1, min(d - 1, int(math.floor(math.log(cfg.gpu_budget_states, radix)))))
    best_score = float("inf")
    best_split = (d - max_d_enum, max_d_enum)
    for d2 in range(max(1, max_d_enum - 4), max_d_enum + 1):
        d1 = d - d2
        gh_norm = math.sqrt(m / (2.0 * math.pi * math.e)) * (cfg.q ** (d1 / float(m)))
        sigma_proj = gh_norm * cfg.sigma_e_nom
        if sigma_proj < best_score:
            best_score = sigma_proj
            best_split = (d1, d2)
    return best_split


def partition_arms(d_enum: int, radix: int, max_arm_states: int = 256) -> List[int]:
    max_len = max(1, int(math.floor(math.log(max_arm_states, radix))))
    arms: List[int] = []
    rem = d_enum
    while rem > 0:
        take = min(max_len, rem)
        arms.append(take)
        rem -= take
    return arms


def build_arm_tables(A_proj: np.ndarray, q: int, secret_bound: int, arm_lens: List[int]) -> Tuple[List[np.ndarray], List[int]]:
    radix = 2 * secret_bound + 1
    m_dual = A_proj.shape[0]
    tables: List[np.ndarray] = []
    sizes: List[int] = []
    col = 0
    for alen in arm_lens:
        sz = radix ** alen
        sizes.append(sz)
        tbl = np.zeros((sz, m_dual), dtype=np.int32)
        for st in range(sz):
            v = st
            vec = np.zeros(alen, dtype=np.int64)
            for k in range(alen - 1, -1, -1):
                vec[k] = (v % radix) - secret_bound
                v //= radix
            tbl[st] = np.mod(A_proj[:, col:col + alen] @ vec, q).astype(np.int32)
        tables.append(tbl)
        col += alen
    return tables, sizes


def decode_enum_index(global_idx: int, arm_lens: List[int], arm_sizes: List[int], secret_bound: int) -> np.ndarray:
    radix = 2 * secret_bound + 1
    rem = int(global_idx)
    arm_states = [0] * len(arm_sizes)
    for a in range(len(arm_sizes) - 1, -1, -1):
        arm_states[a] = rem % arm_sizes[a]
        rem //= arm_sizes[a]
    coords: List[int] = []
    for st, alen in zip(arm_states, arm_lens):
        v = st
        blk = [0] * alen
        for k in range(alen - 1, -1, -1):
            blk[k] = (v % radix) - secret_bound
            v //= radix
        coords.extend(blk)
    return np.array(coords, dtype=np.int64)


# =============================================================================
# 4. Chunked CUDA / NumPy SIXTEEN_3 Crowley Sweep & FFUSE Back-Substitution
# =============================================================================

def sweep_sixteen3_hybrid(
    tables: List[np.ndarray],
    arm_sizes: List[int],
    b_proj: np.ndarray,
    beta_nom: np.ndarray,
    beta_crowley: np.ndarray,
    q: int,
    max_crowley_rows: int,
    cfg: HybridConfig,
    beta_ext: Optional[np.ndarray] = None,
    max_tier2_rows: int = 0,
) -> Tuple[int, List[Tuple[int, int, int, int]]]:
    m_dual = b_proj.shape[0]
    total_states = 1
    for sz in arm_sizes:
        total_states *= sz
    if beta_ext is None:
        beta_ext = beta_crowley

    zfc_count = 0
    survivors: List[Tuple[int, int, int, int]] = []

    lib_path = cfg.cuda_lib_path if os.path.exists(cfg.cuda_lib_path) else _solver_lib_path()
    if os.path.exists(lib_path):
        lib = ctypes.CDLL(lib_path)
        lib.lwe_gpu_init.restype = ctypes.c_void_p
        lib.lwe_gpu_sweep_chunk.restype = ctypes.c_int

        flat_table = np.ascontiguousarray(np.vstack(tables), dtype=np.int32)
        sizes_arr = np.ascontiguousarray(arm_sizes, dtype=np.uint32)
        b_arr = np.ascontiguousarray(b_proj, dtype=np.int32)
        bnom_arr = np.ascontiguousarray(beta_nom, dtype=np.int32)
        bcrow_arr = np.ascontiguousarray(beta_crowley, dtype=np.int32)
        bext_arr = np.ascontiguousarray(beta_ext, dtype=np.int32)
        max_out = 65536

        ctx = lib.lwe_gpu_init(
            ctypes.c_int(q), ctypes.c_int(m_dual), ctypes.c_int(len(arm_sizes)),
            sizes_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_uint32)),
            flat_table.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
            ctypes.c_uint64(flat_table.size),
            b_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
            bnom_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
            bcrow_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
            bext_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
            ctypes.c_uint32(max_out),
        )
        if not ctx:
            raise RuntimeError("CUDA lwe_gpu_init failed.")
        try:
            out_idx = np.zeros(max_out, dtype=np.uint64)
            out_st = np.zeros(max_out, dtype=np.uint8)
            out_ch = np.zeros(max_out, dtype=np.uint8)
            out_t2 = np.zeros(max_out, dtype=np.uint8)
            out_n = ctypes.c_uint32(0)
            
            chunk_iter = range(0, total_states, cfg.chunk_size)
            if sys.stdout.isatty():
                chunk_iter = tqdm(chunk_iter, desc="CUDA Sweep", unit="chunk", leave=False)
                
            for start in chunk_iter:
                cnt = min(cfg.chunk_size, total_states - start)
                rc = lib.lwe_gpu_sweep_chunk(
                    ctypes.c_void_p(ctx), ctypes.c_uint64(start), ctypes.c_uint64(cnt),
                    ctypes.c_int(max_crowley_rows), ctypes.c_int(max_tier2_rows),
                    out_idx.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)),
                    out_st.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                    out_ch.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                    out_t2.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                    ctypes.byref(out_n),
                )
                if rc != 0:
                    raise RuntimeError("CUDA kernel chunk failed.")
                nh = min(int(out_n.value), max_out)
                for k in range(nh):
                    survivors.append((int(out_idx[k]), int(out_st[k]), int(out_ch[k]), int(out_t2[k])))
                    if int(out_st[k]) == 0x04:
                        zfc_count += 1
        finally:
            lib.lwe_gpu_free(ctypes.c_void_p(ctx))
        return zfc_count, survivors

    # Vectorized chunked NumPy fallback
    strides = []
    acc_s = 1
    for sz in reversed(arm_sizes):
        strides.insert(0, acc_s)
        acc_s *= sz

    chunk_iter = range(0, total_states, cfg.chunk_size)
    if sys.stdout.isatty():
        chunk_iter = tqdm(chunk_iter, desc="NumPy Sweep", unit="chunk", leave=False)

    for start in chunk_iter:
        cnt = min(cfg.chunk_size, total_states - start)
        g_idx = np.arange(start, start + cnt, dtype=np.int64)
        arm_coords = [(g_idx // st) % sz for st, sz in zip(strides, arm_sizes)]

        acc = np.full(cnt, 0x0C, dtype=np.uint8)
        zfc_ok = np.ones(cnt, dtype=bool)
        chits = np.zeros(cnt, dtype=np.int32)
        tier2 = np.zeros(cnt, dtype=np.int32)

        for row in range(m_dual):
            s_mod = np.zeros(cnt, dtype=np.int64)
            for a, c_arr in enumerate(arm_coords):
                s_mod += tables[a][c_arr, row]
            r = cmod(int(b_proj[row]) - (s_mod % q), q)
            ar = np.abs(r)
            bn = int(beta_nom[row])
            bc = int(beta_crowley[row])
            be = int(beta_ext[row])
            zfc_ok &= (ar <= bn)
            ev = np.where(ar <= bn, np.uint8(0x04),
                 np.where(ar <= bc, np.uint8(0x06),
                 np.where(ar <= be, np.uint8(0x07), np.uint8(0x02))))
            chits += (ev == 0x06)
            tier2 += (ev == 0x07)
            acc = (acc & ev & 0x0C) | ((acc | ev) & 0x03)

        acc = np.where((chits <= max_crowley_rows) & (tier2 <= max_tier2_rows),
                       acc, np.uint8(0x02))
        s3 = (acc & 0x09) | ((acc & 0x04) >> 1) | ((acc & 0x02) << 1)
        s4 = (s3 & 0x09) | ((s3 & 0x04) >> 1) | ((s3 & 0x02) << 1)
        acc = np.where(s4 == acc, acc, np.uint8(0x02))

        zfc_count += int(np.sum(zfc_ok))
        for loc in np.where((acc & 0x04) != 0)[0]:
            survivors.append((int(g_idx[loc]), int(acc[loc]), int(chits[loc]), int(tier2[loc])))

    return zfc_count, survivors


def solve_hybrid_lwe(A: np.ndarray, b: np.ndarray, cfg: HybridConfig, metrics: Optional[SolverMetrics] = None) -> List[HybridSolution]:
    if metrics is None:
        metrics = SolverMetrics()
    t0 = time.perf_counter()
    m, d = A.shape
    logger.info(f"Initializing solver for m={m}, d={d}, q={cfg.q}")
    
    d1, d2 = optimize_hybrid_split(m, d, cfg)
    if cfg.ring_n and cfg.ring_n > 1 and d1 % cfg.ring_n:
        d1 = ((d1 + cfg.ring_n // 2) // cfg.ring_n) * cfg.ring_n
        d1 = min(max(cfg.ring_n, d1), d - max(1, cfg.ring_n)) # Ensure d2 >= 1
        d2 = d - d1
    A1, A2 = A[:, :d1], A[:, d1:]

    # Dual BKZ annihilation on A1
    t_dual = time.perf_counter()
    B_dual, piv_rows = build_dual_qary_basis(A1, cfg.q)
    Y_red = bkz_reduce(B_dual, block_size=cfg.bkz_block_size)
    if cfg.ring_n and cfg.ring_n > 1:
        Y_pool = expand_negacyclic_dual(Y_red, A1, cfg.q, cfg.ring_n)
    else:
        Y_pool = Y_red
    Y = select_independent_short_rows(Y_pool, min(cfg.m_dual, m))
    metrics.dual_bkz_sec = time.perf_counter() - t_dual
    logger.info(f"Dual BKZ completed in {metrics.dual_bkz_sec:.3f}s. Retained {Y.shape[0]} short dual rows.")

    A_proj = np.mod(Y @ A2, cfg.q)
    b_proj = np.mod(Y @ b, cfg.q)

    row_norms = np.linalg.norm(Y.astype(np.float64), axis=1)
    beta_nom = np.maximum(1, np.round(cfg.nom_sigma_mult * cfg.sigma_e_nom * row_norms).astype(np.int32))
    max_chits = max(1, int(math.ceil(cfg.max_crowley_frac * Y.shape[0])))

    radix = 2 * cfg.secret_bound + 1
    
    t_tbl = time.perf_counter()
    arm_lens = partition_arms(d2, radix)
    tables, arm_sizes = build_arm_tables(A_proj, cfg.q, cfg.secret_bound, arm_lens)
    metrics.table_build_sec = time.perf_counter() - t_tbl

    # FFUSE Primal BKZ + Babai back-substitution (basis built once)
    t_primal = time.perf_counter()
    B_primal_raw, Binv = build_primal_qary_basis(A1, cfg.q, piv_rows)
    B_primal = bkz_reduce(B_primal_raw, block_size=min(cfg.bkz_block_size, m))
    gs_primal = babai_precompute(B_primal)
    metrics.primal_bkz_sec = time.perf_counter() - t_primal
    logger.info(f"Primal BKZ completed in {metrics.primal_bkz_sec:.3f}s.")

    def exact_red_candidates(s_enum: np.ndarray) -> List[np.ndarray]:
        if radix ** d1 > 300_000:
            return []
        patterns = np.array(
            list(itertools.product(range(-cfg.secret_bound, cfg.secret_bound + 1), repeat=d1)),
            dtype=np.int64)
        base = np.mod(b - A2 @ s_enum, cfg.q)
        res = cmod(base[None, :] - patterns @ A1.T, cfg.q)
        ok = np.max(np.abs(res), axis=1) <= cfg.error_bound
        return [patterns[i] for i in np.where(ok)[0]]

    solutions: List[HybridSolution] = []
    
    t_sweep = time.perf_counter()
    for attempt in range(4):
        scale = cfg.crowley_mult * (1.5 ** attempt)
        beta_crowley = np.minimum(
            cfg.q // 2 - 1,
            np.maximum(beta_nom + 1, np.round(scale * beta_nom).astype(np.int32)))
        beta_ext = np.minimum(
            cfg.q // 2 - 1,
            np.maximum(beta_crowley + 1,
                       np.ceil(cfg.tier2_ext_mult * beta_crowley.astype(np.float64))).astype(np.int32))
        zfc_cnt, survivors = sweep_sixteen3_hybrid(
            tables, arm_sizes, b_proj, beta_nom, beta_crowley, cfg.q, max_chits, cfg,
            beta_ext=beta_ext, max_tier2_rows=cfg.tier2_max_rows,
        )
        survivors.sort(key=lambda item: (item[3], item[2]))

        t_babai = time.perf_counter()
        for g_idx, st_mask, chits, t2_hits in survivors:
            s_enum = decode_enum_index(g_idx, arm_lens, arm_sizes, cfg.secret_bound)
            b_rem = np.mod(b - A2 @ s_enum, cfg.q)
            v_babai = babai_nearest_plane(B_primal, b_rem, gs_primal)
            s_red = cmod(Binv @ np.mod(v_babai[piv_rows], cfg.q), cfg.q)
            babai_ok = bool(np.all(np.abs(s_red) <= cfg.secret_bound))
            if babai_ok:
                s_full = np.concatenate([s_red, s_enum])
                e_full = cmod(b - A @ s_full, cfg.q)
                babai_ok = int(np.max(np.abs(e_full))) <= cfg.error_bound
            if babai_ok:
                solutions.append(HybridSolution(
                    s=s_full, e=e_full, d_red=d1, d_enum=d2,
                    state_mask=st_mask, crowley_hits=chits, tier2_hits=t2_hits,
                    zfc_survivors=zfc_cnt, sixteen3_survivors=len(survivors),
                    elapsed_sec=time.perf_counter() - t0,
                ))
            else:
                for s_red_exact in exact_red_candidates(s_enum):
                    s_full = np.concatenate([s_red_exact, s_enum])
                    e_full = cmod(b - A @ s_full, cfg.q)
                    if int(np.max(np.abs(e_full))) <= cfg.error_bound:
                        solutions.append(HybridSolution(
                            s=s_full, e=e_full, d_red=d1, d_enum=d2,
                            state_mask=st_mask, crowley_hits=chits, tier2_hits=t2_hits,
                            zfc_survivors=zfc_cnt, sixteen3_survivors=len(survivors),
                            elapsed_sec=time.perf_counter() - t0,
                        ))
        metrics.babai_sec += time.perf_counter() - t_babai
        if solutions:
            break
            
    metrics.sweep_sec = time.perf_counter() - t_sweep
    metrics.total_sec = time.perf_counter() - t0
    logger.info(f"Solver finished in {metrics.total_sec:.3f}s. Found {len(solutions)} full FFUSE solution(s).")
    metrics.log_summary()
    
    return solutions


def export_lean_witness(path: str, A: np.ndarray, b: np.ndarray, sol: HybridSolution, q: int) -> None:
    """Exports solver results to a Lean 4 verifiable witness file."""
    os.makedirs(os.path.dirname(os.path.abspath(path)) or '.', exist_ok=True)
    m, d = A.shape
    with open(path, "w") as fh:
        fh.write("-- Auto-generated Lean 4 witness by lwe_hybrid_solver.py\n")
        fh.write("import LweHybridVerifier\n\nnamespace GeneratedWitness\n\n")
        fh.write(f"def qVal : Int := {q}\n")
        fh.write(f"def mRows : Nat := {m}\n")
        fh.write(f"def dTotal : Nat := {d}\n")
        fh.write(f"def sRecovered : List Int := {sol.s.tolist()}\n")
        fh.write(f"def eRecovered : List Int := {sol.e.tolist()}\n")
        fh.write("def aRows : List (List Int) := [\n")
        for r in range(m):
            fh.write(f"  {A[r].tolist()}{',' if r + 1 < m else ''}\n")
        fh.write("]\n")
        fh.write(f"def bVec : List Int := {b.tolist()}\n")
        fh.write("theorem recovered_verified : "
                 f"LweHybridVerifier.checkFullWitness qVal aRows bVec sRecovered eRecovered {int(np.max(np.abs(sol.s)))} {int(np.max(np.abs(sol.e)))} = true := by decide\n")
        fh.write("\nend GeneratedWitness\n")
    logger.info(f"Exported Lean 4 witness -> {path}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Hybrid BKZ + SIXTEEN_3 LWE Solver")
    ap.add_argument("--input-json", type=str, default="", help="JSON file with keys q, A, b, secret_bound, error_bound")
    ap.add_argument("--d", type=int, default=20, help="Generated test dimension if no --input-json")
    ap.add_argument("--m", type=int, default=24, help="Generated equations if no --input-json")
    ap.add_argument("--d-enum", type=int, default=0, help="Override GPU-enumerated suffix dimension")
    ap.add_argument("--bkz", type=int, default=20, help="BKZ block size")
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--ring-n", type=int, default=0,
                    help="Negacyclic block size for ring-structured generation and dual shift expansion (0 = off)")
    ap.add_argument("--lean-out", type=str, default="")
    ap.add_argument("-v", "--verbose", action="store_true", help="Enable debug logging")
    ap.add_argument("-q", "--quiet", action="store_true", help="Suppress info logging")
    args = ap.parse_args()

    if args.verbose:
        logger.setLevel(logging.DEBUG)
    elif args.quiet:
        logger.setLevel(logging.WARNING)

    s_true_known = None
    e_true_known = None
    if args.input_json:
        with open(args.input_json) as fh:
            data = json.load(fh)
        A = np.array(data["A"], dtype=np.int64)
        b = np.array(data["b"], dtype=np.int64)
        cfg = HybridConfig(
            q=int(data.get("q", 3329)),
            secret_bound=int(data.get("secret_bound", 1)),
            error_bound=int(data.get("error_bound", 2)),
            bkz_block_size=args.bkz,
            d_enum=args.d_enum,
            ring_n=args.ring_n,
        )
    else:
        rng = np.random.default_rng(args.seed)
        cfg = HybridConfig(bkz_block_size=args.bkz, d_enum=args.d_enum, ring_n=args.ring_n)
        if args.ring_n > 0:
            if args.m % args.ring_n or args.d % args.ring_n:
                logger.error("--ring-n must divide both --m and --d")
                sys.exit(1)
            A = np.zeros((args.m, args.d), dtype=np.int64)
            for br in range(args.m // args.ring_n):
                for bc_ in range(args.d // args.ring_n):
                    poly = rng.integers(0, cfg.q, size=args.ring_n, dtype=np.int64)
                    col = poly.copy()
                    for j in range(args.ring_n):
                        A[br * args.ring_n:(br + 1) * args.ring_n,
                          bc_ * args.ring_n + j] = col
                        col = np.concatenate([(-col[-1:]) % cfg.q, col[:-1]])
        else:
            A = rng.integers(0, cfg.q, size=(args.m, args.d), dtype=np.int64)
        s_true = rng.integers(-cfg.secret_bound, cfg.secret_bound + 1, size=args.d, dtype=np.int64)
        e_true = rng.choice([-1, 0, 1], size=args.m, p=[0.25, 0.5, 0.25]).astype(np.int64)
        e_true[0] = -2
        e_true[args.m // 2] = 2
        b = np.mod(A @ s_true + e_true, cfg.q)
        s_true_known = s_true
        e_true_known = e_true

    metrics = SolverMetrics()
    sols = solve_hybrid_lwe(A, b, cfg, metrics)
    
    if not sols:
        logger.warning("No valid solutions found.")
        return

    for idx, sol in enumerate(sols):
        logger.info(f"[{idx}] d_red={sol.d_red} d_enum={sol.d_enum} zfc_surv={sol.zfc_survivors} "
              f"sixteen3_surv={sol.sixteen3_survivors} crowley_hits={sol.crowley_hits} "
              f"tier2_hits={sol.tier2_hits} state=0x{sol.state_mask:02X} time={sol.elapsed_sec:.3f}s")
        logger.info(f"    ||s||_inf={int(np.max(np.abs(sol.s)))} ||e||_inf={int(np.max(np.abs(sol.e)))}")
        if logger.level <= logging.DEBUG:
            logger.debug(f"    s={sol.s.tolist()}")
            logger.debug(f"    e={sol.e.tolist()}")
        if s_true_known is not None:
            logger.info(f"    exact_match_s={bool(np.array_equal(sol.s, s_true_known))} "
                  f"exact_match_e={bool(np.array_equal(sol.e, e_true_known))}")
        if args.lean_out and idx == 0:
            export_lean_witness(args.lean_out, A, b, sol, cfg.q)


if __name__ == "__main__":
    main()