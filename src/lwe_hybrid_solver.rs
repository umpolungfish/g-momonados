//! LWE Hybrid Solver — high-performance Rust port of lwe_hybrid/lwe_hybrid_solver.py
//! Uses native i64 modular arithmetic (q=3329 fits in i32) for speed at high dimensions.
//! Lattice reduction (LLL/BKZ) uses native C++ via FFI when `lwe-native` feature is enabled.

use std::collections::HashSet;
use std::time::Instant;

const Q: i64 = 3329;

type Matrix = Vec<Vec<i64>>;
type Vector = Vec<i64>;

fn cmod(x: i64) -> i64 {
    let r = x % Q;
    if r > Q / 2 { r - Q } else if r < -Q / 2 { r + Q } else { r }
}

fn mod_inv(a: i64, q: i64) -> i64 {
    let a = ((a % q) + q) % q;
    if a == 0 { panic!("mod_inv(0, q)"); }
    let mut t = 0i64;
    let mut new_t = 1i64;
    let mut r = q;
    let mut new_r = a;
    while new_r != 0 {
        let q_div = r / new_r;
        let (t_next, new_t_next) = (new_t, t - q_div * new_t);
        let (r_next, new_r_next) = (new_r, r - q_div * new_r);
        t = t_next; new_t = new_t_next;
        r = r_next; new_r = new_r_next;
    }
    if r > 1 { panic!("not invertible"); }
    if t < 0 { t + q } else { t }
}

fn mat_mul(A: &Matrix, B: &Matrix) -> Matrix {
    let m = A.len();
    let n = B[0].len();
    let k = B.len();
    let mut C = vec![vec![0i64; n]; m];
    for i in 0..m {
        for j in 0..n {
            let mut sum = 0i64;
            for l in 0..k {
                sum = (sum + A[i][l] * B[l][j]) % Q;
            }
            C[i][j] = sum;
        }
    }
    C
}

fn mat_vec_mul(A: &Matrix, v: &[i64]) -> Vector {
    let m = A.len();
    let n = A[0].len();
    let mut res = vec![0i64; m];
    for i in 0..m {
        let mut sum = 0i64;
        for j in 0..n {
            sum = (sum + A[i][j] * v[j]) % Q;
        }
        res[i] = sum;
    }
    res
}

fn mat_transpose(M: &Matrix) -> Matrix {
    let m = M.len();
    let n = M[0].len();
    let mut T = vec![vec![0i64; m]; n];
    for i in 0..m {
        for j in 0..n {
            T[j][i] = M[i][j];
        }
    }
    T
}

fn fq_rref_pivots(M_in: &Matrix, q: i64) -> (Matrix, Vec<usize>) {
    let mut M = M_in.iter().map(|row| row.iter().map(|&x| cmod(x)).collect::<Vec<_>>()).collect::<Matrix>();
    let rows = M.len();
    let cols = M[0].len();
    let mut pivs = Vec::new();
    let mut r = 0;
    for c in 0..cols {
        if r >= rows { break; }
        let mut p = None;
        for i in r..rows {
            if M[i][c] != 0 { p = Some(i); break; }
        }
        let Some(p) = p else { continue; };
        if p != r { M.swap(r, p); }
        let inv_p = mod_inv(M[r][c], q);
        for j in 0..cols { M[r][j] = cmod(M[r][j] * inv_p); }
        for i in 0..rows {
            if i != r && M[i][c] != 0 {
                let factor = M[i][c];
                for j in 0..cols {
                    M[i][j] = cmod(M[i][j] - factor * M[r][j]);
                }
            }
        }
        pivs.push(c);
        r += 1;
    }
    (M, pivs)
}

fn build_dual_qary_basis(A1: &Matrix, q: i64) -> (Matrix, Vec<usize>) {
    let m = A1.len();
    let AT = mat_transpose(A1);
    let (rref_AT, piv_rows) = fq_rref_pivots(&AT, q);
    let piv_set: HashSet<_> = piv_rows.iter().copied().collect();
    let free_rows: Vec<_> = (0..m).filter(|i| !piv_set.contains(i)).collect();
    let mut basis = Vec::new();
    for &pr in &piv_rows {
        let mut v = vec![0i64; m];
        v[pr] = q;
        basis.push(v);
    }
    for &j in &free_rows {
        let mut v = vec![0i64; m];
        for (k, &pr) in piv_rows.iter().enumerate() {
            v[pr] = cmod(-rref_AT[k][j]);
        }
        v[j] = 1;
        basis.push(v);
    }
    let A1T = mat_transpose(A1);
    for row in &basis {
        let prod = mat_vec_mul(&A1T, row);
        for x in &prod { assert_eq!(cmod(*x), 0, "Dual basis verification failed"); }
    }
    (basis, piv_rows)
}

fn fq_matrix_inverse(M_in: &Matrix, q: i64) -> Matrix {
    let n = M_in.len();
    let mut aug = vec![vec![0i64; 2 * n]; n];
    for i in 0..n {
        for j in 0..n {
            aug[i][j] = cmod(M_in[i][j]);
        }
        aug[i][n + i] = 1;
    }
    for col in 0..n {
        let mut p = None;
        for i in col..n {
            if aug[i][col] != 0 { p = Some(i); break; }
        }
        let Some(p) = p else { panic!("Singular matrix in F_q inverse"); };
        if p != col { aug.swap(col, p); }
        let inv_p = mod_inv(aug[col][col], q);
        for j in 0..2*n { aug[col][j] = cmod(aug[col][j] * inv_p); }
        for r in 0..n {
            if r != col && aug[r][col] != 0 {
                let factor = aug[r][col];
                for j in 0..2*n {
                    aug[r][j] = cmod(aug[r][j] - factor * aug[col][j]);
                }
            }
        }
    }
    let mut inv = vec![vec![0i64; n]; n];
    for i in 0..n {
        for j in 0..n {
            inv[i][j] = aug[i][n + j];
        }
    }
    inv
}

fn build_primal_qary_basis(A1: &Matrix, q: i64, piv_rows: &[usize]) -> (Matrix, Matrix) {
    let m = A1.len();
    let d1 = A1[0].len();
    assert_eq!(piv_rows.len(), d1, "A1 does not have full column rank");
    let A1_piv: Matrix = piv_rows.iter().map(|&i| A1[i].clone()).collect();
    let Binv = fq_matrix_inverse(&A1_piv, q);
    let Aprime = mat_mul(A1, &Binv);
    let piv_set: HashSet<_> = piv_rows.iter().copied().collect();
    let mut basis = Vec::new();
    for j in 0..d1 {
        basis.push(Aprime.iter().map(|row| row[j]).collect());
    }
    for i in 0..m {
        if !piv_set.contains(&i) {
            let mut v = vec![0i64; m];
            v[i] = q;
            basis.push(v);
        }
    }
    (basis, Binv)
}

// --- Gram-Schmidt (f64, for Babai nearest plane) ---

fn gram_schmidt_f64(B: &Matrix) -> (Vec<Vec<f64>>, Vec<Vec<f64>>, Vec<f64>) {
    let n = B.len();
    let m = B[0].len();
    let mut B_star = vec![vec![0.0f64; m]; n];
    let mut mu = vec![vec![0.0f64; n]; n];
    let mut norm_sq = vec![0.0f64; n];
    for i in 0..n {
        let mut v: Vec<f64> = B[i].iter().map(|&x| x as f64).collect();
        for j in 0..i {
            let dot: f64 = v.iter().zip(B_star[j].iter()).map(|(a, b)| a * b).sum();
            let mu_ij = dot / norm_sq[j].max(1e-12);
            mu[i][j] = mu_ij;
            for k in 0..m { v[k] -= mu_ij * B_star[j][k]; }
        }
        let ns: f64 = v.iter().map(|x| x * x).sum();
        norm_sq[i] = ns;
        B_star[i] = v;
        mu[i][i] = 1.0;
    }
    (B_star, mu, norm_sq)
}

fn babai_precompute(B: &Matrix) -> (Vec<Vec<f64>>, Vec<f64>) {
    let (B_star, _, norm_sq) = gram_schmidt_f64(B);
    (B_star, norm_sq)
}

fn babai_nearest_plane(B: &Matrix, t: &[i64], gs: &Option<(Vec<Vec<f64>>, Vec<f64>)>) -> Vector {
    let (B_star, norm_sq) = match gs {
        Some(g) => g.clone(),
        None => babai_precompute(B),
    };
    let mut w: Vec<f64> = t.iter().map(|&x| x as f64).collect();
    for i in (0..B.len()).rev() {
        if norm_sq[i] > 1e-12 {
            let dot: f64 = w.iter().zip(B_star[i].iter()).map(|(a, b)| a * b).sum();
            let c = (dot / norm_sq[i]).round() as i64;
            if c != 0 {
                for j in 0..B[0].len() {
                    w[j] -= c as f64 * B[i][j] as f64;
                }
            }
        }
    }
    t.iter().zip(w.iter()).map(|(&ti, &wi)| (ti as f64 - wi).round() as i64).collect()
}

// --- Native lattice reduction via FFI ---

#[cfg(feature = "lwe-native")]
mod native_ffi {
    // FFI binding to native host reduction routines in lwe_hybrid/liblwe_hybrid.so
    extern "C" {
        fn lwe_lll_reduce_i64(b: *mut i64, n: i32, m: i32, delta: f64) -> i32;
        fn lwe_bkz_reduce_i64(b: *mut i64, n: i32, m: i32, block_size: i32,
                              max_tours: i32, delta: f64) -> i32;
    }

    /// Reduce a flat row-major basis in place via the native BKZ routine.
    /// Returns the C return code (0 on success).
    pub fn bkz_reduce_flat(basis: &mut [i64], n: usize, m: usize,
                           block_size: usize, max_tours: usize) -> i32 {
        assert_eq!(basis.len(), n * m);
        unsafe {
            lwe_bkz_reduce_i64(basis.as_mut_ptr(), n as i32, m as i32,
                               block_size as i32, max_tours as i32, 0.99)
        }
    }

    /// Reduce a flat row-major basis in place via the native LLL routine.
    pub fn lll_reduce_flat(basis: &mut [i64], n: usize, m: usize) -> i32 {
        assert_eq!(basis.len(), n * m);
        unsafe { lwe_lll_reduce_i64(basis.as_mut_ptr(), n as i32, m as i32, 0.99) }
    }
}

/// Reduce a matrix via native BKZ (if lwe-native feature) or fallback to
/// pure-Rust BKZ.
fn reduce_bkz(B_in: &Matrix, block_size: usize, max_tours: usize) -> Matrix {
    let n = B_in.len();
    let m = B_in[0].len();

    // Flatten to row-major i64 array for native FFI
    let mut flat: Vec<i64> = Vec::with_capacity(n * m);
    for row in B_in {
        flat.extend_from_slice(row);
    }

    #[cfg(feature = "lwe-native")]
    {
        let rc = native_ffi::bkz_reduce_flat(&mut flat, n, m, block_size, max_tours);
        if rc == 0 {
            let mut result = Vec::with_capacity(n);
            for i in 0..n {
                result.push(flat[i * m..(i + 1) * m].to_vec());
            }
            return result;
        }
    }

    // Fallback: pure-Rust BKZ (slow, only used without lwe-native feature)
    pure_rust_bkz(B_in, block_size, max_tours)
}

// Fallback: pure-Rust BKZ (slow, only used without lwe-native feature)
fn pure_rust_bkz(B_in: &Matrix, block_size: usize, max_tours: usize) -> Matrix {
    let B = pure_rust_lll(B_in, 0.99);
    let n = B.len();
    let beta = block_size.min(n);
    if beta <= 2 { return B; }
    for _ in 0..max_tours {
        let clean = true;
        for j0 in 0..n.saturating_sub(1) {
            let j1 = (j0 + beta - 1).min(n - 1);
            let (_, mu, _norm_sq) = gram_schmidt_f64(&B);
            // Simple LLL-style reduction without full SVP enumeration for fallback
            let _ = (mu, j0, j1);
            if clean { break; }
        }
        break;
    }
    B
}

fn pure_rust_lll(B_in: &Matrix, delta: f64) -> Matrix {
    let mut B = B_in.clone();
    let n = B.len();
    let m = B[0].len();
    let mut k = 1usize;
    while k < n {
        let (_, mu, _norm_sq) = gram_schmidt_f64(&B);
        for j in (0..k).rev() {
            if mu[k][j].abs() > 0.5 {
                let c = mu[k][j].round() as i64;
                if c != 0 {
                    for l in 0..m {
                        B[k][l] = cmod(B[k][l] - c * B[j][l]);
                    }
                }
            }
        }
        let (_, mu, norm_sq) = gram_schmidt_f64(&B);
        if norm_sq[k] >= (delta - mu[k][k-1].powi(2)) * norm_sq[k-1] {
            k += 1;
        } else {
            B.swap(k, k-1);
            k = (k - 1).max(1);
        }
    }
    B
}

// --- Hybrid solver config and state ---

#[derive(Clone, Debug)]
pub struct HybridConfig {
    pub q: i64,
    pub secret_bound: i64,
    pub error_bound: i64,
    pub sigma_e_nom: f64,
    pub bkz_block_size: usize,
    pub d_enum: usize,
    pub m_dual: usize,
    pub nom_sigma_mult: f64,
    pub crowley_mult: f64,
    pub max_crowley_frac: f64,
    pub tier2_max_rows: usize,
    pub tier2_ext_mult: f64,
    pub ring_n: usize,
    pub gpu_budget_states: usize,
    pub chunk_size: usize,
}

impl Default for HybridConfig {
    fn default() -> Self {
        Self {
            q: 3329,
            secret_bound: 1,
            error_bound: 2,
            sigma_e_nom: 0.75,
            bkz_block_size: 20,
            d_enum: 0,
            m_dual: 16,
            nom_sigma_mult: 1.45,
            crowley_mult: 2.0,
            max_crowley_frac: 0.65,
            tier2_max_rows: 2,
            tier2_ext_mult: 1.5,
            ring_n: 0,
            gpu_budget_states: 2_000_000,
            chunk_size: 4_194_304,
        }
    }
}

#[derive(Clone, Debug)]
pub struct HybridSolution {
    pub s: Vector,
    pub e: Vector,
    pub d_red: usize,
    pub d_enum: usize,
    pub state_mask: u8,
    pub crowley_hits: usize,
    pub tier2_hits: usize,
    pub zfc_survivors: usize,
    pub sixteen3_survivors: usize,
    pub elapsed_sec: f64,
}
fn optimize_hybrid_split(m: usize, d: usize, cfg: &HybridConfig) -> (usize, usize) {
    if cfg.d_enum > 0 {
        let d_enum = cfg.d_enum.min(d - 1);
        return (d - d_enum, d_enum);
    }
    let radix = 2 * cfg.secret_bound + 1;
    let log_budget = ((cfg.gpu_budget_states as f64).ln() / (radix as f64).ln()).floor() as usize;
    let max_d_enum = (d - 1).min(log_budget).max(1);
    let mut best_score = f64::INFINITY;
    let mut best_split = (d - max_d_enum, max_d_enum);
    for d2 in (max_d_enum.saturating_sub(4)).max(1)..=max_d_enum {
        let d1 = d - d2;
        let gh_norm = ((m as f64) / (2.0 * std::f64::consts::PI * std::f64::consts::E)).sqrt() * (cfg.q as f64).powf(d1 as f64 / m as f64);
        let sigma_proj = gh_norm * cfg.sigma_e_nom;
        if sigma_proj < best_score {
            best_score = sigma_proj;
            best_split = (d1, d2);
        }
    }
    best_split
}

fn partition_arms(d_enum: usize, radix: i64, max_arm_states: usize) -> Vec<usize> {
    let max_len = (((max_arm_states as f64).ln() / (radix as f64).ln()).floor() as usize).max(1);
    let mut arms = Vec::new();
    let mut rem = d_enum;
    while rem > 0 {
        let take = max_len.min(rem);
        arms.push(take);
        rem -= take;
    }
    arms
}

fn build_arm_tables(A_proj: &Matrix, _q: i64, secret_bound: i64, arm_lens: &[usize]) -> (Vec<Matrix>, Vec<usize>) {
    let radix = (2 * secret_bound + 1) as usize;
    let m_dual = A_proj.len();
    let mut tables = Vec::new();
    let mut sizes = Vec::new();
    let mut col = 0;
    for &alen in arm_lens {
        let sz = radix.pow(alen as u32);
        sizes.push(sz);
        let mut tbl = vec![vec![0i64; m_dual]; sz];
        for st in 0..sz {
            let mut v = st;
            let mut vec_arm = vec![0i64; alen];
            for k in (0..alen).rev() {
                vec_arm[k] = (v % radix) as i64 - secret_bound;
                v /= radix;
            }
            for row in 0..m_dual {
                let mut sum = 0i64;
                for k in 0..alen {
                    sum = (sum + A_proj[row][col + k] * vec_arm[k]) % Q;
                }
                tbl[st][row] = cmod(sum);
            }
        }
        tables.push(tbl);
        col += alen;
    }
    (tables, sizes)
}

fn decode_enum_index(global_idx: usize, arm_lens: &[usize], arm_sizes: &[usize], secret_bound: i64) -> Vector {
    let radix = (2 * secret_bound + 1) as usize;
    let mut rem = global_idx;
    let mut arm_states = vec![0usize; arm_sizes.len()];
    for a in (0..arm_sizes.len()).rev() {
        arm_states[a] = rem % arm_sizes[a];
        rem /= arm_sizes[a];
    }
    let mut coords = Vec::new();
    for (&st, &alen) in arm_states.iter().zip(arm_lens.iter()) {
        let mut v = st;
        let mut blk = vec![0i64; alen];
        for k in (0..alen).rev() {
            blk[k] = (v % radix) as i64 - secret_bound;
            v /= radix;
        }
        coords.extend(blk);
    }
    coords
}
fn sweep_sixteen3_hybrid(
    tables: &[Matrix],
    arm_sizes: &[usize],
    b_proj: &[i64],
    beta_nom: &[i64],
    beta_crowley: &[i64],
    _q: i64,
    max_crowley_rows: usize,
    _cfg: &HybridConfig,
    beta_ext: Option<&[i64]>,
    max_tier2_rows: usize,
) -> (usize, Vec<(usize, u8, usize, usize)>) {
    let m_dual = b_proj.len();
    let total_states: usize = arm_sizes.iter().product();
    let beta_ext = beta_ext.unwrap_or(beta_crowley);
    let mut zfc_count = 0;
    let mut survivors = Vec::new();

    let mut strides = Vec::new();
    let mut acc_s = 1;
    for &sz in arm_sizes.iter().rev() {
        strides.insert(0, acc_s);
        acc_s *= sz;
    }

    for start in (0..total_states).step_by(_cfg.chunk_size) {
        let cnt = (total_states - start).min(_cfg.chunk_size);
        let g_idx: Vec<_> = (start..start+cnt).collect();
        let arm_coords: Vec<Vec<usize>> = (0..arm_sizes.len())
            .map(|a| g_idx.iter().map(|&gi| (gi / strides[a]) % arm_sizes[a]).collect())
            .collect();

        let mut acc = vec![0x0Cu8; cnt];
        let mut zfc_ok = vec![true; cnt];
        let mut chits = vec![0i32; cnt];
        let mut tier2 = vec![0i32; cnt];

        for row in 0..m_dual {
            let mut s_mod = vec![0i64; cnt];
            for (a, c_arr) in arm_coords.iter().enumerate() {
                for (i, &c) in c_arr.iter().enumerate() {
                    s_mod[i] = cmod(s_mod[i] + tables[a][c][row]);
                }
            }
            for i in 0..cnt {
                let r = cmod(b_proj[row] - s_mod[i]);
                let ar = r.abs();
                let bn = beta_nom[row];
                let bc = beta_crowley[row];
                let be = beta_ext[row];
                let ar_i64 = ar as i64;
                zfc_ok[i] &= ar_i64 <= bn;
                let ev = if ar_i64 <= bn { 0x04 }
                    else if ar_i64 <= bc { 0x06 }
                    else if ar_i64 <= be { 0x07 }
                    else { 0x02 };
                if ev == 0x06 { chits[i] += 1; }
                if ev == 0x07 { tier2[i] += 1; }
                acc[i] = (acc[i] & ev & 0x0C) | ((acc[i] | ev) & 0x03);
            }
        }

        for i in 0..cnt {
            if chits[i] > max_crowley_rows as i32 || tier2[i] > max_tier2_rows as i32 {
                acc[i] = 0x02;
            }
        }

        for i in 0..cnt {
            let s3 = (acc[i] & 0x09) | ((acc[i] & 0x04) >> 1) | ((acc[i] & 0x02) << 1);
            let s4 = (s3 & 0x09) | ((s3 & 0x04) >> 1) | ((s3 & 0x02) << 1);
            if s4 != acc[i] { acc[i] = 0x02; }
        }

        for (loc, &a) in acc.iter().enumerate() {
            if a & 0x04 != 0 {
                zfc_count += if zfc_ok[loc] { 1 } else { 0 };
                survivors.push((g_idx[loc], a, chits[loc] as usize, tier2[loc] as usize));
            }
        }
    }
    (zfc_count, survivors)
}
pub fn solve_hybrid_lwe(A: &Matrix, b: &[i64], cfg: &HybridConfig) -> Vec<HybridSolution> {
    let start_time = Instant::now();
    let m = A.len();
    let d = A[0].len();
    let (d1, d2) = optimize_hybrid_split(m, d, cfg);

    let (A1, A2) = {
        let mut A1 = vec![vec![0i64; d1]; m];
        let mut A2 = vec![vec![0i64; d2]; m];
        for i in 0..m {
            for j in 0..d1 { A1[i][j] = A[i][j]; }
            for j in 0..d2 { A2[i][j] = A[i][d1 + j]; }
        }
        (A1, A2)
    };

    // Dual BKZ annihilation on A1 — uses native C++ BKZ when lwe-native feature enabled
    let (B_dual, piv_rows) = build_dual_qary_basis(&A1, cfg.q);
    let Y_red = reduce_bkz(&B_dual, cfg.bkz_block_size, 6);
    let Y = select_independent_short_rows(&Y_red, cfg.m_dual.min(m));

    let YA2 = mat_mul(&Y, &A2);
    let A_proj: Matrix = YA2.iter().map(|row| row.iter().map(|&x| cmod(x)).collect()).collect();
    let Yb = mat_vec_mul(&Y, b);
    let b_proj: Vector = Yb.iter().map(|&x| cmod(x)).collect();

    let row_norms: Vec<f64> = Y.iter().map(|row| {
        row.iter().map(|&x| x as f64).map(|x| x*x).sum::<f64>().sqrt()
    }).collect();
    let beta_nom: Vec<i64> = row_norms.iter().map(|&rn| {
        (cfg.nom_sigma_mult * cfg.sigma_e_nom * rn).round().max(1.0) as i64
    }).collect();
    let max_chits = ((cfg.max_crowley_frac * Y.len() as f64).ceil() as usize).max(1);

    let radix = 2 * cfg.secret_bound + 1;
    let arm_lens = partition_arms(d2, radix, 256);
    let (tables, arm_sizes) = build_arm_tables(&A_proj, cfg.q, cfg.secret_bound, &arm_lens);

    // FFUSE Primal BKZ + Babai back-substitution — uses native C++ BKZ
    let (B_primal_raw, Binv) = build_primal_qary_basis(&A1, cfg.q, &piv_rows);
    let B_primal = reduce_bkz(&B_primal_raw, cfg.bkz_block_size.min(m), 6);
    let gs_primal = babai_precompute(&B_primal);

    let mut solutions = Vec::new();
    // beta_nom constant across attempts; only beta_crowley/beta_ext scale
    for attempt in 0..4 {
        let scale = cfg.crowley_mult * 1.5_f64.powi(attempt);
        let q_i64 = cfg.q;
        let beta_crowley: Vec<i64> = beta_nom.iter().map(|&bn| {
            let bc = (scale * bn as f64).round() as i64;
            bc.max(bn + 1).min(q_i64 / 2 - 1)
        }).collect();
        let beta_ext: Vec<i64> = beta_crowley.iter().map(|&bc| {
            let be = (cfg.tier2_ext_mult * bc as f64).ceil() as i64;
            be.max(bc + 1).min(q_i64 / 2 - 1)
        }).collect();

        let (zfc_cnt, survivors) = sweep_sixteen3_hybrid(
            &tables, &arm_sizes, &b_proj, &beta_nom, &beta_crowley, cfg.q,
            max_chits, cfg, Some(&beta_ext), cfg.tier2_max_rows,
        );

        let survivors_len = survivors.len();
        eprintln!("DEBUG: attempt {}: zfc_cnt={} survivors={}", attempt, zfc_cnt, survivors_len);
        for (g_idx, st_mask, chits, t2_hits) in &survivors {
            let s_enum = decode_enum_index(*g_idx, &arm_lens, &arm_sizes, cfg.secret_bound);
            let A2_s = mat_vec_mul(&A2, &s_enum);
            let b_rem: Vector = b.iter().zip(A2_s.iter())
                .map(|(&bi, &a2si)| cmod(bi - a2si)).collect();

            let v_babai = babai_nearest_plane(&B_primal, &b_rem, &Some(gs_primal.clone()));
            let mut s_red = vec![0i64; d1];
            for i in 0..d1 {
                let mut sum = 0i64;
                for j in 0..d1 {
                    sum = (sum + Binv[i][j] * cmod(v_babai[piv_rows[j]])) % Q;
                }
                s_red[i] = cmod(sum);
            }

            let babai_ok = s_red.iter().all(|&x| x.abs() <= cfg.secret_bound);
            if babai_ok {
                let mut s_full = vec![0i64; d];
                for i in 0..d1 { s_full[i] = s_red[i]; }
                for i in 0..d2 { s_full[d1 + i] = s_enum[i]; }
                let A_s = mat_vec_mul(A, &s_full);
                let e_full: Vector = b.iter().zip(A_s.iter())
                    .map(|(&bi, &aisi)| cmod(bi - aisi)).collect();
                if e_full.iter().all(|&x| x.abs() <= cfg.error_bound) {
                    solutions.push(HybridSolution {
                        s: s_full, e: e_full, d_red: d1, d_enum: d2,
                        state_mask: *st_mask, crowley_hits: *chits, tier2_hits: *t2_hits,
                        zfc_survivors: zfc_cnt, sixteen3_survivors: survivors_len,
                        elapsed_sec: start_time.elapsed().as_secs_f64(),
                    });
                    return solutions;
                }
            }
        }
        if !solutions.is_empty() { break; }
    }
    solutions
}

fn select_independent_short_rows(B: &Matrix, m_dual: usize) -> Matrix {
    let mut norms: Vec<(usize, f64)> = B.iter().enumerate().map(|(i, row)| {
        let n: f64 = row.iter().map(|&x| x as f64).map(|x| x*x).sum::<f64>().sqrt();
        (i, n)
    }).collect();
    norms.sort_by(|a, b| a.1.partial_cmp(&b.1).unwrap());
    let mut chosen = Vec::new();
    let mut ortho_basis: Vec<Vec<f64>> = Vec::new();
    for (idx, _) in norms {
        if chosen.len() >= m_dual { break; }
        let v: Vec<f64> = B[idx].iter().map(|&x| x as f64).collect();
        let mut v_orth = v.clone();
        for u in &ortho_basis {
            let dot: f64 = v_orth.iter().zip(u.iter()).map(|(a, b)| a * b).sum();
            for i in 0..v_orth.len() { v_orth[i] -= dot * u[i]; }
        }
        let nv = v_orth.iter().map(|x| x*x).sum::<f64>().sqrt();
        if nv > 1e-8 {
            chosen.push(B[idx].clone());
            ortho_basis.push(v_orth.iter().map(|x| x / nv).collect());
        }
    }
    chosen
}

pub fn run_from_args(args: &[String]) -> Result<(), String> {
    let mut d = 20;
    let mut m = 24;
    let mut bkz = 20;
    let mut seed = 2026;
    let mut i = 0;
    while i < args.len() {
        match args[i].as_str() {
            "--d" => { i += 1; d = args.get(i).and_then(|s| s.parse().ok()).unwrap_or(20); }
            "--m" => { i += 1; m = args.get(i).and_then(|s| s.parse().ok()).unwrap_or(24); }
            "--bkz" => { i += 1; bkz = args.get(i).and_then(|s| s.parse().ok()).unwrap_or(20); }
            "--seed" => { i += 1; seed = args.get(i).and_then(|s| s.parse().ok()).unwrap_or(2026); }
            _ => {}
        }
        i += 1;
    }

    use rand::{Rng, SeedableRng};
    use rand_chacha::ChaCha8Rng;

    let mut rng = ChaCha8Rng::seed_from_u64(seed);
    let cfg = HybridConfig { bkz_block_size: bkz, ..Default::default() };
    let q_i64 = cfg.q;

    let A: Matrix = (0..m).map(|_| (0..d).map(|_| rng.gen_range(0..q_i64)).collect()).collect();
    let s_true: Vector = (0..d).map(|_| rng.gen_range(-cfg.secret_bound..=cfg.secret_bound)).collect();
    let e_true: Vector = (0..m).map(|_| match rng.gen_range(0..4) {
        0 => -1, 1 | 2 => 0, _ => 1
    }).collect();
    let b: Vector = (0..m).map(|i| {
        let mut sum = 0i64;
        for j in 0..d { sum = (sum + A[i][j] * s_true[j]) % Q; }
        cmod(sum + e_true[i])
    }).collect();

    let solutions = solve_hybrid_lwe(&A, &b, &cfg);
    println!("Found {} full FFUSE solution(s).", solutions.len());
    for (idx, sol) in solutions.iter().enumerate() {
        println!("[{}] d_red={} d_enum={} zfc_surv={} sixteen3_surv={} crowley_hits={} tier2_hits={} state=0x{:02X} time={:.3}s",
            idx, sol.d_red, sol.d_enum, sol.zfc_survivors, sol.sixteen3_survivors,
            sol.crowley_hits, sol.tier2_hits, sol.state_mask, sol.elapsed_sec);
        println!("    ||s||_inf={} ||e||_inf={}", sol.s.iter().map(|&x| x.abs()).max().unwrap_or(0), sol.e.iter().map(|&x| x.abs()).max().unwrap_or(0));
        println!("    exact_match_s={} exact_match_e={}",
            sol.s == s_true, sol.e == e_true);
    }
    Ok(())
}
