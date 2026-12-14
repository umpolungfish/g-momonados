#!/usr/bin/env python3
"""Measured conventional-vs-construction comparison for the hybrid solver.

Baselines, all on the same generated instances and the same dual
projection (Y from the solver's own BKZ fallback):
  1. nominal Boolean filter at beta_nom per row
  2. uniform widened Boolean filter at beta_crowley per row (2*beta_nom)
  3. Crowley-capped filter (t-bit survival with crowley_hits <= K)
  4. modular inversion of a square pivot subsystem (no noise model)
  5. pure GPU enumeration over 3^d states with a boolean bound,
     timed on one chunk and extrapolated linearly
True-secret retention is measured across several seeds.
"""
import ctypes
import math
import time
import numpy as np
import lwe_hybrid_solver as S


def gen_instance(seed, m, d, cfg):
    rng = np.random.default_rng(seed)
    A = rng.integers(0, cfg.q, size=(m, d), dtype=np.int64)
    s_true = rng.integers(-cfg.secret_bound, cfg.secret_bound + 1, size=d, dtype=np.int64)
    e_true = rng.choice([-1, 0, 1], size=m, p=[0.25, 0.5, 0.25]).astype(np.int64)
    e_true[0] = -2
    e_true[m // 2] = 2
    b = np.mod(A @ s_true + e_true, cfg.q)
    return A, b, s_true, e_true


def pipeline(A, b, cfg):
    m, d = A.shape
    d1, d2 = S.optimize_hybrid_split(m, d, cfg)
    A1, A2 = A[:, :d1], A[:, d1:]
    B_dual, piv = S.build_dual_qary_basis(A1, cfg.q)
    Y = S.select_independent_short_rows(
        S.bkz_reduce(B_dual, block_size=cfg.bkz_block_size), min(cfg.m_dual, m))
    A_proj = np.mod(Y @ A2, cfg.q)
    b_proj = np.mod(Y @ b, cfg.q)
    norms = np.linalg.norm(Y.astype(np.float64), axis=1)
    beta_nom = np.maximum(1, np.round(cfg.nom_sigma_mult * cfg.sigma_e_nom * norms)).astype(np.int32)
    beta_crow = np.maximum(beta_nom + 1, np.round(cfg.crowley_mult * beta_nom)).astype(np.int32)
    return d1, d2, A1, A2, Y, A_proj, b_proj, beta_nom, beta_crow


def expected_counts(beta_nom, beta_crow, q, n_states):
    bn = beta_nom.astype(np.float64)
    bc = beta_crow.astype(np.float64)
    p_core = (2 * bn + 1) / q
    p_band = 2 * (bc - bn) / q
    p_outer = (2 * bc + 1) / q
    # DP over rows: dp[k] = P(exactly k band rows, zero out rows)
    dp = np.zeros(len(bn) + 1)
    dp[0] = 1.0
    for i in range(len(bn)):
        ndp = dp * p_core[i]
        ndp[1:] += dp[:-1] * p_band[i]
        dp = ndp
    out = {
        "nominal": float(n_states * np.prod(p_core)),
        "uniform2beta": float(n_states * np.prod(p_outer)),
    }
    for K in (0, 3, 11, len(bn)):
        out[f"crowley_K{K}"] = float(n_states * np.sum(dp[:K + 1]))
    return out


def main():
    q = 3329
    # ---- Instance 1: the d=24 CLI instance, full survivor comparison ----
    cfg = S.HybridConfig(bkz_block_size=12)
    A, b, s_true, e_true = gen_instance(2026, 32, 24, cfg)
    d1, d2, A1, A2, Y, A_proj, b_proj, beta_nom, beta_crow = pipeline(A, b, cfg)
    max_chits = max(1, int(math.ceil(cfg.max_crowley_frac * Y.shape[0])))
    res_true = S.cmod(b_proj - A_proj @ s_true[d1:], q)
    ar = np.abs(res_true)
    alpha_star = float(np.max(ar / beta_nom))
    print(f"instance d=24 m=32 seed=2026 split d1={d1} d2={d2} m_dual={Y.shape[0]} Kmax={max_chits}")
    print(f"  Y row norms min={np.min(np.linalg.norm(Y,axis=1)):.1f} max={np.max(np.linalg.norm(Y,axis=1)):.1f}")
    print(f"  beta_nom range [{beta_nom.min()}, {beta_nom.max()}] beta_crowley range [{beta_crow.min()}, {beta_crow.max()}]")
    print(f"  true secret: nominal_pass={bool(np.all(ar <= beta_nom))} "
          f"crowley_hits={int(np.sum((ar > beta_nom) & (ar <= beta_crow)))} "
          f"violated={int(np.sum(ar > beta_crow))} "
          f"alpha_star(max|r|/beta_nom)={alpha_star:.3f}")

    radix = 2 * cfg.secret_bound + 1
    arm_lens = S.partition_arms(d2, radix)
    tables, arm_sizes = S.build_arm_tables(A_proj, q, cfg.secret_bound, arm_lens)
    n_states = int(np.prod(arm_sizes))
    print(f"  enumerated states={n_states} arms={arm_lens} sizes={arm_sizes}")

    def counts_for(bn, bc, cap, cfg_use):
        zfc, surv = S.sweep_sixteen3_hybrid(tables, arm_sizes, b_proj, bn, bc, q, cap, cfg_use)
        return zfc, len(surv)

    t0 = time.perf_counter()
    z_nom, n_nom = counts_for(beta_nom, beta_nom, max_chits, cfg)
    t_gpu_one = time.perf_counter() - t0
    _, n_k3 = counts_for(beta_nom, beta_crow, 3, cfg)
    _, n_k11 = counts_for(beta_nom, beta_crow, max_chits, cfg)
    _, n_uncapped = counts_for(beta_nom, beta_crow, 10 ** 9, cfg)
    z_uni, n_uni = counts_for(beta_crow, beta_crow, max_chits, cfg)
    print(f"  measured survivors: nominal={n_nom} (zfc={z_nom}) crowleyK3={n_k3} "
          f"crowleyK{max_chits}={n_k11} uncapped={n_uncapped} uniform2beta={n_uni}")
    print(f"  sanity uncapped==uniform: {n_uncapped == n_uni}")
    exp = expected_counts(beta_nom, beta_crow, q, n_states)
    print(f"  expected survivors (uniform-residual model): "
          f"nominal={exp['nominal']:.3g} uniform2beta={exp['uniform2beta']:.3g} "
          f"K3={exp['crowley_K3']:.3g} K{max_chits}={exp['crowley_K11']:.3g} uncapped={exp[f'crowley_K{Y.shape[0]}']:.3g}")

    cfg_cpu = S.HybridConfig(bkz_block_size=12, cuda_lib_path="/nonexistent/liblwe_hybrid.so")
    t0 = time.perf_counter()
    z_cpu, n_cpu = counts_for(beta_nom, beta_crow, max_chits, cfg_cpu)
    t_cpu_one = time.perf_counter() - t0
    print(f"  timing one sweep ({n_states} states): gpu_path={t_gpu_one*1000:.2f}ms "
          f"cpu_numpy={t_cpu_one*1000:.1f}ms cpu_survivors_match_gpu={n_cpu == n_k11}")

    # ---- Modular inversion diagnostic (no noise model) ----
    _, piv_full = S.build_dual_qary_basis(A, q)
    Binv_full = S.fq_matrix_inverse(np.mod(A[piv_full, :], q), q)
    s_inv = S.cmod(Binv_full @ np.mod(b[piv_full], q), q)
    print(f"  modular inversion on pivot subsystem: max|s_i|={int(np.max(np.abs(s_inv)))} "
          f"coords_with_|s|<=1={int(np.sum(np.abs(s_inv) <= 1))}/{A.shape[1]}")

    # ---- True-secret retention across seeds (dual projection only) ----
    print("retention across seeds (d=20, m=24, bkz=8):")
    for seed in (2026, 7, 1, 2, 3):
        cfg_s = S.HybridConfig(bkz_block_size=8)
        As, bs, ss, es = gen_instance(seed, 24, 20, cfg_s)
        d1s, d2s, _, _, _, Ap_s, bp_s, bn_s, bc_s = pipeline(As, bs, cfg_s)
        res_s = np.abs(S.cmod(bp_s - Ap_s @ ss[d1s:], q))
        nom = bool(np.all(res_s <= bn_s))
        viol = int(np.sum(res_s > bc_s))
        hits = int(np.sum((res_s > bn_s) & (res_s <= bc_s)))
        print(f"  seed={seed}: nominal_pass={nom} crowley_pass(attempt0)={viol == 0 and hits <= max_chits} "
              f"crowley_hits={hits} violated={viol} alpha_star={float(np.max(res_s / bn_s)):.3f}")

    # ---- Pure enumeration chunk timing (conventional GPU baseline) ----
    print("pure enumeration chunk timing (direct A, boolean bound 2, engine chunk):")
    lib = ctypes.CDLL("./liblwe_hybrid.so")
    lib.lwe_gpu_init.restype = ctypes.c_void_p
    lib.lwe_gpu_sweep_chunk.restype = ctypes.c_int
    arm_lens_full = S.partition_arms(24, 3, max_arm_states=81)
    tables_full, sizes_full = S.build_arm_tables(A, q, 1, arm_lens_full)
    flat = np.ascontiguousarray(np.vstack(tables_full), dtype=np.int32)
    sizes_arr = np.ascontiguousarray(sizes_full, dtype=np.uint32)
    b_arr = np.ascontiguousarray(b, dtype=np.int32)
    beta2 = np.full(A.shape[0], 2, dtype=np.int32)
    ctx = lib.lwe_gpu_init(
        ctypes.c_int(q), ctypes.c_int(A.shape[0]), ctypes.c_int(len(arm_lens_full)),
        sizes_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_uint32)),
        flat.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
        ctypes.c_uint64(flat.size),
        b_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
        beta2.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
        beta2.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
        beta2.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
        ctypes.c_uint32(65536),
    )
    assert ctx, "lwe_gpu_init failed for pure enumeration timing"
    chunk = 4_194_304
    out_idx = np.zeros(65536, dtype=np.uint64)
    out_st = np.zeros(65536, dtype=np.uint8)
    out_ch = np.zeros(65536, dtype=np.uint8)
    out_t2 = np.zeros(65536, dtype=np.uint8)
    out_n = ctypes.c_uint32(0)
    lib.lwe_gpu_sweep_chunk(ctypes.c_void_p(ctx), ctypes.c_uint64(0), ctypes.c_uint64(chunk),
                            ctypes.c_int(10 ** 9), ctypes.c_int(0),
                            out_idx.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)),
                            out_st.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                            out_ch.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                            out_t2.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                            ctypes.byref(out_n))
    reps = 20
    t0 = time.perf_counter()
    for _ in range(reps):
        lib.lwe_gpu_sweep_chunk(ctypes.c_void_p(ctx), ctypes.c_uint64(0), ctypes.c_uint64(chunk),
                                ctypes.c_int(10 ** 9), ctypes.c_int(0),
                                out_idx.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)),
                                out_st.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                                out_ch.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                                out_t2.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                                ctypes.byref(out_n))
    dt = (time.perf_counter() - t0) / reps
    lib.lwe_gpu_free(ctypes.c_void_p(ctx))
    per_1e6_ms = dt * 1000.0 / chunk * 1e6
    print(f"  chunk={chunk} states per_launch_ms={dt*1000:.3f} ms_per_1e6={per_1e6_ms:.4f}")
    for dd in (20, 24):
        total = 3.0 ** dd
        print(f"  extrapolated pure-enumeration sweep 3^{dd}={total:.3e} states: "
              f"{per_1e6_ms * total / 1e6 / 1000:.1f}s at the measured per-state rate")


if __name__ == "__main__":
    main()
