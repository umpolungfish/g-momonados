#!/usr/bin/env python3
"""BKZ block scaling of nontrivial dual norms at d=512, m=512."""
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
    A1 = A[:, :499]
    Bdual, piv = S.build_dual_qary_basis(A1, q)
    log(f"dual basis shape={Bdual.shape} annihilates={bool(np.all((Bdual @ A1) % q == 0))}")
    for block in (12, 16, 20, 24, 32):
        t0 = time.time()
        R = S.bkz_reduce(Bdual, block_size=block)
        dt = time.time() - t0
        norms = np.linalg.norm(R.astype(np.float64), axis=1)
        below = int(np.sum(norms < q - 1e-9))
        at_q = int(np.sum(np.abs(norms - q) < 1e-9))
        nontriv = norms[norms > q + 1e-9]
        log(f"BKZ-{block}: secs={dt:.1f} min={norms.min():.1f} rows_below_q={below} "
            f"rows_at_q={at_q} min_nontrivial={nontriv.min() if len(nontriv) else float('nan'):.1f} "
            f"median={np.median(norms):.1f} annihilates={bool(np.all((R @ A1) % q == 0))}")


if __name__ == "__main__":
    main()
