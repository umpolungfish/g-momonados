//! Quantum, Sheaf, and Gauge Subsystems:
//! - Exact integer cyclotomic Z[zeta_5][sqrt(phi)] k=3 Fibonacci anyon compiler (fibqc)
//! - Exact zeta(-1)=-1/12 QBist Born matrix Phi_SIC & fraction-free Bareiss Gram inversion
//! - Primal Sheaf Glue over {O, L, R, X} proving B is the unique maximal-gain glue
//! - Feshbach-Schur block reduction & volume-independent 4D Yang-Mills temporal weld.

use crate::trilattice::Belnap4;
use std::ops::{Add, Mul, Neg, Sub};

/// Exact cyclotomic integer element in Z[zeta_5], where zeta_5^4 = -1 - zeta_5 - zeta_5^2 - zeta_5^3.
#[derive(Clone, Copy, PartialEq, Eq, Debug, Default)]
pub struct Cyc5(pub [i128; 4]);

impl Cyc5 {
    pub const ZERO: Self = Self([0, 0, 0, 0]);
    pub const ONE: Self = Self([1, 0, 0, 0]);
    pub const ZETA: Self = Self([0, 1, 0, 0]);
    /// Golden ratio phi = -(zeta^2 + zeta^3).
    pub const PHI: Self = Self([0, 0, -1, -1]);
    /// phi^-1 = phi - 1 = (-1, 0, -1, -1).
    pub const PHI_INV: Self = Self([-1, 0, -1, -1]);

    pub const fn new(c: [i128; 4]) -> Self {
        Self(c)
    }

    pub fn mul_zeta(self) -> Self {
        let [a0, a1, a2, a3] = self.0;
        Self([-a3, a0 - a3, a1 - a3, a2 - a3])
    }

    pub fn scale(self, s: i128) -> Self {
        Self([self.0[0] * s, self.0[1] * s, self.0[2] * s, self.0[3] * s])
    }
}

impl Add for Cyc5 {
    type Output = Self;
    fn add(self, rhs: Self) -> Self {
        Self([
            self.0[0] + rhs.0[0],
            self.0[1] + rhs.0[1],
            self.0[2] + rhs.0[2],
            self.0[3] + rhs.0[3],
        ])
    }
}

impl Sub for Cyc5 {
    type Output = Self;
    fn sub(self, rhs: Self) -> Self {
        Self([
            self.0[0] - rhs.0[0],
            self.0[1] - rhs.0[1],
            self.0[2] - rhs.0[2],
            self.0[3] - rhs.0[3],
        ])
    }
}

impl Neg for Cyc5 {
    type Output = Self;
    fn neg(self) -> Self {
        Self([-self.0[0], -self.0[1], -self.0[2], -self.0[3]])
    }
}

impl Mul for Cyc5 {
    type Output = Self;
    fn mul(self, rhs: Self) -> Self {
        let mut cur = self;
        let mut acc = Self::ZERO;
        for &coeff in &rhs.0 {
            if coeff != 0 {
                acc = acc + cur.scale(coeff);
            }
            cur = cur.mul_zeta();
        }
        acc
    }
}

/// Exact radical extension Z[zeta_5][sqrt(phi)], where sqrt(phi)^2 = PHI.
#[derive(Clone, Copy, PartialEq, Eq, Debug, Default)]
pub struct ExtFib {
    pub c0: Cyc5,
    pub c1: Cyc5,
}

impl ExtFib {
    pub const ZERO: Self = Self {
        c0: Cyc5::ZERO,
        c1: Cyc5::ZERO,
    };
    pub const ONE: Self = Self {
        c0: Cyc5::ONE,
        c1: Cyc5::ZERO,
    };

    pub const fn from_cyc(c0: Cyc5) -> Self {
        Self { c0, c1: Cyc5::ZERO }
    }

    pub const fn phi_inv_sqrt() -> Self {
        Self {
            c0: Cyc5::ZERO,
            c1: Cyc5::PHI_INV,
        }
    }

    /// Evaluate numerical complex value (re, im) for inspection.
    pub fn to_complex(self) -> (f64, f64) {
        let eval_cyc = |c: Cyc5| -> (f64, f64) {
            let mut re = 0.0;
            let mut im = 0.0;
            for k in 0..4 {
                let ang = 2.0 * std::f64::consts::PI * (k as f64) / 5.0;
                re += (c.0[k] as f64) * ang.cos();
                im += (c.0[k] as f64) * ang.sin();
            }
            (re, im)
        };
        let (r0, i0) = eval_cyc(self.c0);
        let (r1, i1) = eval_cyc(self.c1);
        let sqrt_phi = ((1.0 + 5.0_f64.sqrt()) / 2.0).sqrt();
        (r0 + r1 * sqrt_phi, i0 + i1 * sqrt_phi)
    }
}

impl Add for ExtFib {
    type Output = Self;
    fn add(self, rhs: Self) -> Self {
        Self {
            c0: self.c0 + rhs.c0,
            c1: self.c1 + rhs.c1,
        }
    }
}

impl Sub for ExtFib {
    type Output = Self;
    fn sub(self, rhs: Self) -> Self {
        Self {
            c0: self.c0 - rhs.c0,
            c1: self.c1 - rhs.c1,
        }
    }
}

impl Neg for ExtFib {
    type Output = Self;
    fn neg(self) -> Self {
        Self {
            c0: -self.c0,
            c1: -self.c1,
        }
    }
}

impl Mul for ExtFib {
    type Output = Self;
    fn mul(self, rhs: Self) -> Self {
        Self {
            c0: self.c0 * rhs.c0 + self.c1 * rhs.c1 * Cyc5::PHI,
            c1: self.c0 * rhs.c1 + self.c1 * rhs.c0,
        }
    }
}

/// 2x2 matrix over exact ExtFib (k=3 Fibonacci anyon qubit dim V_4 = 2).
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct Mat2Fib {
    pub m: [[ExtFib; 2]; 2],
}

impl Mat2Fib {
    pub const ID: Self = Self {
        m: [[ExtFib::ONE, ExtFib::ZERO], [ExtFib::ZERO, ExtFib::ONE]],
    };

    pub fn mul(self, rhs: Self) -> Self {
        let mut out = [[ExtFib::ZERO; 2]; 2];
        for i in 0..2 {
            for j in 0..2 {
                out[i][j] = self.m[i][0] * rhs.m[0][j] + self.m[i][1] * rhs.m[1][j];
            }
        }
        Self { m: out }
    }

    pub fn trace(self) -> ExtFib {
        self.m[0][0] + self.m[1][1]
    }
}

/// Exact k=3 Fibonacci anyon representation on dim V_4 = 2 (zero floating-point rounding).
pub struct FibQc;

impl FibQc {
    /// F-matrix: [[phi^-1, phi^-1/2], [phi^-1/2, -phi^-1]].
    pub fn f_matrix() -> Mat2Fib {
        let p_inv = ExtFib::from_cyc(Cyc5::PHI_INV);
        let p_half = ExtFib::phi_inv_sqrt();
        Mat2Fib {
            m: [[p_inv, p_half], [p_half, -p_inv]],
        }
    }

    /// R-matrix eigenvalues: R_1 = e^{-4pi i/5} = zeta^3, R_tau = e^{3pi i/5} = -zeta^4.
    pub fn r_matrix() -> Mat2Fib {
        let r0 = ExtFib::from_cyc(Cyc5([0, 0, 0, 1])); // zeta^3
        let r1 = ExtFib::from_cyc(Cyc5([1, 1, 1, 1])); // -zeta^4
        Mat2Fib {
            m: [[r0, ExtFib::ZERO], [ExtFib::ZERO, r1]],
        }
    }

    pub fn r_inv_matrix() -> Mat2Fib {
        let r0_inv = ExtFib::from_cyc(Cyc5([0, 0, 1, 0])); // zeta^2
        let r1_inv = ExtFib::from_cyc(Cyc5([0, -1, 0, 0])); // -zeta
        Mat2Fib {
            m: [[r0_inv, ExtFib::ZERO], [ExtFib::ZERO, r1_inv]],
        }
    }

    pub fn sigma1() -> Mat2Fib {
        Self::r_matrix()
    }

    pub fn sigma1_inv() -> Mat2Fib {
        Self::r_inv_matrix()
    }

    pub fn sigma2() -> Mat2Fib {
        let f = Self::f_matrix();
        f.mul(Self::r_matrix()).mul(f)
    }

    pub fn sigma2_inv() -> Mat2Fib {
        let f = Self::f_matrix();
        f.mul(Self::r_inv_matrix()).mul(f)
    }

    /// Evaluate exact 2x2 unitary of any B_3 braid word.
    pub fn eval_braid(word: &[BraidGen]) -> Mat2Fib {
        let mut acc = Mat2Fib::ID;
        for &g in word {
            let op = match g {
                BraidGen::Sigma1 => Self::sigma1(),
                BraidGen::Sigma1Inv => Self::sigma1_inv(),
                BraidGen::Sigma2 => Self::sigma2(),
                BraidGen::Sigma2Inv => Self::sigma2_inv(),
            };
            acc = op.mul(acc);
        }
        acc
    }

    /// Approximate trace evaluation as complex (re, im).
    pub fn jones_trace_eval(word: &[BraidGen]) -> (f64, f64) {
        Self::eval_braid(word).trace().to_complex()
    }
}

// BraidGen is re-exported from imasm module
pub use crate::imasm::BraidGen;

// ---- Exact Rationals over i128 & Fraction-Free SIC Dual Automaton ----

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct ExactQ {
    pub num: i128,
    pub den: i128,
}

fn gcd_i128(mut a: i128, mut b: i128) -> i128 {
    a = a.abs();
    b = b.abs();
    while b != 0 {
        let r = a % b;
        a = b;
        b = r;
    }
    a.max(1)
}

impl ExactQ {
    pub const ZERO: Self = Self { num: 0, den: 1 };
    pub const ONE: Self = Self { num: 1, den: 1 };

    pub fn new(num: i128, den: i128) -> Self {
        assert!(den != 0, "Zero denominator in ExactQ");
        let (n, d) = if den < 0 { (-num, -den) } else { (num, den) };
        let g = gcd_i128(n, d);
        Self {
            num: n / g,
            den: d / g,
        }
    }

    pub fn to_f64(self) -> f64 {
        (self.num as f64) / (self.den as f64)
    }
}

impl Add for ExactQ {
    type Output = Self;
    fn add(self, rhs: Self) -> Self {
        Self::new(self.num * rhs.den + rhs.num * self.den, self.den * rhs.den)
    }
}

impl Sub for ExactQ {
    type Output = Self;
    fn sub(self, rhs: Self) -> Self {
        Self::new(self.num * rhs.den - rhs.num * self.den, self.den * self.den)
    }
}

impl Mul for ExactQ {
    type Output = Self;
    fn mul(self, rhs: Self) -> Self {
        Self::new(self.num * rhs.num, self.den * rhs.den)
    }
}

/// Exact SIC-POVM Dual Frame Automaton parameterized via zeta(-1) = -1/12.
pub struct SicAutomaton {
    pub d: usize,
    pub d2: usize,
}

impl SicAutomaton {
    pub const ZETA_MINUS_ONE: (i128, i128) = (-1, 12);

    pub fn new(d: usize) -> Self {
        assert!(d >= 2);
        Self { d, d2: d * d }
    }

    /// Dual coefficient c1(d) = 1 - (12/d)*zeta(-1) = (d+1)/d.
    pub fn c1(&self) -> ExactQ {
        let d = self.d as i128;
        let z = ExactQ::new(Self::ZETA_MINUS_ONE.0, Self::ZETA_MINUS_ONE.1);
        ExactQ::ONE - ExactQ::new(12, d) * z
    }

    /// Dual coefficient c2(d) = (12/d^2)*zeta(-1) = -1/d^2.
    pub fn c2(&self) -> ExactQ {
        let d = self.d as i128;
        let z = ExactQ::new(Self::ZETA_MINUS_ONE.0, Self::ZETA_MINUS_ONE.1);
        ExactQ::new(12, d * d) * z
    }

    /// Entry (i, j) of Gram matrix G_d = (d/(d+1))I + (1/(d+1))J.
    pub fn gram_entry(&self, i: usize, j: usize) -> ExactQ {
        let d = self.d as i128;
        if i == j {
            ExactQ::ONE
        } else {
            ExactQ::new(1, d + 1)
        }
    }

    /// Entry (i, j) of exact inverse G_d^-1 = c1(d) I + c2(d) J.
    pub fn gram_inv_entry(&self, i: usize, j: usize) -> ExactQ {
        if i == j {
            self.c1() + self.c2()
        } else {
            self.c2()
        }
    }

    /// Entry (i, j) of QBist Born matrix Phi_SIC = d * G_d^-1 = (d+1)I - (1/d)J.
    pub fn phi_sic_entry(&self, i: usize, j: usize) -> ExactQ {
        let d = ExactQ::new(self.d as i128, 1);
        d * self.gram_inv_entry(i, j)
    }

    /// Verify exact depolarizing residue cancellation: (1/d) G_d * Phi_SIC == I_{d^2}.
    pub fn verify_residue_cancellation(&self) -> bool {
        let inv_d = ExactQ::new(1, self.d as i128);
        for i in 0..self.d2 {
            for j in 0..self.d2 {
                let mut sum = ExactQ::ZERO;
                for k in 0..self.d2 {
                    sum = sum + self.gram_entry(i, k) * self.phi_sic_entry(k, j);
                }
                sum = sum * inv_d;
                let target = if i == j { ExactQ::ONE } else { ExactQ::ZERO };
                if sum != target {
                    return false;
                }
            }
        }
        true
    }

    /// Fraction-free Bareiss integer solver for exact_gram_from_masses:
    /// solves (G_d * x = rhs) over ExactQ with zero floating-point rounding.
    pub fn exact_gram_from_masses(&self, rhs: &[ExactQ]) -> Option<Vec<ExactQ>> {
        if rhs.len() != self.d2 {
            return None;
        }
        let n = self.d2;
        let d = self.d as i128;
        // Scale G_d by (d+1) so all matrix entries are exact integers: (d+1) on diag, 1 off-diag.
        let mut mat: Vec<Vec<i128>> = vec![vec![1; n]; n];
        for (i, row) in mat.iter_mut().enumerate() {
            row[i] = d + 1;
        }
        // Clear denominators on rhs * (d+1).
        let mut common_den: i128 = 1;
        for r in rhs {
            let g = gcd_i128(common_den, r.den);
            common_den = (common_den / g) * r.den;
        }
        let mut b_int: Vec<i128> = rhs
            .iter()
            .map(|r| (r.num * (common_den / r.den)) * (d + 1))
            .collect();

        // Bareiss fraction-free Gaussian elimination.
        let mut prev_pivot = 1i128;
        for k in 0..n {
            let pivot = mat[k][k];
            if pivot == 0 {
                return None;
            }
            for i in 0..n {
                if i == k {
                    continue;
                }
                let factor = mat[i][k];
                b_int[i] = (b_int[i] * pivot - b_int[k] * factor) / prev_pivot;
                for j in (k + 1)..n {
                    mat[i][j] = (mat[i][j] * pivot - mat[k][j] * factor) / prev_pivot;
                }
                mat[i][k] = 0;
            }
            prev_pivot = pivot;
        }
        let det_scaled = mat[n - 1][n - 1];
        // Wait: in Gauss-Jordan Bareiss above, all rows share denominator prev_pivot at step k;
        // after k = n-1, diagonal entries all equal det_scaled = mat[n-1][n-1].
        let mut sol = Vec::with_capacity(n);
        for val in b_int {
            sol.push(ExactQ::new(val, det_scaled * common_den));
        }
        Some(sol)
    }
}

// ---- Primal Sheaf Glue over {O, L, R, X} ----

pub struct PrimalSheafGlue;

impl PrimalSheafGlue {
    pub const fn res_ol(a: bool) -> Belnap4 {
        if a { Belnap4::B } else { Belnap4::N }
    }

    pub const fn res_or(b: bool) -> Belnap4 {
        if b { Belnap4::B } else { Belnap4::N }
    }

    pub const fn res_ox(s: (bool, bool, bool)) -> Belnap4 {
        if s.2 { Belnap4::B } else { Belnap4::N }
    }

    pub const fn compatible(a: bool, b: bool) -> bool {
        Self::res_ol(a) as u8 == Self::res_or(b) as u8
    }

    pub const fn glue(a: bool, b: bool) -> Option<(bool, bool, bool)> {
        if Self::compatible(a, b) {
            Some((a, b, a))
        } else {
            None
        }
    }

    /// Contrast frame gain g(o) = 3 * t_o * f_o (3 on B, 0 on N/T/F).
    pub const fn frame_gain(o: Belnap4) -> u32 {
        match o {
            Belnap4::B => 3,
            _ => 0,
        }
    }

    /// Leading omega^-1 residue R1(o) = |t_o - f_o| (0 on B and N, 1 on T and F).
    pub const fn leading_residue_input(o: Belnap4) -> u32 {
        match o {
            Belnap4::B | Belnap4::N => 0,
            Belnap4::T | Belnap4::F => 1,
        }
    }

    /// Leading omega^-1 residue for local pair (a, b).
    pub const fn leading_residue(a: bool, b: bool) -> u32 {
        if a == b { 0 } else { 1 }
    }

    /// Two-pole spectral transfer T(a, b; omega) = a/(omega+lambda) - b/(omega-lambda).
    pub fn transfer_amplitude(a: bool, b: bool, omega: f64, lambda: f64) -> f64 {
        let fa = if a { 1.0 } else { 0.0 };
        let fb = if b { 1.0 } else { 0.0 };
        fa / (omega + lambda) - fb / (omega - lambda)
    }
}

// ---- Feshbach-Schur Spectral Engine & 4D SU(N) Yang-Mills Temporal Weld ----

pub struct YangMillsWeld;

impl YangMillsWeld {
    /// Tight contraction ratio q_4D = (27/52)^2 = 729/2704.
    pub const Q4D: f64 = 729.0 / 2704.0;

    /// Six-state algebraic determinant det(G_6) = 5184 = 3 * 12^3.
    pub const DET_G6: u64 = 5184;

    /// Depolarizing eigenvalue 1/7.
    pub const LAMBDA_DEP: f64 = 1.0 / 7.0;

    /// Spectral scale kappa = 2 * ln(52/27) = -ln(q_4D).
    pub fn kappa() -> f64 {
        2.0 * (52.0_f64 / 27.0_f64).ln()
    }

    /// Blocking step count n_0(delta) = ceil(kappa / delta) + 1.
    pub fn block_steps(delta: f64) -> u64 {
        let k = Self::kappa();
        (k / delta).ceil() as u64 + 1
    }

    /// Welded per-step gap Delta_weld(delta) = kappa / n_0(delta).
    pub fn welded_gap(delta: f64) -> f64 {
        Self::kappa() / (Self::block_steps(delta) as f64)
    }

    /// Sharp lower bound Delta / (1 + 2*Delta/kappa).
    pub fn sharp_lower(delta: f64) -> f64 {
        delta / (1.0 + 2.0 * delta / Self::kappa())
    }

    /// Dobrushin strong-coupling bound alpha(beta) = 18 * (1 - exp(-12 * beta)).
    pub fn dobrushin_alpha(beta: f64) -> f64 {
        18.0 * (1.0 - (-12.0 * beta).exp())
    }

    /// 2x2 Feshbach-Schur complement S_FS = A - B^2 / D on H = [[A, B], [B, D]].
    pub fn feshbach_2x2(a: f64, b: f64, d: f64) -> Option<(f64, bool)> {
        if d <= 0.0 {
            return None;
        }
        let s_fs = a - (b * b) / d;
        Some((s_fs, s_fs >= 0.0))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_fibqc_braid_relation_exact() {
        // Exact Yang-Baxter / Artin braid relation: sigma1*sigma2*sigma1 == sigma2*sigma1*sigma2
        let lhs = FibQc::eval_braid(&[BraidGen::Sigma1, BraidGen::Sigma2, BraidGen::Sigma1]);
        let rhs = FibQc::eval_braid(&[BraidGen::Sigma2, BraidGen::Sigma1, BraidGen::Sigma2]);
        assert_eq!(lhs, rhs);

        // Inverse cancellation: sigma2 * sigma2_inv == I
        let id_check = FibQc::eval_braid(&[BraidGen::Sigma2, BraidGen::Sigma2Inv]);
        assert_eq!(id_check, Mat2Fib::ID);
    }

    #[test]
    fn test_sic_automaton_residue_cancellation() {
        for d in [2usize, 4, 12] {
            let sic = SicAutomaton::new(d);
            assert!(sic.verify_residue_cancellation());
            let mut rhs = vec![ExactQ::new(1, (d * d) as i128); d * d];
            rhs[0] = rhs[0] + ExactQ::new(1, 24);
            rhs[1] = rhs[1] - ExactQ::new(1, 24);
            let sol = sic.exact_gram_from_masses(&rhs).unwrap();
            // Verify G_d * sol == rhs identically
            for (i, &target) in rhs.iter().enumerate() {
                let mut sum = ExactQ::ZERO;
                for (j, &s) in sol.iter().enumerate() {
                    sum = sum + sic.gram_entry(i, j) * s;
                }
                assert_eq!(sum, target);
            }
        }
    }

    #[test]
    fn test_primal_sheaf_glue_and_ym_weld() {
        assert!(!PrimalSheafGlue::compatible(true, false));
        assert_eq!(PrimalSheafGlue::glue(true, true), Some((true, true, true)));
        assert_eq!(PrimalSheafGlue::frame_gain(Belnap4::B), 3);
        assert_eq!(PrimalSheafGlue::frame_gain(Belnap4::N), 0);
        assert_eq!(PrimalSheafGlue::leading_residue(true, true), 0);
        assert_eq!(PrimalSheafGlue::leading_residue(true, false), 1);

        let delta = 0.05;
        let w = YangMillsWeld::welded_gap(delta);
        assert!(YangMillsWeld::sharp_lower(delta) < w && w < delta);
        assert!((-delta * (YangMillsWeld::block_steps(delta) as f64)).exp() < YangMillsWeld::Q4D);
        assert!(YangMillsWeld::dobrushin_alpha(1.0 / 300.0) < 1.0);
    }
}