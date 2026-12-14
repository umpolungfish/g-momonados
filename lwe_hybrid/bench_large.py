#!/usr/bin/env python3
"""Larger-size comparison: hybrid attack at d=40, and a stressed-noise
regime at d=32 where uniform widening produces measurable false
positives. Run from lwe_hybrid/ (quantities print with flush=True)."""
import math
import time
import numpy as np
import lwe_hybrid_solver as S
from bench_conventional import expected_counts


def log(*a):
    print(*a, flush=True)


def gen_cli(seed, m, d, cfg):
    rng = np.random.default_rng(seed)
    A = rng.integers(0, cfg.q, size=(m, d), dtype=np.int64)
    s_true = rng.integers(-cfg.secret_bound, cfg.secret_bound + 1, size=d, dtype=np.int64)
    e_true = rng.choice([-1, 0, 1], size=m, p=[0.25, 0.5, 0.25]).astype(np.int64)
    e_true[0] = -2
    e_true[m // 2] = 2
    b = np.mod(A @ s_true + e_true, cfg.q)
    return A, b, s_true, e_true


def part1():
    log("=== Part 1: full hybrid recovery at d=40, m=48 (bkz=8 fallback) ===")
    cfg = S.HybridConfig(bkz_block_size=8)
    A, b, s_true, e_true = gen_cli(2026, 48, 40, cfg)
    t0 = time.time()
    sols = S.solve_hybrid_lwe(A, b, cfg)
    dt = time.time() - t0
    log(f"solve secs={dt:.1f} solutions={len(sols)}")
    for sol in sols:
        log(f"  d_red={sol.d_red} d_enum={sol.d_enum} zfc={sol.zfc_survivors} "
            f"s16={sol.sixteen3_survivors} crowley={sol.crowley_hits} "
            f"exact_s={bool(np.array_equal(sol.s, s_true))} exact_e={bool(np.array_equal(sol.e, e_true))}")
    rate_ms_per_1e6 = 4.9110  # measured direct-A chunk rate, d=24 instance
    for dd in (32, 40):
        total = 3.0 ** dd
        secs = rate_ms_per_1e6 * total / 1e6 / 1000.0
        log(f"  pure enumeration extrapolation 3^{dd}={total:.3e} states: {secs:.3g}s "
            f"({secs/31557600:.3g} years) at {rate_ms_per_1e6} ms/1e6 states (lower-bound rate from d=24 chunk)")


def part2():
    log("=== Part 2: stressed regime d=32, m=40, stronger noise, m_dual=6 ===")
    q = 3329
    cfg = S.HybridConfig(q=q, sigma_e_nom=1.26, bkz_block_size=8, m_dual=6)
    rng = np.random.default_rng(99)
    m, d = 40, 32
    A = rng.integers(0, q, size=(m, d), dtype=np.int64)
    s_true = rng.integers(-1, 2, size=d, dtype=np.int64)
    e_true = rng.choice([-2, -1, 0, 1, 2], size=m, p=[0.1, 0.2, 0.4, 0.2, 0.1]).astype(np.int64)
    b = np.mod(A @ s_true + e_true, q)
    d1, d2 = S.optimize_hybrid_split(m, d, cfg)
    A1, A2 = A[:, :d1], A[:, d1:]
    log(f"split d1={d1} d2={d2}; building dual basis and reducing (bkz=8)...")
    B_dual, piv = S.build_dual_qary_basis(A1, q)
    Y = S.select_independent_short_rows(S.bkz_reduce(B_dual, block_size=8), 6)
    norms = np.linalg.norm(Y.astype(np.float64), axis=1)
    beta_nom = np.maximum(1, np.round(cfg.nom_sigma_mult * cfg.sigma_e_nom * norms)).astype(np.int32)
    beta_crow = np.maximum(beta_nom + 1, np.round(cfg.crowley_mult * beta_nom)).astype(np.int32)
    A_proj = np.mod(Y @ A2, q)
    b_proj = np.mod(Y @ b, q)
    res_true = np.abs(S.cmod(b_proj - A_proj @ s_true[d1:], q))
    hits_true = int(np.sum((res_true > beta_nom) & (res_true <= beta_crow)))
    log(f"Y norms={np.round(norms,1).tolist()}")
    log(f"beta_nom={beta_nom.tolist()} beta_crowley={beta_crow.tolist()}")
    log(f"true secret: nominal_pass={bool(np.all(res_true <= beta_nom))} crowley_hits={hits_true} "
        f"violated={int(np.sum(res_true > beta_crow))} alpha_star={float(np.max(res_true / beta_nom)):.3f}")
    arm_lens = S.partition_arms(d2, 3)
    tables, arm_sizes = S.build_arm_tables(A_proj, q, 1, arm_lens)
    n_states = int(np.prod(arm_sizes))
    log(f"enumerated states={n_states} arms={arm_lens}")

    def cnt(bn, bc, cap):
        _, surv = S.sweep_sixteen3_hybrid(tables, arm_sizes, b_proj, bn, bc, q, cap, cfg)
        return len(surv)

    log(f"measured survivors: nominal={cnt(beta_nom, beta_nom, 10**9)} "
        f"uniform2beta={cnt(beta_crow, beta_crow, 10**9)} "
        f"crowleyK1={cnt(beta_nom, beta_crow, 1)} "
        f"crowleyK2={cnt(beta_nom, beta_crow, 2)} "
        f"uncapped={cnt(beta_nom, beta_crow, 10**9)}")
    exp = expected_counts(beta_nom, beta_crow, q, n_states)
    log(f"expected survivors: nominal={exp['nominal']:.3g} uniform2beta={exp['uniform2beta']:.3g} "
        f"K1(via DP k<=1)={exp['crowley_K0'] + float(n_states * 0):.3g} "
        f"(DP table: {[round(float(exp[k]),4) for k in exp]})")
    # exact DP expected for K=1, K=2 from the same polynomial used in expected_counts:
    bn = beta_nom.astype(np.float64); bc = beta_crow.astype(np.float64)
    p_core = (2 * bn + 1) / q; p_band = 2 * (bc - bn) / q
    dp = np.zeros(len(bn) + 1); dp[0] = 1.0
    for i in range(len(bn)):
        ndp = dp * p_core[i]; ndp[1:] += dp[:-1] * p_band[i]; dp = ndp
    for K in (0, 1, 2, 6):
        log(f"  expected crowley K={K}: {n_states * float(np.sum(dp[:K+1])):.4g}")


if __name__ == "__main__":
    part1()
    part2()
