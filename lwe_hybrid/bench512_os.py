#!/usr/bin/env python3
"""OS-native attempt at d=512 square ML-KEM shape: negacyclic module
instance (ring_n=256, k=2), full dual basis, native LLL/BKZ reduction,
syzygy shift verification, true-secret projected residual statistics.
Run from lwe_hybrid/."""
import time
import numpy as np
import lwe_hybrid_solver as S


def log(*a):
    print(*a, flush=True)


def main():
    q = 3329
    n_ring = 256
    m = d = 512
    rng = np.random.default_rng(2026)
    A = np.zeros((m, d), dtype=np.int64)
    for br in range(m // n_ring):
        for bc in range(d // n_ring):
            poly = rng.integers(0, q, size=n_ring, dtype=np.int64)
            col = poly.copy()
            for j in range(n_ring):
                A[br * n_ring:(br + 1) * n_ring, bc * n_ring + j] = col
                col = np.concatenate([(-col[-1:]) % q, col[:-1]])
    s_true = rng.integers(-1, 2, size=d, dtype=np.int64)
    e_true = rng.choice([-1, 0, 1], size=m, p=[0.25, 0.5, 0.25]).astype(np.int64)
    e_true[0] = -2
    e_true[m // 2] = 2
    b = np.mod(A @ s_true + e_true, q)
    log(f"instance: negacyclic ring_n=256 d={d} m={m} seed=2026 (A, s, e generated)")

    t0 = time.time()
    Bdual, piv = S.build_dual_qary_basis(A, q)
    log(f"dual basis built {time.time()-t0:.1f}s shape={Bdual.shape} pivots={len(piv)} "
        f"annihilates={bool(np.all((Bdual @ A) % q == 0))}")

    t0 = time.time()
    R_lll = S._native_bkz_reduce(Bdual, 2, 1)
    dt_lll = time.time() - t0
    norms_lll = np.linalg.norm(R_lll.astype(np.float64), axis=1)
    log(f"native LLL (block=2): {dt_lll:.2f}s min_norm={norms_lll.min():.1f} "
        f"mean={norms_lll.mean():.1f} max={norms_lll.max():.1f} "
        f"annihilates={bool(np.all((R_lll @ A) % q == 0))}")

    t0 = time.time()
    R_bkz = S.bkz_reduce(Bdual, block_size=8)
    dt_bkz = time.time() - t0
    norms = np.linalg.norm(R_bkz.astype(np.float64), axis=1)
    log(f"native BKZ-8: {dt_bkz:.2f}s min_norm={norms.min():.1f} mean={norms.mean():.1f} "
        f"max={norms.max():.1f} annihilates={bool(np.all((R_bkz @ A) % q == 0))}")

    # Syzygy shifts: verify all 256 shifts of the first two reduced rows
    # annihilate A (full matmul on 512 sampled rows), norms preserved.
    sample = R_bkz[:2]
    pool_sample = S.expand_negacyclic_dual(sample, A, q, n_ring)
    log(f"syzygy sample: kept {pool_sample.shape[0]} of {2 * n_ring} shifts, "
        f"annihilates={bool(np.all((pool_sample @ A) % q == 0))}")
    pn = np.linalg.norm(pool_sample.astype(np.float64), axis=1)
    log(f"syzygy orbit norms row0 shifts min={pn[:n_ring].min():.6f} max={pn[:n_ring].max():.6f} "
        f"(original {norms[0]:.6f})")

    # Shortest 16 rows, calibration at solver defaults, true residuals.
    order = np.argsort(norms)[:16]
    Y = R_bkz[order]
    yn = norms[order]
    beta_nom = np.maximum(1, np.round(1.45 * 0.75 * yn)).astype(np.int64)
    beta_crow = np.maximum(beta_nom + 1, np.round(2.0 * beta_nom)).astype(np.int64)
    beta_crow_capped = np.minimum(beta_crow, q // 2 - 1)
    res = np.abs(S.cmod(Y @ e_true, q))
    log(f"shortest16 norms: {np.round(yn,1).tolist()}")
    log(f"beta_nom range [{beta_nom.min()}, {beta_nom.max()}] "
        f"beta_crowley(capped) [{beta_crow_capped.min()}, {beta_crow_capped.max()}]")
    log(f"true projected residuals |Ye|: min={res.min()} median={int(np.median(res))} max={res.max()} "
        f"frac>q/4={float(np.mean(res > q//4)):.3f}")
    log(f"rows within beta_nom: {int(np.sum(res <= beta_nom))}/16, "
        f"within beta_crowley(capped): {int(np.sum(res <= beta_crow_capped))}/16, "
        f"alpha_star={float(np.max(res / beta_nom)):.3f}")


if __name__ == "__main__":
    main()
