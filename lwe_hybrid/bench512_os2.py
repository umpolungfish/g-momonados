#!/usr/bin/env python3
"""OS-native split attempt at d=512, m=512: annihilate d1=499 coords
with the dual q-ary basis of A1 (native BKZ), enumerate d2=13.
Syzygy expansion sampled at ring_n=256 (d1 not block-aligned)."""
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
    d1, d2 = 499, 13
    A1 = A[:, :d1]
    log(f"instance negacyclic ring_n=256 d=512 m=512 split d1={d1} d2={d2}")

    t0 = time.time()
    Bdual, piv = S.build_dual_qary_basis(A1, q)
    log(f"dual basis {time.time()-t0:.1f}s shape={Bdual.shape} pivots={len(piv)} "
        f"annihilates={bool(np.all((Bdual @ A1) % q == 0))}")

    t0 = time.time()
    R_lll = S._native_bkz_reduce(Bdual, 2, 1)
    norms_lll = np.linalg.norm(R_lll.astype(np.float64), axis=1)
    log(f"native LLL: {time.time()-t0:.2f}s min={norms_lll.min():.1f} mean={norms_lll.mean():.1f} "
        f"max={norms_lll.max():.1f} annihilates={bool(np.all((R_lll @ A1) % q == 0))}")

    t0 = time.time()
    R_bkz = S.bkz_reduce(Bdual, block_size=8)
    norms = np.linalg.norm(R_bkz.astype(np.float64), axis=1)
    log(f"native BKZ-8: {time.time()-t0:.2f}s min={norms.min():.1f} mean={norms.mean():.1f} "
        f"max={norms.max():.1f} annihilates={bool(np.all((R_bkz @ A1) % q == 0))}")

    sample = R_bkz[:2]
    pool = S.expand_negacyclic_dual(sample, A1, q, n_ring)
    log(f"syzygy sample ring_n=256 on 2 rows: kept {pool.shape[0]} of {2 * n_ring} "
        f"(d1=499 not a multiple of 256)")

    order = np.argsort(norms)[:16]
    Y = R_bkz[order]
    yn = norms[order]
    beta_nom = np.maximum(1, np.round(1.45 * 0.75 * yn)).astype(np.int64)
    beta_crow = np.minimum(np.maximum(beta_nom + 1, np.round(2.0 * beta_nom)).astype(np.int64), q // 2 - 1)
    res = np.abs(S.cmod(Y @ e_true, q))
    log(f"shortest16 norms min={yn.min():.1f} max={yn.max():.1f}")
    log(f"beta_nom [{beta_nom.min()}, {beta_nom.max()}] beta_crowley(capped) [{beta_crow.min()}, {beta_crow.max()}] (q/2={q//2})")
    log(f"true projected |Ye|: min={res.min()} median={int(np.median(res))} max={res.max()} "
        f"frac>q/4={float(np.mean(res > q//4)):.3f} frac>1664-ish={float(np.mean(res > 1500)):.3f}")
    log(f"rows within beta_crowley(capped): {int(np.sum(res <= beta_crow))}/16 "
        f"alpha_star={float(np.max(res / beta_nom)):.3f}")


if __name__ == "__main__":
    main()
