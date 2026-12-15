#!/usr/bin/env python3
"""Walk variants at d=512, m=512 (square negacyclic instance, seed 2026).

W3: Babai nearest-plane walk on an LLL-reduced embedding basis.
W4: greedy coordinate-descent walks on sum of squared centered
    residuals, from Babai-clipped, zero, and random ternary starts.
W5: interval-width check for descending-column-norm DFS order.
"""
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


def local_search(A, b, s0, max_sweeps=300):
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
            col = A[:, j]
            cand = Ssum[:, None] + col[:, None] * (vals[None, :] - s[j])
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
    log(f"instance negacyclic d=512 m=512 seed=2026 true_objective={int(np.sum(e_true.astype(np.int64)**2))}")

    # W5: remaining-range widths along descending column-norm order.
    colnorm = np.linalg.norm(A.astype(np.float64), axis=0)
    order_desc = np.argsort(-colnorm)
    rem = np.sum(np.abs(A), axis=1).astype(np.int64)
    first_below = None
    widths = []
    rem_sorted = np.sum(np.abs(A[:, order_desc]), axis=1).astype(np.int64)
    cum = np.hstack([np.zeros((m, 1), dtype=np.int64),
                     np.cumsum(np.abs(A[:, order_desc]), axis=1)])
    total = cum[:, -1]
    for k in range(d):
        rem_k = total - cum[:, k]
        widths.append(int(np.min(rem_k)))
        if first_below is None and np.min(rem_k) < Q // 2:
            first_below = k
    log(f"W5 descending-order DFS: min_row_remaining_range < q/2 first at depth {first_below} "
        f"(min remaining range at depth 500 = {widths[500]}, at 505 = {widths[505]}, at 510 = {widths[510]})")

    # W3: embedding lattice Babai walk.
    log("W3: building embedding basis (1024x1024) and reducing with native LLL...")
    t0 = time.time()
    B = np.zeros((m + d, m + d), dtype=np.int64)
    B[:m, :m] = Q * np.eye(m, dtype=np.int64)
    B[m:, :m] = A.T
    B[m:, m:] = np.eye(d, dtype=np.int64)
    R = S._native_bkz_reduce(B, 2, 1)
    log(f"  native LLL secs={time.time()-t0:.1f}")
    t_target = np.concatenate([b, np.zeros(d, dtype=np.int64)])
    v = S.babai_nearest_plane(R, t_target)
    s_cand = v[m:]
    agree = float(np.mean(s_cand == s_true))
    tern = float(np.mean(np.abs(s_cand) <= 1))
    resid = S.cmod(b - A @ s_cand, Q)
    log(f"  Babai candidate: ternary_frac={tern:.3f} agreement_with_true={agree:.3f} "
        f"max|resid|={int(np.max(np.abs(resid)))} sum_sq={int(np.sum(resid.astype(np.int64)**2))}")

    # W4: greedy coordinate-descent walks.
    rng = np.random.default_rng(123)
    starts = {
        "babai_clipped": np.clip(s_cand, -1, 1).astype(np.int64),
        "zero": np.zeros(d, dtype=np.int64),
        "random": rng.integers(-1, 2, size=d, dtype=np.int64),
        "true_secret_control": s_true.copy(),
    }
    for name, s0 in starts.items():
        r0 = S.cmod(b - A @ s0, Q)
        obj0 = int(np.sum(r0.astype(np.int64) ** 2))
        agr0 = float(np.mean(s0 == s_true))
        t0 = time.time()
        s_fin, obj_fin, sweeps = local_search(A, b, s0)
        agr_fin = float(np.mean(s_fin == s_true))
        log(f"  W4 start={name}: obj {obj0} -> {obj_fin} sweeps={sweeps} secs={time.time()-t0:.1f} "
            f"agreement {agr0:.3f} -> {agr_fin:.3f} exact={bool(np.array_equal(s_fin, s_true))}")


if __name__ == "__main__":
    main()
