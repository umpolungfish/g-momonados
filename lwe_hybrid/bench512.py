#!/usr/bin/env python3
"""Scaling boundary for the annihilation hybrid at large d.

Part A: Gaussian-heuristic dual norm and required enumerated
dimension at ML-KEM sizes (analytic).
Part B: measured pass/fail pair at d=64 (m=64 square vs m=96),
dual norms, true-secret stats, and count-only sweep survivor counts.
Part C: full hybrid recovery attempt at the working side (m=96).
"""
import math
import time
import numpy as np
import lwe_hybrid_solver as S

Q = 3329
RATE_MS_PER_1E6 = 4.9110  # measured direct-A chunk rate, RTX 3060


def log(*a):
    print(*a, flush=True)


def gh_lambda1(m, d1, q=Q):
    return math.sqrt(m / (2.0 * math.pi * math.e)) * q ** (d1 / m)


def part_a():
    log("=== Part A: GH boundary at ML-KEM sizes (d_enum fixed at 13) ===")
    log("sigma_e=1.41 (ML-KEM CBD eta=2 scale); signal needs beta_crowley = 2.9*sigma_e*lambda1 < q/2")
    for (d, m, sig) in [(512, 512, 1.41), (512, 1024, 1.41), (512, 1536, 1.41),
                        (768, 768, 1.41), (1024, 1024, 1.41), (1024, 2048, 1.41),
                        (512, 512, 0.75)]:
        d1 = d - 13
        lam = gh_lambda1(m, d1)
        beta_crow = 2.9 * sig * lam
        # max d1/m ratio with beta_crow <= q/2:
        r_max = math.log((Q / 2) / (2.9 * sig * math.sqrt(m / (2 * math.pi * math.e)))) / math.log(Q)
        d_enum_needed = max(13, math.ceil(d - r_max * m))
        proj_sec = RATE_MS_PER_1E6 * (3.0 ** d_enum_needed) / 1e6 / 1000.0 if d_enum_needed < 300 else float("inf")
        log(f"d={d} m={m} sigma_e={sig}: lambda1_GH(d1={d1})={lam:.1f} "
            f"beta_crowley~{beta_crow:.0f} (q/2={Q//2}) signal={beta_crow < Q//2} "
            f"r_max={r_max:.3f} min_d_enum={d_enum_needed} enum_time~{proj_sec:.3g}s")


def count_only_sweep(tables, arm_sizes, b_proj, beta_nom, beta_crow, cap, q):
    total = int(np.prod(arm_sizes))
    idx = np.unravel_index(np.arange(total), arm_sizes)
    acc = np.full(total, 0x0C, dtype=np.uint8)
    chits = np.zeros(total, dtype=np.int64)
    boolean_ok = np.ones(total, dtype=bool)
    m_dual = b_proj.shape[0]
    for row in range(m_dual):
        s_mod = np.zeros(total, dtype=np.int64)
        for a in range(len(arm_sizes)):
            s_mod += tables[a][idx[a], row]
        r = np.abs(S.cmod(int(b_proj[row]) - (s_mod % q), q))
        bn = int(beta_nom[row]); bc = int(beta_crow[row])
        boolean_ok &= (r <= bn)
        ev = np.where(r <= bn, np.uint8(0x04), np.where(r <= bc, np.uint8(0x06), np.uint8(0x02)))
        chits += (ev == 0x06)
        acc = (acc & ev & 0x0C) | ((acc | ev) & 0x03)
    t_surv = (acc & 0x04) != 0
    return {
        "nominal": int(np.sum(boolean_ok)),
        "crowley_capped": int(np.sum(t_surv & (chits <= cap))),
        "uncapped": int(np.sum(t_surv)),
    }


def gen(seed, m, d, cfg):
    rng = np.random.default_rng(seed)
    A = rng.integers(0, cfg.q, size=(m, d), dtype=np.int64)
    s_true = rng.integers(-1, 2, size=d, dtype=np.int64)
    e_true = rng.choice([-1, 0, 1], size=m, p=[0.25, 0.5, 0.25]).astype(np.int64)
    e_true[0] = -2
    e_true[m // 2] = 2
    b = np.mod(A @ s_true + e_true, cfg.q)
    return A, b, s_true, e_true


def dual_pipeline(A, b, cfg):
    m, d = A.shape
    d1, d2 = S.optimize_hybrid_split(m, d, cfg)
    A1, A2 = A[:, :d1], A[:, d1:]
    B_dual, piv = S.build_dual_qary_basis(A1, cfg.q)
    Y = S.select_independent_short_rows(S.bkz_reduce(B_dual, block_size=cfg.bkz_block_size),
                                        min(cfg.m_dual, m))
    A_proj = np.mod(Y @ A2, cfg.q)
    b_proj = np.mod(Y @ b, cfg.q)
    norms = np.linalg.norm(Y.astype(np.float64), axis=1)
    beta_nom = np.maximum(1, np.round(cfg.nom_sigma_mult * cfg.sigma_e_nom * norms)).astype(np.int32)
    beta_crow = np.maximum(beta_nom + 1, np.round(cfg.crowley_mult * beta_nom)).astype(np.int32)
    return d1, d2, Y, A_proj, b_proj, beta_nom, beta_crow, norms


def part_b():
    log("=== Part B: measured boundary at d=64 (bkz=8 fallback) ===")
    cfg = S.HybridConfig(bkz_block_size=8)
    for m in (64, 96):
        A, b, s_true, e_true = gen(2026, m, 64, cfg)
        d1, d2, Y, A_proj, b_proj, beta_nom, beta_crow, norms = dual_pipeline(A, b, cfg)
        res = np.abs(S.cmod(b_proj - A_proj @ s_true[d1:], Q))
        cap = max(1, int(math.ceil(cfg.max_crowley_frac * Y.shape[0])))
        beta_crow_capped = np.minimum(beta_crow, Q // 2 - 1)
        log(f"m={m} d1={d1} d2={d2} Ynorms min={norms.min():.1f} max={norms.max():.1f} "
            f"GH={gh_lambda1(m, d1):.1f}")
        log(f"  beta_nom [{beta_nom.min()},{beta_nom.max()}] beta_crowley(capped) "
            f"[{beta_crow_capped.min()},{beta_crow_capped.max()}] cap={cap}")
        log(f"  true: nominal_pass={bool(np.all(res <= beta_nom))} "
            f"crowley_hits={int(np.sum((res > beta_nom) & (res <= beta_crow_capped)))} "
            f"violated={int(np.sum(res > beta_crow_capped))} alpha_star={float(np.max(res / beta_nom)):.3f}")
        arm_lens = S.partition_arms(d2, 3)
        tables, sizes = S.build_arm_tables(A_proj, Q, 1, arm_lens)
        counts = count_only_sweep(tables, sizes, b_proj, beta_nom, beta_crow_capped, cap, Q)
        log(f"  measured survivor counts over {int(np.prod(sizes))} states: {counts}")


def part_c():
    log("=== Part C: full hybrid recovery at d=64, m=96 (bkz=8) ===")
    cfg = S.HybridConfig(bkz_block_size=8)
    A, b, s_true, e_true = gen(2026, 96, 64, cfg)
    t0 = time.time()
    sols = S.solve_hybrid_lwe(A, b, cfg)
    log(f"solve secs={time.time()-t0:.1f} solutions={len(sols)}")
    for sol in sols:
        log(f"  d_red={sol.d_red} d_enum={sol.d_enum} zfc={sol.zfc_survivors} s16={sol.sixteen3_survivors} "
            f"crowley={sol.crowley_hits} exact_s={bool(np.array_equal(sol.s, s_true))} "
            f"exact_e={bool(np.array_equal(sol.e, e_true))}")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
