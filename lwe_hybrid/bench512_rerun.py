#!/usr/bin/env python3
"""Isolated rerun of the bench512 measurements with current solver code
(tier-2 sweep, native BKZ). Parts A/B/C mirror bench512.py."""
import math
import time
import numpy as np
import lwe_hybrid_solver as S
from bench512 import gh_lambda1, count_only_sweep, gen, dual_pipeline, Q


def log(*a):
    print(*a, flush=True)


def main():
    log("=== Part A: GH boundary at ML-KEM sizes (d_enum fixed at 13) ===")
    for (d, m, sig) in [(512, 512, 1.41), (512, 1024, 1.41), (512, 1536, 1.41),
                        (768, 768, 1.41), (1024, 1024, 1.41), (1024, 2048, 1.41),
                        (512, 512, 0.75)]:
        d1 = d - 13
        lam = gh_lambda1(m, d1)
        beta_crow = 2.9 * sig * lam
        r_max = math.log((Q / 2) / (2.9 * sig * math.sqrt(m / (2 * math.pi * math.e)))) / math.log(Q)
        d_enum_needed = max(13, math.ceil(d - r_max * m))
        proj = 4.9110 * (3.0 ** d_enum_needed) / 1e6 / 1000.0 if d_enum_needed < 300 else float("inf")
        log(f"d={d} m={m} sigma_e={sig}: lambda1_GH(d1={d1})={lam:.1f} "
            f"beta_crowley~{beta_crow:.0f} (q/2={Q//2}) signal={beta_crow < Q//2} "
            f"r_max={r_max:.3f} min_d_enum={d_enum_needed} enum_time~{proj:.3g}s")

    log("=== Part B: measured boundary at d=64 (bkz=8, native reduction) ===")
    cfg = S.HybridConfig(bkz_block_size=8)
    for m in (64, 96):
        A, b, s_true, e_true = gen(2026, m, 64, cfg)
        d1, d2, Y, A_proj, b_proj, beta_nom, beta_crow, norms = dual_pipeline(A, b, cfg)
        res = np.abs(S.cmod(b_proj - A_proj @ s_true[d1:], Q))
        cap = max(1, int(math.ceil(cfg.max_crowley_frac * Y.shape[0])))
        beta_crow_capped = np.minimum(beta_crow, Q // 2 - 1)
        log(f"m={m} d1={d1} d2={d2} Ynorms min={norms.min():.1f} max={norms.max():.1f} GH={gh_lambda1(m, d1):.1f}")
        log(f"  beta_nom [{beta_nom.min()},{beta_nom.max()}] beta_crowley(capped) "
            f"[{beta_crow_capped.min()},{beta_crow_capped.max()}] cap={cap}")
        log(f"  true: nominal_pass={bool(np.all(res <= beta_nom))} "
            f"crowley_hits={int(np.sum((res > beta_nom) & (res <= beta_crow_capped)))} "
            f"violated={int(np.sum(res > beta_crow_capped))} alpha_star={float(np.max(res / beta_nom)):.3f}")
        arm_lens = S.partition_arms(d2, 3)
        tables, sizes = S.build_arm_tables(A_proj, Q, 1, arm_lens)
        counts = count_only_sweep(tables, sizes, b_proj, beta_nom, beta_crow_capped, cap, Q)
        log(f"  measured survivor counts over {int(np.prod(sizes))} states: {counts}")

    log("=== Part C: full hybrid recovery at d=64, m=96 (bkz=8) ===")
    A, b, s_true, e_true = gen(2026, 96, 64, cfg)
    t0 = time.time()
    sols = S.solve_hybrid_lwe(A, b, cfg)
    log(f"solve secs={time.time()-t0:.1f} solutions={len(sols)}")
    for sol in sols:
        log(f"  d_red={sol.d_red} d_enum={sol.d_enum} zfc={sol.zfc_survivors} s16={sol.sixteen3_survivors} "
            f"crowley={sol.crowley_hits} tier2={sol.tier2_hits} exact_s={bool(np.array_equal(sol.s, s_true))} "
            f"exact_e={bool(np.array_equal(sol.e, e_true))}")


if __name__ == "__main__":
    main()
