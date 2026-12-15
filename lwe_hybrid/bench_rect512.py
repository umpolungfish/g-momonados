#!/usr/bin/env python3
"""Rectangular d=512 attempt: m=2048 equations, d1=499 annihilated.
GH lambda1 ~ 79. Measures native LLL and BKZ-8 dual norms and the
true-secret projected residual statistics on the 16 shortest
nontrivial rows."""
import time
import numpy as np
import lwe_hybrid_solver as S


def log(*a):
    print(*a, flush=True)


def main():
    q = 3329
    n_ring = 256
    m, d = 2048, 512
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
    d1 = 499
    A1 = A[:, :d1]
    log(f"instance negacyclic ring_n=256 d={d} m={m} d1={d1} generated")

    t0 = time.time()
    Bdual, piv = S.build_dual_qary_basis(A1, q)
    log(f"dual basis {time.time()-t0:.1f}s shape={Bdual.shape} pivots={len(piv)} "
        f"annihilates={bool(np.all((Bdual @ A1) % q == 0))}")

    for label, block in [("LLL", 2), ("BKZ-8", 8)]:
        t0 = time.time()
        R = S._native_bkz_reduce(Bdual, block, 6 if block > 2 else 1)
        if R is None:
            R = S.bkz_reduce(Bdual, block_size=block)
        dt = time.time() - t0
        norms = np.linalg.norm(R.astype(np.float64), axis=1)
        below = int(np.sum(norms < q - 1e-9))
        at_q = int(np.sum(np.abs(norms - q) < 1e-9))
        nontriv = norms[norms > q + 1e-9]
        log(f"{label}: secs={dt:.1f} rows_below_q={below} rows_at_q={at_q} "
            f"min_nontrivial={nontriv.min() if len(nontriv) else float('nan'):.1f} "
            f"median={np.median(norms):.1f} annihilates={bool(np.all((R @ A1) % q == 0))}")
        if label == "BKZ-8":
            order = np.argsort(norms)
            chosen = [i for i in order if norms[i] > q + 1e-9][:16]
            if len(chosen) < 16:
                chosen = list(order[:16])
            Y = R[chosen]
            yn = norms[chosen]
            beta_nom = np.maximum(1, np.round(1.45 * 0.75 * yn)).astype(np.int64)
            beta_crow = np.minimum(np.maximum(beta_nom + 1, np.round(2.0 * beta_nom)).astype(np.int64), q // 2 - 1)
            res = np.abs(S.cmod(Y @ e_true, q))
            log(f"  shortest16 nontrivial norms min={yn.min():.1f} max={yn.max():.1f}")
            log(f"  beta_nom [{beta_nom.min()}, {beta_nom.max()}] beta_crowley(capped) [{beta_crow.min()}, {beta_crow.max()}]")
            log(f"  true projected |Ye|: median={int(np.median(res))} max={res.max()} "
                f"rows<=beta_crow={int(np.sum(res <= beta_crow))}/16 alpha_star={float(np.max(res / beta_nom)):.3f}")


if __name__ == "__main__":
    main()
