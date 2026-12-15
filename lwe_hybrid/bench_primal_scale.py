#!/usr/bin/env python3
"""Primal Babai agreement vs BKZ block size at d=512, m=512 square.
Embedding basis [[qI, 0], [A^T, I]] (1024x1024), native reduction,
Babai nearest plane to (b, 0), agreement with the true secret
(bench only), then greedy coordinate descent from the clipped
candidate."""
import time
import numpy as np
import lwe_hybrid_solver as S

Q = 3329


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


def local_search(A, b, s0, max_sweeps=60):
    s = s0.copy()
    Ssum = A @ s

    def obj_of(Sv):
        r = S.cmod(b - Sv, Q)
        return int(np.sum(r.astype(np.int64) ** 2))

    best = obj_of(Ssum)
    vals = np.array([-1, 0, 1], dtype=np.int64)
    for sweep in range(max_sweeps):
        changed = False
        for j in range(A.shape[1]):
            cand = Ssum[:, None] + A[:, j][:, None] * (vals[None, :] - s[j])
            r = S.cmod(b[:, None] - cand, Q)
            objs = np.sum(r.astype(np.int64) ** 2, axis=0)
            k = int(np.argmin(objs))
            if objs[k] < best:
                Ssum = cand[:, k].copy()
                s[j] = vals[k]
                best = int(objs[k])
                changed = True
        if not changed:
            return s, best, sweep + 1
    return s, best, max_sweeps


def main():
    m = d = 512
    A, b, s_true, e_true = gen_negacyclic(2026, m, d, Q, 256)
    B = np.zeros((m + d, m + d), dtype=np.int64)
    B[:m, :m] = Q * np.eye(m, dtype=np.int64)
    B[m:, :m] = A.T
    B[m:, m:] = np.eye(d, dtype=np.int64)
    target = np.concatenate([b, np.zeros(d, dtype=np.int64)])
    log("embedding basis built (1024x1024)")
    for block in (2, 8, 12, 16, 24):
        t0 = time.time()
        R = S.bkz_reduce(B, block_size=block)
        dt = time.time() - t0
        v = S.babai_nearest_plane(R, target)
        s_cand = v[m:]
        agree = float(np.mean(s_cand == s_true))
        tern = float(np.mean(np.abs(s_cand) <= 1))
        resid = S.cmod(b - A @ s_cand, Q)
        ss = int(np.sum(resid.astype(np.int64) ** 2))
        s_clip = np.clip(s_cand, -1, 1).astype(np.int64)
        s_fin, obj_fin, sweeps = local_search(A, b, s_clip)
        agr_fin = float(np.mean(s_fin == s_true))
        log(f"block={block}: reduce_secs={dt:.1f} babai_agree={agree:.3f} ternary_frac={tern:.3f} "
            f"resid_sumsq={ss} descent_obj={obj_fin} descent_agree={agr_fin:.3f} sweeps={sweeps} "
            f"exact={bool(np.array_equal(s_fin, s_true))}")


if __name__ == "__main__":
    main()
