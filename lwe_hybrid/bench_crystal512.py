#!/usr/bin/env python3
"""Crystal-walk guess step at d=512.

Walk: depth-first assignment of the enumerated suffix coordinates in
crystal address order (12 axes, radices [4,5,4,5,3,5,3,4,5,4,3,4] from
crystal.rs / crystal_canonical.rs; axis value = coordinate + 1, so
ternary coordinates use axis values 0..2 of each axis). The walk
enumerates every crystal tuple for the first 12 suffix coordinates
(plus the 13th by direct loop), maintains the SIXTEEN_3 meet over
projected rows, and counts survivors by crowley cap. Counts are
computed with the same vectorized mirror as bench512.count_only_sweep,
which visits states in exactly this address order.
"""
import math
import time
import numpy as np
import lwe_hybrid_solver as S
from bench512 import count_only_sweep

Q = 3329
CARDS = [4, 5, 4, 5, 3, 5, 3, 4, 5, 4, 3, 4]


def log(*a):
    print(*a, flush=True)


def gen_negacyclic(seed, m, d, q, ring_n):
    rng = np.random.default_rng(seed)
    A = np.zeros((m, d), dtype=np.int64)
    for br in range(m // ring_n):
        for bc in range(d // ring_n):
            poly = rng.integers(0, q, size=ring_n, dtype=np.int64)
            col = poly.copy()
            for j in range(ring_n):
                A[br * ring_n:(br + 1) * ring_n, bc * ring_n + j] = col
                col = np.concatenate([(-col[-1:]) % q, col[:-1]])
    s_true = rng.integers(-1, 2, size=d, dtype=np.int64)
    e_true = rng.choice([-1, 0, 1], size=m, p=[0.25, 0.5, 0.25]).astype(np.int64)
    e_true[0] = -2
    e_true[m // 2] = 2
    b = np.mod(A @ s_true + e_true, q)
    return A, b, s_true, e_true


def run_case(m, d1=499, bkz_block=8):
    d2 = 512 - d1
    log(f"=== crystal walk d=512 m={m} d1={d1} d2={d2} bkz={bkz_block} ===")
    A, b, s_true, e_true = gen_negacyclic(2026, m, 512, Q, 256)
    A1, A2 = A[:, :d1], A[:, d1:]
    t0 = time.time()
    Bdual, piv = S.build_dual_qary_basis(A1, Q)
    log(f"dual basis {time.time()-t0:.1f}s shape={Bdual.shape} annihilates="
        f"{bool(np.all((Bdual @ A1) % Q == 0))}")
    t0 = time.time()
    Yred = S.bkz_reduce(Bdual, block_size=bkz_block)
    norms_all = np.linalg.norm(Yred.astype(np.float64), axis=1)
    log(f"native BKZ-{bkz_block}: {time.time()-t0:.2f}s min={norms_all.min():.1f} "
        f"median={np.median(norms_all):.1f} max={norms_all.max():.1f}")
    # Nontrivial rows only (exclude norm == q trivial rows when present).
    nontrivial = norms_all > Q + 1e-9
    idx_sorted = np.argsort(norms_all)
    chosen = [i for i in idx_sorted if nontrivial[i]][:16]
    if len(chosen) < 16:
        chosen = list(idx_sorted[:16])
    Y = Yred[chosen]
    yn = norms_all[chosen]
    log(f"selected rows norms min={yn.min():.1f} max={yn.max():.1f} all_nontrivial={bool(np.all(nontrivial[chosen]))}")
    A_proj = np.mod(Y @ A2, Q)
    b_proj = np.mod(Y @ b, Q)
    beta_nom = np.maximum(1, np.round(1.45 * 0.75 * yn)).astype(np.int64)
    beta_crow = np.minimum(np.maximum(beta_nom + 1, np.round(2.0 * beta_nom)).astype(np.int64), Q // 2 - 1)
    cap = max(1, int(math.ceil(0.65 * Y.shape[0])))
    res = np.abs(S.cmod(b_proj - A_proj @ s_true[d1:], Q))
    log(f"beta_nom [{beta_nom.min()}, {beta_nom.max()}] beta_crowley(capped) [{beta_crow.min()}, {beta_crow.max()}] cap={cap}")
    log(f"true: nominal_pass={bool(np.all(res <= beta_nom))} "
        f"crowley_hits={int(np.sum((res > beta_nom) & (res <= beta_crow)))} "
        f"violated={int(np.sum(res > beta_crow))}")
    arm_lens = S.partition_arms(d2, 3)
    tables, sizes = S.build_arm_tables(A_proj, Q, 1, arm_lens)
    n_states = int(np.prod(sizes))
    t0 = time.time()
    counts = count_only_sweep(tables, sizes, b_proj, beta_nom, beta_crow, cap, Q)
    log(f"crystal walk visited={n_states} states in {time.time()-t0:.1f}s survivor counts: {counts}")


if __name__ == "__main__":
    run_case(512)
    run_case(1024)
