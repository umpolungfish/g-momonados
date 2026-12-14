//! lwe_dual_navigate.rs: Module-LWE worked example over
//! R_q = Z_3329[X]/(X^4+1), module rank k=3, dimension d=12, m=16 rows.
//!
//! The 16x12 matrix A is negacyclic in each of its twelve 4x4 blocks, so A
//! is the coefficient matrix of three ring elements per row group acting on
//! a secret of three blocks of four ternary coordinates. The sweep splits
//! the secret into three 81-state arms (FSPLIT), precomputes each arm's
//! contribution mod q, and evaluates all 3^12 = 531441 secrets with the
//! SIXTEEN_3 truth meet: a row residual of magnitude at most beta passes
//! {T}, at most 2*beta passes {T,F} (the Crowley containment state), and
//! anything larger passes {F}. Folding with meet_t from the top element
//! {T,t} leaves the T bit set exactly when no row is {F}.
//!
//! Encoding: canonical `gpu_sixteen3_tensor_kernel` pack, big_t at bit 0,
//! big_f at bit 1, small_t at bit 2, small_f at bit 3. Under this pack
//! topT = 0x05, pure {T} = 0x01, Crowley {T,F} = 0x03, {F} = 0x02. The
//! source text this module builds used a relabeled pack (N=1, F=2,
//! T=4, B=8) in which the same states read 0x0C, 0x04, 0x06, 0x02; the
//! lane relabeling is big_t to bit 2, small_t to bit 3, big_f to bit 1,
//! small_f to bit 0, and the meets are identical under it. The CPU
//! control below folds with `imasm_core::imasm16_3::meet_t` itself, and
//! the byte meet used in the sweep is checked against it on all 65536
//! pack pairs.
//!
//! FFUSE return check: residuals of the surviving secret reproduce the
//! error vector exactly. The same three kernel-level facts (crystal
//! address of s_true, FFUSE residuals, Boolean rejection versus
//! SIXTEEN_3 retention) are proved by `rfl` in lean/LweWorkedExample.lean.

use cudarc::driver::{CudaContext, LaunchConfig, PushKernelArg};
use cudarc::nvrtc::{compile_ptx_with_opts, CompileOptions};
use imasm_core::imasm16_3::{meet_t, Reg16_3};
use std::time::Instant;

use crate::crystal_canonical::{decode_crystal, encode_crystal, CRYSTAL_RADICES, CRYSTAL_SIZE};

pub const Q: i64 = 3329;
pub const M_ROWS: usize = 16;
pub const N_STATES: u32 = 531_441;

pub const A_ROWS: [[i64; 12]; 16] = [
    [3017,2055,2156,1295, 322, 122,1818,1332,1070,2207,2284,2676],
    [2034,3017,2055,2156,1997, 322, 122,1818, 653,1070,2207,2284],
    [1173,2034,3017,2055,1511,1997, 322, 122,1045, 653,1070,2207],
    [1274,1173,2034,3017,3207,1511,1997, 322,1122,1045, 653,1070],
    [1155,1533,1936,1437,1648,1895,3160, 879,3149,2777,1288,3138],
    [1892,1155,1533,1936,2450,1648,1895,3160, 191,3149,2777,1288],
    [1393,1892,1155,1533, 169,2450,1648,1895,2041, 191,3149,2777],
    [1796,1393,1892,1155,1434, 169,2450,1648, 552,2041, 191,3149],
    [2098,1066,1620, 808,1766,2979,1931, 994, 123, 227,1970,3175],
    [2521,2098,1066,1620,2335,1766,2979,1931, 154, 123, 227,1970],
    [1709,2521,2098,1066,1398,2335,1766,2979,1359, 154, 123, 227],
    [2263,1709,2521,2098, 350,1398,2335,1766,3102,1359, 154, 123],
    [1993,3217,1869,1926, 892,1699,2491,2598,2743,2986,1281,2254],
    [1403,1993,3217,1869, 731, 892,1699,2491,1075,2743,2986,1281],
    [1460,1403,1993,3217, 838, 731, 892,1699,2048,1075,2743,2986],
    [ 112,1460,1403,1993,1630, 838, 731, 892, 343,2048,1075,2743],
];
pub const B_VEC: [i64; 16] = [98, 308, 2293, 248, 3181, 273, 464, 1987,
                             791, 243, 369, 1793, 3087, 1241, 221, 1469];
pub const S_TRUE: [i64; 12] = [1, -1, 0, 1, 0, 1, 1, -1, -1, 0, 1, 1];
pub const E_TRUE: [i64; 16] = [1, 0, -1, 1, -2, 1, 0, -1, 0, 1, 2, -1, 1, -1, 0, 1];

const fn build_patterns() -> [[i32; 4]; 81] {
    let mut out = [[0i32; 4]; 81];
    let mut idx = 0usize;
    while idx < 81 {
        let mut v = idx;
        let mut digs = [0i32; 4];
        let mut k = 4;
        while k > 0 {
            k -= 1;
            digs[k] = (v % 3) as i32 - 1;
            v /= 3;
        }
        out[idx] = digs;
        idx += 1;
    }
    out
}
pub const PATTERNS: [[i32; 4]; 81] = build_patterns();

pub fn centered_mod(x: i64) -> i64 {
    let r = ((x % Q) + Q) % Q;
    if r > Q / 2 { r - Q } else { r }
}

pub fn residuals(s: &[i64; 12]) -> [i64; 16] {
    let mut out = [0i64; 16];
    for row in 0..16 {
        let mut dot = 0i64;
        for j in 0..12 {
            dot += A_ROWS[row][j] * s[j];
        }
        out[row] = centered_mod(B_VEC[row] - dot);
    }
    out
}

pub fn pack(r: Reg16_3) -> u8 {
    (r.big_t as u8) | ((r.big_f as u8) << 1) | ((r.small_t as u8) << 2) | ((r.small_f as u8) << 3)
}

pub fn unpack(b: u8) -> Reg16_3 {
    Reg16_3 { big_t: b & 1 != 0, big_f: b & 2 != 0, small_t: b & 4 != 0, small_f: b & 8 != 0 }
}

/// Canonical byte form of `imasm16_3::meet_t`: positive lanes {T,t} meet,
/// negative lanes {F,f} join.
pub fn meet_byte(x: u8, y: u8) -> u8 {
    (x & y & 0x05) | ((x | y) & 0x0A)
}

pub fn top_t() -> Reg16_3 {
    Reg16_3 { big_t: true, big_f: false, small_t: true, small_f: false }
}

pub fn eval_row_reg(residual: i64, beta: i64) -> Reg16_3 {
    let ar = residual.abs();
    if ar <= beta {
        Reg16_3 { big_t: true, ..Reg16_3::default() }
    } else if ar <= 2 * beta {
        Reg16_3 { big_t: true, big_f: true, ..Reg16_3::default() }
    } else {
        Reg16_3 { big_f: true, ..Reg16_3::default() }
    }
}

/// SIXTEEN_3 evaluation of one secret, folded with the real
/// `imasm16_3::meet_t` from topT.
pub fn eval_secret_reg(s: &[i64; 12], beta: i64) -> Reg16_3 {
    let mut acc = top_t();
    for r in residuals(s) {
        acc = meet_t(acc, eval_row_reg(r, beta));
    }
    acc
}

pub fn zfc_accepts(s: &[i64; 12], beta: i64) -> bool {
    residuals(s).iter().all(|&r| r.abs() <= beta)
}

/// Arm tables P_blk[idx*16+row] = (A_block . pattern(idx)) mod q, values
/// in [0, q). This is the FSPLIT preparation the GPU kernel reads.
pub fn build_arms() -> [[i32; 81 * 16]; 3] {
    let mut arms = [[0i32; 81 * 16]; 3];
    for blk in 0..3 {
        for idx in 0..81 {
            for row in 0..16 {
                let mut sum = 0i64;
                for j in 0..4 {
                    sum += A_ROWS[row][blk * 4 + j] * PATTERNS[idx][j] as i64;
                }
                arms[blk][idx * 16 + row] = (((sum % Q) + Q) % Q) as i32;
            }
        }
    }
    arms
}

pub fn secret_of_index(idx: u32) -> [i64; 12] {
    let i0 = (idx / 6561) as usize;
    let rem = idx % 6561;
    let i1 = (rem / 81) as usize;
    let i2 = (rem % 81) as usize;
    let mut s = [0i64; 12];
    for (blk, pat_idx) in [(0usize, i0), (1, i1), (2, i2)] {
        for j in 0..4 {
            s[blk * 4 + j] = PATTERNS[pat_idx][j] as i64;
        }
    }
    s
}

pub fn crystal_addr_of(s: &[i64; 12]) -> Option<u32> {
    let mut coords = [0u32; 12];
    for j in 0..12 {
        coords[j] = (s[j] + 1) as u32;
    }
    encode_crystal(&coords)
}

pub struct CpuSweep {
    pub pure_t: u64,
    pub crowley: u64,
    pub eliminated_f: u64,
    pub other: u64,
    pub boolean_survivors: u64,
    pub survivors: Vec<([i64; 12], u8, u32)>,
}

/// Exhaustive CPU sweep over all 531441 ternary secrets using the
/// canonical byte meet (checked against `imasm16_3::meet_t` in `run`).
pub fn cpu_sweep(arms: &[[i32; 81 * 16]; 3], beta: i64) -> CpuSweep {
    let mut out = CpuSweep { pure_t: 0, crowley: 0, eliminated_f: 0, other: 0,
                             boolean_survivors: 0, survivors: Vec::new() };
    for idx in 0..N_STATES {
        let i0 = (idx / 6561) as usize;
        let rem = idx % 6561;
        let i1 = (rem / 81) as usize;
        let i2 = (rem % 81) as usize;
        let mut acc: u8 = 0x05; // topT
        let mut all_small = true;
        for row in 0..16 {
            let sum = arms[0][i0 * 16 + row] as i64
                + arms[1][i1 * 16 + row] as i64
                + arms[2][i2 * 16 + row] as i64;
            let r = centered_mod(B_VEC[row] - sum);
            let ar = r.abs();
            if ar > beta {
                all_small = false;
            }
            let ev: u8 = if ar <= beta { 0x01 } else if ar <= 2 * beta { 0x03 } else { 0x02 };
            acc = meet_byte(acc, ev);
        }
        if all_small {
            out.boolean_survivors += 1;
        }
        match acc {
            0x01 => out.pure_t += 1,
            0x03 => out.crowley += 1,
            0x02 => out.eliminated_f += 1,
            _ => out.other += 1,
        }
        if acc & 0x01 != 0 {
            let s = secret_of_index(idx);
            let addr = crystal_addr_of(&s).unwrap_or(0);
            out.survivors.push((s, acc, addr));
        }
    }
    out
}

pub fn negacyclic_block_count() -> usize {
    let mut good = 0usize;
    for rg in 0..4 {
        for cg in 0..3 {
            let mut a = [0i64; 4];
            for i in 0..4 {
                a[i] = A_ROWS[rg * 4 + i][cg * 4];
            }
            let mut block_ok = true;
            for i in 0..4 {
                for j in 0..4 {
                    let expected = if i >= j { a[i - j] } else { (-a[i + 4 - j]).rem_euclid(Q) };
                    if A_ROWS[rg * 4 + i][cg * 4 + j].rem_euclid(Q) != expected.rem_euclid(Q) {
                        block_ok = false;
                    }
                }
            }
            good += block_ok as usize;
        }
    }
    good
}

fn pow_mod(mut base: i64, mut e: i64, m: i64) -> i64 {
    let mut acc = 1i64;
    base = base.rem_euclid(m);
    while e > 0 {
        if e & 1 == 1 {
            acc = acc * base % m;
        }
        base = base * base % m;
        e >>= 1;
    }
    acc
}

/// Gauss-Jordan solution of A[0..12] x = b[0..12] mod 3329 (3329 is prime),
/// returned centered in (-1664, 1664].
pub fn solve_first12_mod_q() -> Option<[i64; 12]> {
    let n = 12usize;
    let mut aug = [[0i64; 13]; 12];
    for i in 0..n {
        for j in 0..n {
            aug[i][j] = A_ROWS[i][j].rem_euclid(Q);
        }
        aug[i][n] = B_VEC[i].rem_euclid(Q);
    }
    let mut where_ = [-1i64; 12];
    let mut row = 0usize;
    for col in 0..n {
        let mut sel: Option<usize> = None;
        for i in row..n {
            if aug[i][col] != 0 {
                sel = Some(i);
                break;
            }
        }
        let sel = sel?;
        aug.swap(row, sel);
        where_[col] = row as i64;
        let inv = pow_mod(aug[row][col], Q - 2, Q);
        for j in 0..13 {
            aug[row][j] = aug[row][j] * inv % Q;
        }
        for i in 0..n {
            if i != row && aug[i][col] != 0 {
                let factor = aug[i][col];
                for j in 0..13 {
                    aug[i][j] = (aug[i][j] - factor * aug[row][j]).rem_euclid(Q);
                }
            }
        }
        row += 1;
    }
    let mut sol = [0i64; 12];
    for i in 0..n {
        if where_[i] < 0 {
            return None;
        }
        sol[i] = aug[where_[i] as usize][n];
    }
    Some(sol)
}

const KERNEL_SRC: &str = r#"
#define Q_MLKEM 3329
#define Q_HALF  1664
#define M_ROWS  16
#define N_STATES 531441u

// Canonical gpu_sixteen3_tensor_kernel pack: big_t bit0 (1), big_f bit1 (2),
// small_t bit2 (4), small_f bit3 (8). meet_t ANDs the positive lanes
// {T,t} (mask 0x05) and ORs the negative lanes {F,f} (mask 0x0A), exactly
// imasm_core::imasm16_3::meet_t.
__device__ __forceinline__ unsigned char s16_meet_t(unsigned char x, unsigned char y) {
    return (unsigned char)((x & y & 0x05u) | ((x | y) & 0x0Au));
}

__device__ __forceinline__ unsigned char s16_truth_swap(unsigned char x) {
    // big_t <-> big_f (bits 0 and 1), small lanes unchanged.
    return (unsigned char)((x & 0x0Cu) | ((x & 0x02u) >> 1) | ((x & 0x01u) << 1));
}

__device__ __forceinline__ unsigned char row_eval_state(int abs_res, int beta_nom) {
    if (abs_res <= beta_nom)     return 0x01u; // {T}
    if (abs_res <= 2 * beta_nom) return 0x03u; // {T, F} = Crowley B-state
    return 0x02u;                              // {F}
}

__device__ __constant__ unsigned int CRYSTAL_STRIDES[12] = {
    4320000u, 864000u, 216000u, 43200u, 14400u, 2880u,
    960u,     240u,    48u,     12u,    4u,     1u
};

__device__ __forceinline__ unsigned int encode_ternary_crystal(unsigned int i0, unsigned int i1, unsigned int i2) {
    unsigned int idxs[3] = { i0, i1, i2 };
    unsigned int addr = 0;
    #pragma unroll
    for (int blk = 0; blk < 3; ++blk) {
        unsigned int v = idxs[blk];
        // base-3 digits in {0,1,2} representing {-1, 0, +1} + 1
        unsigned int d3 = v % 3u; v /= 3u;
        unsigned int d2 = v % 3u; v /= 3u;
        unsigned int d1 = v % 3u; v /= 3u;
        unsigned int d0 = v % 3u;
        addr += d0 * CRYSTAL_STRIDES[blk * 4 + 0];
        addr += d1 * CRYSTAL_STRIDES[blk * 4 + 1];
        addr += d2 * CRYSTAL_STRIDES[blk * 4 + 2];
        addr += d3 * CRYSTAL_STRIDES[blk * 4 + 3];
    }
    return addr;
}

extern "C" __global__ void gpu_lwe_dual_navigate(
    const int* __restrict__ P0,
    const int* __restrict__ P1,
    const int* __restrict__ P2,
    const int* __restrict__ b,
    int beta_nom,
    unsigned int* __restrict__ out_crystal_addrs,
    unsigned char* __restrict__ out_states,
    unsigned int* __restrict__ out_count,
    unsigned int max_out)
{
    unsigned int idx = blockIdx.x * blockDim.x + threadIdx.x;
    bool active = (idx < N_STATES);

    unsigned int i0 = 0, i1 = 0, i2 = 0;
    unsigned char acc = 0x05u; // topT = {T, t}

    if (active) {
        i0 = idx / 6561u;
        unsigned int rem = idx % 6561u;
        i1 = rem / 81u;
        i2 = rem % 81u;

        #pragma unroll
        for (int row = 0; row < M_ROWS; ++row) {
            int sum = P0[i0 * M_ROWS + row] + P1[i1 * M_ROWS + row] + P2[i2 * M_ROWS + row];
            int r = ((b[row] - sum) % Q_MLKEM + Q_MLKEM) % Q_MLKEM;
            if (r > Q_HALF) r -= Q_MLKEM;
            int ar = (r < 0) ? -r : r;
            acc = s16_meet_t(acc, row_eval_state(ar, beta_nom));
        }

        // Stage 3 self-reference check: truth_swap is its own inverse.
        unsigned char s3 = s16_truth_swap(acc);
        if (s16_truth_swap(s3) != acc) acc = 0x02u;
    }

    // Emit only surviving candidates with the big_t bit set
    // (pure {T} or Crowley {T, F}).
    bool hit = active && ((acc & 0x01u) != 0u);
    unsigned int mask = __ballot_sync(0xFFFFFFFFu, hit);
    if (mask == 0u) return;

    int lane = threadIdx.x & 31;
    int leader = __ffs(mask) - 1;
    unsigned int base = 0;
    if (lane == leader) base = atomicAdd(out_count, __popc(mask));
    base = __shfl_sync(0xFFFFFFFFu, base, leader);

    if (hit) {
        unsigned int rank = __popc(mask & ((1u << lane) - 1u));
        unsigned int out_i = base + rank;
        if (out_i < max_out) {
            out_crystal_addrs[out_i] = encode_ternary_crystal(i0, i1, i2);
            out_states[out_i] = acc;
        }
    }
}
"#;

pub fn run() -> String {
    let beta: i64 = 1;
    let mut out = String::from(
        "lwe_dual_navigate: Module-LWE over Z_3329[X]/(X^4+1), k=3, d=12, m=16, 531441 ternary secrets\n");
    let mut all_ok = true;
    let mut check = |out: &mut String, name: &str, ok: bool, detail: String| {
        all_ok &= ok;
        out.push_str(&format!("  [{}] {name}: {detail}\n",
                              if ok { "PASS" } else { "FAIL" }));
    };

    // Byte meet against the real imasm16_3::meet_t on every pack pair.
    let mut meet_bad = 0usize;
    for x in 0..16u8 {
        for y in 0..16u8 {
            if pack(meet_t(unpack(x), unpack(y))) != meet_byte(x, y) {
                meet_bad += 1;
            }
        }
    }
    check(&mut out, "byte_meet_eq_imasm16_3_meet_t", meet_bad == 0,
          format!("{meet_bad} mismatch(es) over 256 pack pairs"));

    let blocks = negacyclic_block_count();
    check(&mut out, "negacyclic_blocks", blocks == 12,
          format!("{blocks}/12 blocks negacyclic in R_q"));

    let res_true = residuals(&S_TRUE);
    let tail: Vec<usize> = res_true.iter().enumerate()
        .filter(|(_, &r)| r.abs() > beta).map(|(i, _)| i).collect();
    check(&mut out, "ffuse_residuals_eq_e_true", res_true == E_TRUE,
          format!("residuals(s_true) == e_true, tail rows |r|>1 at {tail:?}"));

    let zfc = zfc_accepts(&S_TRUE, beta);
    check(&mut out, "zfc_rejects_s_true", !zfc,
          format!("zfcAccepts(s_true, beta=1) = {zfc}"));

    let s_reg = eval_secret_reg(&S_TRUE, beta);
    let s_packed = pack(s_reg);
    let involution = s_reg.truth_swap().truth_swap() == s_reg;
    check(&mut out, "sixteen3_retains_s_true_crowley",
          s_reg.big_t && s_reg.big_f && !s_reg.small_t && !s_reg.small_f && involution,
          format!("eval16_3(s_true) = {{{}}} pack=0x{s_packed:02x}, truth_swap involution={involution}",
                  s_reg.name()));

    let coords_ok = CRYSTAL_RADICES.iter().all(|&r| r >= 3);
    let addr_true = crystal_addr_of(&S_TRUE);
    let decoded = addr_true.and_then(|a| decode_crystal(a));
    let expect_coords: [u32; 12] = [2, 0, 1, 2, 1, 2, 2, 0, 0, 1, 2, 2];
    check(&mut out, "crystal_embedding",
          coords_ok && CRYSTAL_SIZE == 17_280_000 && addr_true == Some(8_964_502)
              && decoded == Some(expect_coords),
          format!("radices all >= 3: {coords_ok}, CrystalAddr(s_true) = {addr_true:?}, decode = {decoded:?}"));

    let sol = solve_first12_mod_q();
    let (inv_first3_ok, inv_norm, inv_vec) = match sol {
        Some(s) => {
            let c: Vec<i64> = s.iter().map(|&x| if x > Q / 2 { x - Q } else { x }).collect();
            let norm = c.iter().map(|x| x.abs()).max().unwrap_or(0);
            (c[..3] == [-1160, -173, -1032], norm, c)
        }
        None => (false, 0, Vec::new()),
    };
    check(&mut out, "modular_inversion_first12", inv_first3_ok && inv_norm == 1349,
          format!("(A[0..12])^-1 b[0..12] centered = {inv_vec:?}, inf norm {inv_norm}"));

    // FSPLIT preparation and exhaustive CPU sweep (ground truth control).
    let t_prep = Instant::now();
    let arms = build_arms();
    let prep_ms = t_prep.elapsed().as_secs_f64() * 1000.0;
    let t_cpu = Instant::now();
    let sweep = cpu_sweep(&arms, beta);
    let cpu_ms = t_cpu.elapsed().as_secs_f64() * 1000.0;
    let total = sweep.pure_t + sweep.crowley + sweep.eliminated_f + sweep.other;
    let cpu_survivor_line = sweep.survivors.iter()
        .map(|(s, st, a)| format!("secret={s:?} state=0x{st:02x} addr={a}"))
        .collect::<Vec<_>>().join("; ");
    check(&mut out, "cpu_exhaustive_sweep",
          total == N_STATES as u64
              && sweep.boolean_survivors == 0
              && sweep.pure_t == 0
              && sweep.crowley == 1
              && sweep.eliminated_f == (N_STATES as u64 - 1)
              && sweep.other == 0
              && sweep.survivors.len() == 1
              && sweep.survivors[0].0 == S_TRUE
              && sweep.survivors[0].1 == 0x03
              && sweep.survivors[0].2 == 8_964_502,
          format!("states={total} pure_T={} crowley_TF={} eliminated_F={} other={} \
                   boolean_survivors={}; survivor: {cpu_survivor_line}",
                  sweep.pure_t, sweep.crowley, sweep.eliminated_f, sweep.other,
                  sweep.boolean_survivors));

    // GPU sweep through NVRTC, canonical pack.
    let ctx = match CudaContext::new(0) {
        Ok(c) => c,
        Err(e) => {
            out.push_str(&format!("  [FAIL] gpu_context: {e}\n"));
            out.push_str("\n  FAIL\n");
            return out;
        }
    };
    let stream = ctx.default_stream();
    let device_name = ctx.name().unwrap_or_else(|_| String::from("unknown device"));
    out.push_str(&format!("  device: {device_name}\n"));

    let ptx = match compile_ptx_with_opts(KERNEL_SRC, CompileOptions {
        include_paths: vec![String::from("/usr/local/cuda-12.4/targets/x86_64-linux/include")],
        arch: Some("compute_86"),
        ..Default::default()
    }) {
        Ok(p) => p,
        Err(e) => {
            out.push_str(&format!("  [FAIL] nvrtc_compile: {e}\n  FAIL\n"));
            return out;
        }
    };
    let module = match ctx.load_module(ptx) {
        Ok(m) => m,
        Err(e) => {
            out.push_str(&format!("  [FAIL] module_load: {e}\n  FAIL\n"));
            return out;
        }
    };
    let f = match module.load_function("gpu_lwe_dual_navigate") {
        Ok(f) => f,
        Err(e) => {
            out.push_str(&format!("  [FAIL] load_function: {e}\n  FAIL\n"));
            return out;
        }
    };

    let htod = |v: &[i32]| stream.clone_htod(v);
    let mut d_arms = Vec::new();
    for blk in 0..3 {
        match htod(&arms[blk]) {
            Ok(d) => d_arms.push(d),
            Err(e) => {
                out.push_str(&format!("  [FAIL] htod_arm{blk}: {e}\n  FAIL\n"));
                return out;
            }
        }
    }
    let b_host: Vec<i32> = B_VEC.iter().map(|&x| x as i32).collect();
    let d_b = match htod(&b_host) {
        Ok(d) => d,
        Err(e) => {
            out.push_str(&format!("  [FAIL] htod_b: {e}\n  FAIL\n"));
            return out;
        }
    };
    const MAX_OUT: u32 = 1024;
    let mut d_addr = match stream.alloc_zeros::<u32>(MAX_OUT as usize) {
        Ok(d) => d,
        Err(e) => { out.push_str(&format!("  [FAIL] alloc_addr: {e}\n  FAIL\n")); return out; }
    };
    let mut d_state = match stream.alloc_zeros::<u8>(MAX_OUT as usize) {
        Ok(d) => d,
        Err(e) => { out.push_str(&format!("  [FAIL] alloc_state: {e}\n  FAIL\n")); return out; }
    };
    let mut d_count = match stream.alloc_zeros::<u32>(1) {
        Ok(d) => d,
        Err(e) => { out.push_str(&format!("  [FAIL] alloc_count: {e}\n  FAIL\n")); return out; }
    };

    let beta_i32 = beta as i32;
    let blocks_u32 = N_STATES.div_ceil(256);
    let cfg = LaunchConfig { grid_dim: (blocks_u32, 1, 1), block_dim: (256, 1, 1),
                             shared_mem_bytes: 0 };
    let launch = |d_addr: &mut cudarc::driver::CudaSlice<u32>,
                  d_state: &mut cudarc::driver::CudaSlice<u8>,
                  d_count: &mut cudarc::driver::CudaSlice<u32>| {
        let mut builder = stream.launch_builder(&f);
        builder.arg(&d_arms[0]);
        builder.arg(&d_arms[1]);
        builder.arg(&d_arms[2]);
        builder.arg(&d_b);
        builder.arg(&beta_i32);
        builder.arg(d_addr);
        builder.arg(d_state);
        builder.arg(d_count);
        builder.arg(&MAX_OUT);
        unsafe { builder.launch(cfg) }
    };

    let t_first = Instant::now();
    if let Err(e) = launch(&mut d_addr, &mut d_state, &mut d_count) {
        out.push_str(&format!("  [FAIL] gpu_launch: {e}\n  FAIL\n"));
        return out;
    }
    if let Err(e) = stream.synchronize() {
        out.push_str(&format!("  [FAIL] gpu_sync: {e}\n  FAIL\n"));
        return out;
    }
    let first_ms = t_first.elapsed().as_secs_f64() * 1000.0;

    let gpu_count: Vec<u32> = match stream.clone_dtoh(&d_count) {
        Ok(v) => v,
        Err(e) => { out.push_str(&format!("  [FAIL] dtoh_count: {e}\n  FAIL\n")); return out; }
    };
    let gpu_addrs: Vec<u32> = match stream.clone_dtoh(&d_addr) {
        Ok(v) => v,
        Err(e) => { out.push_str(&format!("  [FAIL] dtoh_addr: {e}\n  FAIL\n")); return out; }
    };
    let gpu_states: Vec<u8> = match stream.clone_dtoh(&d_state) {
        Ok(v) => v,
        Err(e) => { out.push_str(&format!("  [FAIL] dtoh_state: {e}\n  FAIL\n")); return out; }
    };
    let n_gpu = gpu_count.first().copied().unwrap_or(0);
    let gpu_pairs: Vec<(u32, u8)> = (0..n_gpu.min(MAX_OUT) as usize)
        .map(|i| (gpu_addrs[i], gpu_states[i])).collect();
    let cpu_pairs: Vec<(u32, u8)> = sweep.survivors.iter().map(|(_, st, a)| (*a, *st)).collect();
    check(&mut out, "gpu_matches_cpu_sweep", gpu_pairs == cpu_pairs && n_gpu == 1,
          format!("gpu survivors {gpu_pairs:?} == cpu survivors {cpu_pairs:?}"));

    // Timing: warmup, then 200 launches. out_count accumulates one hit per
    // launch and stays below MAX_OUT (211 launches total).
    for _ in 0..10 {
        if launch(&mut d_addr, &mut d_state, &mut d_count).is_err() {
            break;
        }
    }
    let _ = stream.synchronize();
    const TIMED: usize = 200;
    let t_gpu = Instant::now();
    let mut timed_ok = true;
    for _ in 0..TIMED {
        if launch(&mut d_addr, &mut d_state, &mut d_count).is_err() {
            timed_ok = false;
            break;
        }
    }
    if let Err(e) = stream.synchronize() {
        out.push_str(&format!("  [FAIL] gpu_timed_sync: {e}\n  FAIL\n"));
        return out;
    }
    let timed_ms = t_gpu.elapsed().as_secs_f64() * 1000.0;
    let per_launch_ms = timed_ms / TIMED as f64;
    let per_1e6_ms = per_launch_ms * 1.0e6 / N_STATES as f64;
    check(&mut out, "gpu_timed_launches", timed_ok,
          format!("{TIMED} launches completed"));

    out.push_str(&format!(
        "  TIMING prep_arms_ms={prep_ms:.3} cpu_sweep_ms={cpu_ms:.3} \
         gpu_first_launch_sync_ms={first_ms:.3} gpu_per_launch_ms={per_launch_ms:.4} \
         gpu_ms_per_1e6_states={per_1e6_ms:.4} (states={N_STATES})\n"));
    out.push_str(if all_ok { "\n  PASS\n" } else { "\n  FAIL\n" });
    out
}
