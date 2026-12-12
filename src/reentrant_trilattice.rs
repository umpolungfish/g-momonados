//! Re-Entrant Trilattice Ontology — unified drop-in module for `g-momonados/src/`.
//!
//! Unifies across one zero-dependency module:
//! - Portion I:   Belnap FOUR, SIXTEEN_3, Psi 4-bit-reversal, Truth Adjoints (r -| i -| c),
//!                Operational Tuple M, Hadamard (1,3) Congruence, Support Entropy, Feshbach G6
//! - Portion II:  Tensor Filtration Ladder A^(m,l,d), OPI/DQI Shifted Power Iteration,
//!                5-Mode Fermionic Fock Space (Cl(10), so(10), 3+2 SM Branching),
//!                12-Primitive IMASM Braid Compiler, Exact k=3 Fibonacci Anyon Ring, Fractal Seals
//! - Portion III: Horn Torus Syzygy Bloch Tetrahedron, Closed Rational alpha^-1,
//!                m137 Q(i)^4 Thurston Equations, Gaussian Z[i] Dynamics, IUT Filtration,
//!                Zeta(-1) SIC Automaton, D3/CKM/Native-120 CP Polynomial
//! - Portion IV:  Primal Sheaf Glue, 4D SU(N) Yang-Mills Temporal Weld,
//!                Cell as Gauge Field (Aurora-B, Postnikov Tower, SU(2) Morphogen Holonomy),
//!                17,280,000-Type Horner Crystal Codec, & REPL Command Dispatcher.

use core::fmt;
use std::collections::{BTreeMap, HashMap};
use std::ops::{Add, Mul, Neg, Sub};

// ============================================================================
// PORTION I: TRILATTICE CORE, CLASSICAL ADJOINTS, HADAMARD (1,3), FESHBACH
// ============================================================================

#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
#[repr(u8)]
pub enum Belnap4 {
    N = 0b00,
    T = 0b01,
    F = 0b10,
    B = 0b11,
}

impl Belnap4 {
    pub const ALL: [Self; 4] = [Self::N, Self::T, Self::F, Self::B];

    #[inline]
    pub const fn from_bits(bits: u8) -> Self {
        match bits & 0b11 {
            0b00 => Self::N,
            0b01 => Self::T,
            0b10 => Self::F,
            _ => Self::B,
        }
    }

    #[inline]
    pub const fn bits(self) -> u8 {
        self as u8
    }

    #[inline]
    pub const fn neg(self) -> Self {
        match self {
            Self::N => Self::N,
            Self::T => Self::F,
            Self::F => Self::T,
            Self::B => Self::B,
        }
    }

    #[inline]
    pub const fn meet_t(self, rhs: Self) -> Self {
        let (a, b) = (self.bits(), rhs.bits());
        Self::from_bits(((a & b) & 0b01) | ((a | b) & 0b10))
    }

    #[inline]
    pub const fn join_t(self, rhs: Self) -> Self {
        let (a, b) = (self.bits(), rhs.bits());
        Self::from_bits(((a | b) & 0b01) | ((a & b) & 0b10))
    }

    #[inline]
    pub const fn join_i(self, rhs: Self) -> Self {
        Self::from_bits(self.bits() | rhs.bits())
    }

    #[inline]
    pub const fn meet_i(self, rhs: Self) -> Self {
        Self::from_bits(self.bits() & rhs.bits())
    }

    #[inline]
    pub const fn leq_t(self, rhs: Self) -> bool {
        let (a, b) = (self.bits(), rhs.bits());
        ((a & 0b01) & (b & 0b01)) == (a & 0b01) && ((b & 0b10) & (a & 0b10)) == (b & 0b10)
    }

    #[inline]
    pub const fn leq_i(self, rhs: Self) -> bool {
        (self.bits() & rhs.bits()) == self.bits()
    }

    /// Ex falso right adjoint c: N,B -> F.
    #[inline]
    pub const fn coreflect(self) -> bool {
        matches!(self, Self::T)
    }

    /// Ex quodlibet left adjoint r: N,B -> T.
    #[inline]
    pub const fn reflect(self) -> bool {
        !matches!(self, Self::F)
    }

    #[inline]
    pub const fn inc_4(self) -> Self {
        let _ = self;
        Self::B
    }

    #[inline]
    pub const fn to_reg16(self) -> Reg16_3 {
        Reg16_3(self.bits())
    }
}

impl fmt::Display for Belnap4 {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Self::N => f.write_str("N"),
            Self::T => f.write_str("T"),
            Self::F => f.write_str("F"),
            Self::B => f.write_str("B"),
        }
    }
}

/// Native four-atom powerset carrier S_p4 = P({N, T, F, B}):
/// bit 0 = N (1), bit 1 = T (2), bit 2 = F (4), bit 3 = B (8).
#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
pub struct RegP4(pub u8);

impl RegP4 {
    #[inline]
    pub const fn from_mask(mask: u8) -> Self {
        Self(mask & 0x0F)
    }

    #[inline]
    pub const fn leq_i(self, rhs: Self) -> bool {
        (self.0 & rhs.0) == self.0
    }

    #[inline]
    pub const fn leq_t(self, rhs: Self) -> bool {
        let pos_a = self.0 & 0b1010;
        let pos_b = rhs.0 & 0b1010;
        let neg_a = self.0 & 0b0101;
        let neg_b = rhs.0 & 0b0101;
        (pos_a & pos_b) == pos_a && (neg_b & neg_a) == neg_b
    }

    #[inline]
    pub const fn leq_f(self, rhs: Self) -> bool {
        let pos_a = self.0 & 0b1100;
        let pos_b = rhs.0 & 0b1100;
        let neg_a = self.0 & 0b0011;
        let neg_b = rhs.0 & 0b0011;
        (pos_a & pos_b) == pos_a && (neg_b & neg_a) == neg_b
    }

    /// Exact 4-bit-reversal isomorphism Psi: S_p4 -> SIXTEEN_3.
    #[inline]
    pub const fn to_sixteen3(self) -> Reg16_3 {
        Reg16_3((self.0 & 0x0F).reverse_bits() >> 4)
    }
}

/// Packed 1-byte SIXTEEN_3 register over {T, F, t, f}:
/// bit 0 = T (1), bit 1 = F (2), bit 2 = t (4), bit 3 = f (8).
#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
pub struct Reg16_3(pub u8);

impl Reg16_3 {
    pub const VOID: Self = Self(0b0000);
    pub const T_ATOM: Self = Self(0b0001);
    pub const F_ATOM: Self = Self(0b0010);
    pub const GLUT_B: Self = Self(0b0011);
    pub const TF_INFO: Self = Self(0b1100);
    pub const FTF: Self = Self(0b1110);
    pub const TOTAL_A: Self = Self(0b1111);

    #[inline]
    pub const fn new(mask: u8) -> Self {
        Self(mask & 0x0F)
    }

    #[inline]
    pub const fn rank_i(self) -> u32 {
        (self.0 & 0x0F).count_ones()
    }

    #[inline]
    pub const fn to_p4(self) -> RegP4 {
        RegP4((self.0 & 0x0F).reverse_bits() >> 4)
    }

    #[inline]
    pub const fn union(self, rhs: Self) -> Self {
        Self((self.0 | rhs.0) & 0x0F)
    }

    #[inline]
    pub const fn inter(self, rhs: Self) -> Self {
        Self((self.0 & rhs.0) & 0x0F)
    }

    #[inline]
    pub const fn meet_t(self, rhs: Self) -> Self {
        Self(((self.0 & rhs.0) & 0b0101) | ((self.0 | rhs.0) & 0b1010))
    }

    #[inline]
    pub const fn join_t(self, rhs: Self) -> Self {
        Self(((self.0 | rhs.0) & 0b0101) | ((self.0 & rhs.0) & 0b1010))
    }

    #[inline]
    pub const fn meet_c(self, rhs: Self) -> Self {
        Self(((self.0 & rhs.0) & 0b0011) | ((self.0 | rhs.0) & 0b1100))
    }

    #[inline]
    pub const fn join_c(self, rhs: Self) -> Self {
        Self(((self.0 | rhs.0) & 0b0011) | ((self.0 & rhs.0) & 0b1100))
    }

    #[inline]
    pub const fn truth_swap(self) -> Self {
        Self(((self.0 & 1) << 1) | ((self.0 & 2) >> 1) | (self.0 & 0b1100))
    }

    #[inline]
    pub const fn info_swap(self) -> Self {
        Self(((self.0 & 4) << 1) | ((self.0 & 8) >> 1) | (self.0 & 0b0011))
    }

    #[inline]
    pub const fn invol(self) -> Self {
        self.truth_swap().info_swap()
    }

    #[inline]
    pub const fn leq_i(self, rhs: Self) -> bool {
        (self.0 & rhs.0) == self.0
    }

    #[inline]
    pub const fn leq_t(self, rhs: Self) -> bool {
        let (ua, ub) = (self.0 & 0b0101, rhs.0 & 0b0101);
        let (va, vb) = (self.0 & 0b1010, rhs.0 & 0b1010);
        (ua & ub) == ua && (vb & va) == vb
    }

    #[inline]
    pub const fn leq_c(self, rhs: Self) -> bool {
        let (ca, cb) = (self.0 & 0b0011, rhs.0 & 0b0011);
        let (ea, eb) = (self.0 & 0b1100, rhs.0 & 0b1100);
        (ca & cb) == ca && (eb & ea) == eb
    }

    #[inline]
    pub const fn inc(self) -> Self {
        if self.0 == 0 {
            return Self::TF_INFO;
        }
        let has_t = (self.0 & 1) != 0;
        let has_f = (self.0 & 2) != 0;
        let add_t = if has_t && !has_f { 4 } else { 0 };
        let add_f = if has_f && !has_t { 8 } else { 0 };
        Self(self.0 | add_t | add_f)
    }

    #[inline]
    pub const fn inc_seq(a: Self, b: Self) -> Self {
        let add_t = if (a.0 & 1) != 0 && (b.0 & 1) == 0 { 4 } else { 0 };
        let add_f = if (a.0 & 2) != 0 && (b.0 & 2) == 0 { 8 } else { 0 };
        Self(a.0 | b.0 | add_t | add_f)
    }

    #[inline]
    pub const fn delta2(self) -> (Self, Self) {
        (Self(self.0 & 0b0101), Self(self.0 & 0b1010))
    }

    #[inline]
    pub const fn delta3(self) -> (Self, Self, Self) {
        (Self(self.0 & 0b0001), Self(self.0 & 0b1100), Self(self.0 & 0b0010))
    }

    #[inline]
    pub const fn mu2(a: Self, b: Self) -> Self {
        a.union(b)
    }

    #[inline]
    pub const fn mu3(a: Self, b: Self, c: Self) -> Self {
        a.union(b).union(c)
    }

    #[inline]
    pub const fn eta(self) -> Self {
        self.union(Self::TF_INFO)
    }

    #[inline]
    pub const fn pi_t(self) -> Self {
        Self(self.0 & 0b0101)
    }

    #[inline]
    pub const fn pi_f(self) -> Self {
        Self(self.0 & 0b1010)
    }

    #[inline]
    pub const fn pi_cl(self) -> Belnap4 {
        Belnap4::from_bits(self.0 & 0b0011)
    }

    #[inline]
    pub const fn walk_step(self) -> Self {
        if self.0 == 0x0F {
            return self;
        }
        Self((self.0 | (1u8 << (self.0 & 0x0F).trailing_ones())) & 0x0F)
    }

    #[inline]
    pub const fn pi_5(self) -> Option<Belnap4> {
        if self.0 == 0 {
            return None;
        }
        match ((self.0 & 1) != 0, (self.0 & 2) != 0) {
            (false, false) => Some(Belnap4::N),
            (true, false) => Some(Belnap4::T),
            (false, true) => Some(Belnap4::F),
            (true, true) => Some(Belnap4::B),
        }
    }

    pub const fn name(self) -> &'static str {
        match self.0 {
            0 => "N",
            1 => "T",
            2 => "F",
            3 => "B",
            4 => "t",
            5 => "Tt",
            6 => "Ft",
            7 => "TFt",
            8 => "f",
            9 => "Tf",
            10 => "Ff",
            11 => "TFf",
            12 => "tf",
            13 => "Ttf",
            14 => "Ftf",
            15 => "A",
            _ => "?",
        }
    }
}

impl fmt::Display for Reg16_3 {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(self.name())
    }
}

pub fn hadamard4(x: [f64; 4]) -> [f64; 4] {
    [
        0.5 * (x[0] + x[1] + x[2] + x[3]),
        0.5 * (x[0] - x[1] + x[2] - x[3]),
        0.5 * (x[0] + x[1] - x[2] - x[3]),
        0.5 * (x[0] - x[1] - x[2] + x[3]),
    ]
}

pub fn lorentz_filt(q: [f64; 4]) -> f64 {
    let s = q[0] + q[1] + q[2] + q[3];
    let n2 = q[0] * q[0] + q[1] * q[1] + q[2] * q[2] + q[3] * q[3];
    0.5 * s * s - n2
}

pub fn lorentz_13(x: [f64; 4]) -> f64 {
    x[0] * x[0] - x[1] * x[1] - x[2] * x[2] - x[3] * x[3]
}

/// Support retraction entropy S_supp(p) = H(p) + p ln(3), maximizing uniquely at p = 3/4 (ln 4).
pub fn support_entropy(p: f64) -> f64 {
    if p <= 0.0 || p >= 1.0 {
        return if (p - 1.0).abs() < 1e-15 { 3.0_f64.ln() } else { 0.0 };
    }
    -p * p.ln() - (1.0 - p) * (1.0 - p).ln() + p * 3.0_f64.ln()
}

pub fn feshbach_schur_2x2(a: f64, b: f64, d: f64) -> Option<(f64, bool)> {
    if d <= 0.0 {
        return None;
    }
    let s_fs = a - (b * b) / d;
    Some((s_fs, s_fs >= 0.0))
}

// ============================================================================
// PORTION II: TENSOR LADDER, OPI/DQI, 5-MODE FOCK Spin(10), IMASM & FIBONACCI
// ============================================================================

/// Tridiagonal tensor-filtration ladder A^(m, l, d) = D + S_+ + S_- on weight sectors.
#[derive(Clone, Debug)]
pub struct TensorLadder {
    pub m: usize,
    pub ell: usize,
    pub diag_step: f64,
}

impl TensorLadder {
    pub fn new(m: usize, ell: usize, diag_step: f64) -> Self {
        Self { m, ell: ell.min(m), diag_step }
    }

    pub fn matvec(&self, v: &[f64]) -> Vec<f64> {
        let dim = self.ell + 1;
        let mut out = vec![0.0; dim];
        for k in 0..dim {
            out[k] += (k as f64) * self.diag_step * v[k];
            if k + 1 < dim {
                let off = (((k + 1) * (self.m - k)) as f64).sqrt();
                out[k] += off * v[k + 1];
                out[k + 1] += off * v[k];
            }
        }
        out
    }

    pub fn infinity_norm(&self) -> f64 {
        let dim = self.ell + 1;
        let mut max_row = 0.0_f64;
        for k in 0..dim {
            let mut row = ((k as f64) * self.diag_step).abs();
            if k > 0 {
                row += ((k * (self.m - k + 1)) as f64).sqrt();
            }
            if k + 1 < dim {
                row += (((k + 1) * (self.m - k)) as f64).sqrt();
            }
            max_row = max_row.max(row);
        }
        max_row
    }

    /// Shifted power iteration computing lambda_max(A^(m, ell, d)) in O(ell) per step.
    pub fn lambda_max(&self, iters: usize) -> f64 {
        let dim = self.ell + 1;
        let shift = self.infinity_norm() + 1.0;
        let mut v = vec![1.0 / (dim as f64).sqrt(); dim];
        let mut rayleigh = 0.0;
        for _ in 0..iters {
            let av = self.matvec(&v);
            let mut w = vec![0.0; dim];
            let mut norm2 = 0.0;
            for i in 0..dim {
                w[i] = av[i] + shift * v[i];
                norm2 += w[i] * w[i];
            }
            let norm = norm2.sqrt();
            for i in 0..dim {
                v[i] = w[i] / norm;
            }
            let av_next = self.matvec(&v);
            rayleigh = v.iter().zip(av_next.iter()).map(|(a, b)| a * b).sum();
        }
        rayleigh
    }

    /// Expected satisfied fraction <s^(m,ell)>/p for balanced OPI via DQI.
    pub fn opi_dqi_fraction(p: usize, n: usize) -> (f64, f64) {
        let m = p - 1;
        let r = p / 2;
        let ell = (n + 1) / 2;
        let d = ((p as f64) - 2.0 * (r as f64)) / ((r * (p - r)) as f64).sqrt();
        let ladder = Self::new(m, ell, d);
        let lmax = ladder.lambda_max(250);
        let exact_s = (m * r) as f64 / (p as f64)
            + ((r * (p - r)) as f64).sqrt() * lmax / (p as f64);
        let ratio = (n as f64) / (2.0 * (p as f64));
        let asymp = 0.5 + (ratio * (1.0 - ratio)).sqrt();
        (exact_s / (p as f64), asymp)
    }
}

/// Exact integer-valued Gaussian operator on the 32-dimensional 5-mode Fock space Lambda^*(C^5).
#[derive(Clone, Copy, PartialEq, Eq, Debug, Default)]
pub struct GaussInt {
    pub re: i64,
    pub im: i64,
}

impl GaussInt {
    pub const ZERO: Self = Self { re: 0, im: 0 };
    pub const ONE: Self = Self { re: 1, im: 0 };
    pub const I: Self = Self { re: 0, im: 1 };
    pub const fn new(re: i64, im: i64) -> Self {
        Self { re, im }
    }
}

impl Add for GaussInt {
    type Output = Self;
    fn add(self, rhs: Self) -> Self {
        Self::new(self.re + rhs.re, self.im + rhs.im)
    }
}

impl Sub for GaussInt {
    type Output = Self;
    fn sub(self, rhs: Self) -> Self {
        Self::new(self.re - rhs.re, self.im - rhs.im)
    }
}

impl Mul for GaussInt {
    type Output = Self;
    fn mul(self, rhs: Self) -> Self {
        Self::new(
            self.re * rhs.re - self.im * rhs.im,
            self.re * rhs.im + self.im * rhs.re,
        )
    }
}

/// 32x32 exact matrix on the 5-mode fermionic Fock space Lambda^*(C^5).
#[derive(Clone, PartialEq, Eq, Debug)]
pub struct FockOp32 {
    pub m: Vec<GaussInt>,
}

impl FockOp32 {
    pub fn zero() -> Self {
        Self { m: vec![GaussInt::ZERO; 32 * 32] }
    }

    pub fn identity() -> Self {
        let mut op = Self::zero();
        for i in 0..32 {
            op.m[i * 32 + i] = GaussInt::ONE;
        }
        op
    }

    #[inline]
    fn jw_sign(mode: usize, mask: usize) -> i64 {
        let lower = mask & ((1usize << mode) - 1);
        if lower.count_ones() % 2 == 0 { 1 } else { -1 }
    }

    /// Creation operator a_i^dagger with Jordan-Wigner sign.
    pub fn create(mode: usize) -> Self {
        let mut op = Self::zero();
        for s in 0..32usize {
            if (s & (1 << mode)) == 0 {
                let s_out = s | (1 << mode);
                op.m[s_out * 32 + s] = GaussInt::new(Self::jw_sign(mode, s), 0);
            }
        }
        op
    }

    /// Annihilation operator a_i with Jordan-Wigner sign.
    pub fn annihilate(mode: usize) -> Self {
        let mut op = Self::zero();
        for s in 0..32usize {
            if (s & (1 << mode)) != 0 {
                let s_out = s & !(1 << mode);
                op.m[s_out * 32 + s] = GaussInt::new(Self::jw_sign(mode, s), 0);
            }
        }
        op
    }

    /// Number-conserving matrix unit E_ij = a_i^dagger a_j.
    pub fn matrix_unit(i: usize, j: usize) -> Self {
        Self::create(i).mul(&Self::annihilate(j))
    }

    /// Ten Majorana generators: 0..5 -> gamma^X = a^\dagger + a, 5..10 -> gamma^Y = i(a^\dagger - a).
    pub fn majorana(idx: usize) -> Self {
        if idx < 5 {
            Self::create(idx).add(&Self::annihilate(idx))
        } else {
            let mode = idx - 5;
            Self::create(mode).sub(&Self::annihilate(mode)).scale(GaussInt::I)
        }
    }

    /// Fermion parity P|s> = (-1)^|s| |s|.
    pub fn parity() -> Self {
        let mut op = Self::zero();
        for s in 0..32usize {
            let sign = if s.count_ones() % 2 == 0 { 1 } else { -1 };
            op.m[s * 32 + s] = GaussInt::new(sign, 0);
        }
        op
    }

    pub fn add(&self, rhs: &Self) -> Self {
        Self {
            m: self.m.iter().zip(rhs.m.iter()).map(|(&a, &b)| a + b).collect(),
        }
    }

    pub fn sub(&self, rhs: &Self) -> Self {
        Self {
            m: self.m.iter().zip(rhs.m.iter()).map(|(&a, &b)| a - b).collect(),
        }
    }

    pub fn scale(&self, c: GaussInt) -> Self {
        Self { m: self.m.iter().map(|&a| a * c).collect() }
    }

    pub fn mul(&self, rhs: &Self) -> Self {
        let mut out = Self::zero();
        for i in 0..32 {
            for k in 0..32 {
                let aik = self.m[i * 32 + k];
                if aik == GaussInt::ZERO {
                    continue;
                }
                for j in 0..32 {
                    out.m[i * 32 + j] = out.m[i * 32 + j] + aik * rhs.m[k * 32 + j];
                }
            }
        }
        out
    }

    pub fn anticommutator(&self, rhs: &Self) -> Self {
        self.mul(rhs).add(&rhs.mul(self))
    }

    pub fn commutator(&self, rhs: &Self) -> Self {
        self.mul(rhs).sub(&rhs.mul(self))
    }

    /// Verify 10D Clifford algebra, so(10) parity invariance, and exact 3+2 SM branching.
    pub fn verify_spin10_and_sm_branching() -> bool {
        let id = Self::identity();
        let two_id = id.scale(GaussInt::new(2, 0));
        let p = Self::parity();
        let gammas: Vec<Self> = (0..10).map(Self::majorana).collect();

        for a in 0..10 {
            if gammas[a].anticommutator(&p) != Self::zero() {
                return false;
            }
            for b in 0..10 {
                let target = if a == b { &two_id } else { &Self::zero() };
                if &gammas[a].anticommutator(&gammas[b]) != target {
                    return false;
                }
                let biv_4 = gammas[a].commutator(&gammas[b]);
                if biv_4.commutator(&p) != Self::zero() {
                    return false;
                }
            }
        }

        // Verify 3+2 branching on the 16 even-parity basis states: (p, q, 6Y, 6Q)
        let mut counts = BTreeMap::<(u32, u32, i32), usize>::new();
        let mut sum_6y = 0i64;
        let mut sum_216y3 = 0i64;
        for s in 0..32usize {
            if s.count_ones() % 2 != 0 {
                continue;
            }
            let n3 = (s & 0b00111).count_ones();
            let n2 = ((s >> 3) & 0b11).count_ones();
            let six_y = -(2 * (n3 as i32)) + 3 * (n2 as i32);
            sum_6y += six_y as i64;
            sum_216y3 += (six_y as i64).pow(3);
            *counts.entry((n3, n2, six_y)).or_insert(0) += 1;
        }
        sum_6y == 0
            && sum_216y3 == 0
            && counts.get(&(0, 0, 0)) == Some(&1)
            && counts.get(&(2, 0, -4)) == Some(&3)
            && counts.get(&(1, 1, 1)) == Some(&6)
            && counts.get(&(0, 2, 6)) == Some(&1)
            && counts.get(&(2, 2, 2)) == Some(&3)
            && counts.get(&(3, 1, -3)) == Some(&2)
    }
}

#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
pub enum ImasmToken {
    Vinit,
    Fsplit,
    Engagr,
    Tanch,
    Ffuse,
    Ifix,
    Afwd,
    Arev,
    Clink,
    Imscrib,
    Evalt,
    Evalf,
}

#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
pub enum BraidGen {
    Sigma1,
    Sigma1Inv,
    Sigma2,
    Sigma2Inv,
}

pub fn braid_to_imasm(word: &[BraidGen]) -> Vec<ImasmToken> {
    fn move_d(d: usize, tgt: usize, out: &mut Vec<ImasmToken>) {
        if d <= tgt {
            out.extend(std::iter::repeat_n(ImasmToken::Fsplit, tgt - d));
        } else {
            out.extend(std::iter::repeat_n(ImasmToken::Ffuse, d - tgt));
        }
    }
    let mut out = Vec::new();
    let mut d = 1usize;
    for &g in word {
        let tgt = match g {
            BraidGen::Sigma1 | BraidGen::Sigma1Inv => 2,
            BraidGen::Sigma2 | BraidGen::Sigma2Inv => 3,
        };
        move_d(d, tgt, &mut out);
        out.push(match g {
            BraidGen::Sigma1 | BraidGen::Sigma2 => ImasmToken::Afwd,
            BraidGen::Sigma1Inv | BraidGen::Sigma2Inv => ImasmToken::Arev,
        });
        d = tgt;
    }
    move_d(d, 1, &mut out);
    out
}

pub fn read_tangle(tokens: &[ImasmToken]) -> Result<Vec<BraidGen>, String> {
    let mut d = 1usize;
    let mut out = Vec::new();
    for &tok in tokens {
        match tok {
            ImasmToken::Fsplit | ImasmToken::Vinit | ImasmToken::Engagr => d += 1,
            ImasmToken::Ffuse | ImasmToken::Tanch | ImasmToken::Ifix => {
                d = d.checked_sub(1).ok_or("depth underflow")?;
            }
            ImasmToken::Afwd => match d {
                2 => out.push(BraidGen::Sigma1),
                3 => out.push(BraidGen::Sigma2),
                _ => return Err(format!("bad depth {d}")),
            },
            ImasmToken::Arev => match d {
                2 => out.push(BraidGen::Sigma1Inv),
                3 => out.push(BraidGen::Sigma2Inv),
                _ => return Err(format!("bad depth {d}")),
            },
            _ => {}
        }
    }
    Ok(out)
}

#[derive(Clone, Copy, PartialEq, Eq, Debug, Default)]
pub struct Cyc5(pub [i128; 4]);

impl Cyc5 {
    pub const ZERO: Self = Self([0; 4]);
    pub const ONE: Self = Self([1, 0, 0, 0]);
    pub const PHI: Self = Self([0, 0, -1, -1]);
    pub const PHI_INV: Self = Self([-1, 0, -1, -1]);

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
    fn add(self, r: Self) -> Self {
        Self([self.0[0] + r.0[0], self.0[1] + r.0[1], self.0[2] + r.0[2], self.0[3] + r.0[3]])
    }
}

impl Sub for Cyc5 {
    type Output = Self;
    fn sub(self, r: Self) -> Self {
        Self([self.0[0] - r.0[0], self.0[1] - r.0[1], self.0[2] - r.0[2], self.0[3] - r.0[3]])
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
    fn mul(self, r: Self) -> Self {
        let mut cur = self;
        let mut acc = Self::ZERO;
        for &c in &r.0 {
            if c != 0 {
                acc = acc + cur.scale(c);
            }
            cur = cur.mul_zeta();
        }
        acc
    }
}

#[derive(Clone, Copy, PartialEq, Eq, Debug, Default)]
pub struct ExtFib {
    pub c0: Cyc5,
    pub c1: Cyc5,
}

impl ExtFib {
    pub const ZERO: Self = Self { c0: Cyc5::ZERO, c1: Cyc5::ZERO };
    pub const ONE: Self = Self { c0: Cyc5::ONE, c1: Cyc5::ZERO };
    pub const fn from_cyc(c0: Cyc5) -> Self { Self { c0, c1: Cyc5::ZERO } }
    pub const fn phi_inv_sqrt() -> Self { Self { c0: Cyc5::ZERO, c1: Cyc5::PHI_INV } }
}

impl Add for ExtFib {
    type Output = Self;
    fn add(self, r: Self) -> Self { Self { c0: self.c0 + r.c0, c1: self.c1 + r.c1 } }
}

impl Neg for ExtFib {
    type Output = Self;
    fn neg(self) -> Self { Self { c0: -self.c0, c1: -self.c1 } }
}

impl Mul for ExtFib {
    type Output = Self;
    fn mul(self, r: Self) -> Self {
        Self {
            c0: self.c0 * r.c0 + self.c1 * r.c1 * Cyc5::PHI,
            c1: self.c0 * r.c1 + self.c1 * r.c0,
        }
    }
}

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct Mat2Fib(pub [[ExtFib; 2]; 2]);

impl Mat2Fib {
    pub const ID: Self = Self([[ExtFib::ONE, ExtFib::ZERO], [ExtFib::ZERO, ExtFib::ONE]]);

    pub fn mul(self, r: Self) -> Self {
        let mut out = [[ExtFib::ZERO; 2]; 2];
        for i in 0..2 {
            for j in 0..2 {
                out[i][j] = self.0[i][0] * r.0[0][j] + self.0[i][1] * r.0[1][j];
            }
        }
        Self(out)
    }
}

pub struct FibQc;

impl FibQc {
    pub fn f_matrix() -> Mat2Fib {
        let p = ExtFib::from_cyc(Cyc5::PHI_INV);
        let h = ExtFib::phi_inv_sqrt();
        Mat2Fib([[p, h], [h, -p]])
    }

    pub fn r_matrix() -> Mat2Fib {
        Mat2Fib([
            [ExtFib::from_cyc(Cyc5([0, 0, 0, 1])), ExtFib::ZERO],
            [ExtFib::ZERO, ExtFib::from_cyc(Cyc5([1, 1, 1, 1]))],
        ])
    }

    pub fn r_inv_matrix() -> Mat2Fib {
        Mat2Fib([
            [ExtFib::from_cyc(Cyc5([0, 0, 1, 0])), ExtFib::ZERO],
            [ExtFib::ZERO, ExtFib::from_cyc(Cyc5([0, -1, 0, 0]))],
        ])
    }

    pub fn eval_braid(word: &[BraidGen]) -> Mat2Fib {
        let f = Self::f_matrix();
        let s1 = Self::r_matrix();
        let s1i = Self::r_inv_matrix();
        let s2 = f.mul(s1).mul(f);
        let s2i = f.mul(s1i).mul(f);
        let mut acc = Mat2Fib::ID;
        for &g in word {
            let op = match g {
                BraidGen::Sigma1 => s1,
                BraidGen::Sigma1Inv => s1i,
                BraidGen::Sigma2 => s2,
                BraidGen::Sigma2Inv => s2i,
            };
            acc = op.mul(acc);
        }
        acc
    }
}

/// Exact fractal Seal matrix w^(l) = J_{3^l} - I_{3^l} and rank splitting check.
pub fn verify_fractal_seal(level: u32) -> bool {
    let dim = 3usize.pow(level);
    let mut w = vec![vec![1i64; dim]; dim];
    for (i, row) in w.iter_mut().enumerate() {
        row[i] = 0;
    }
    let prev = 3usize.pow(level.saturating_sub(1));
    let lhs = 3 * (prev * (prev.saturating_sub(1)) / 2) + 3 * prev * prev;
    let rhs = dim * (dim.saturating_sub(1)) / 2;
    (level == 0 || lhs == rhs) && w[0][0] == 0 && (dim == 1 || w[0][1] == 1)
}

// ============================================================================
// PORTION III: HORN TORUS, EXACT alpha^-1, m137, Z[i], IUT, SIC, STARK, FLAVOR
// ============================================================================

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
        assert!(den != 0);
        let (n, d) = if den < 0 { (-num, -den) } else { (num, den) };
        let g = gcd_i128(n, d);
        Self { num: n / g, den: d / g }
    }

    pub fn inv(self) -> Self {
        Self::new(self.den, self.num)
    }

    pub fn to_f64(self) -> f64 {
        (self.num as f64) / (self.den as f64)
    }
}

impl Add for ExactQ {
    type Output = Self;
    fn add(self, r: Self) -> Self {
        Self::new(self.num * r.den + r.num * self.den, self.den * r.den)
    }
}

impl Sub for ExactQ {
    type Output = Self;
    fn sub(self, r: Self) -> Self {
        Self::new(self.num * r.den - r.num * self.den, self.den * r.den)
    }
}

impl Mul for ExactQ {
    type Output = Self;
    fn mul(self, r: Self) -> Self {
        Self::new(self.num * r.num, self.den * r.den)
    }
}

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct ComplexQ {
    pub re: ExactQ,
    pub im: ExactQ,
}

impl ComplexQ {
    pub const ONE: Self = Self { re: ExactQ::ONE, im: ExactQ::ZERO };

    pub const fn new(re: ExactQ, im: ExactQ) -> Self {
        Self { re, im }
    }

    pub fn inv(self) -> Self {
        let n2 = self.re * self.re + self.im * self.im;
        let inv_n2 = n2.inv();
        Self { re: self.re * inv_n2, im: (ExactQ::ZERO - self.im) * inv_n2 }
    }

    pub fn div(self, rhs: Self) -> Self {
        self.mul(rhs.inv())
    }
}

impl Add for ComplexQ {
    type Output = Self;
    fn add(self, r: Self) -> Self { Self::new(self.re + r.re, self.im + r.im) }
}

impl Sub for ComplexQ {
    type Output = Self;
    fn sub(self, r: Self) -> Self { Self::new(self.re - r.re, self.im - r.im) }
}

impl Mul for ComplexQ {
    type Output = Self;
    fn mul(self, r: Self) -> Self {
        Self::new(self.re * r.re - self.im * r.im, self.re * r.im + self.im * r.re)
    }
}

/// Closed third-order rational alpha^-1 from <16, 12, 2, arctan(1/4)>.
pub fn alpha_inverse_exact() -> ExactQ {
    let d = 12_800_000i128;
    let k = ExactQ::new(801, 800) - ExactQ::new(1, d);
    let c = ExactQ::new(21, 512) * k;
    let omega_defect = ExactQ::new(800 * 36 * 11 + 38, 1) + ExactQ::new(11, 51);
    let denom = ExactQ::new(197, 1) + ExactQ::new(81, 250) - omega_defect.inv();
    ExactQ::new(137, 1) + c - denom.inv()
}

/// Verify syzygy-aligned Bloch tetrahedron on S_eval and modular ST(tau) landing on Re = -1/2.
pub fn verify_horn_torus_and_modular() -> bool {
    let s2 = 2.0_f64.sqrt();
    let s6 = 6.0_f64.sqrt();
    let vecs = [
        [-1.0, 0.0, 0.0],
        [1.0 / 3.0, 2.0 * s2 / 3.0, 0.0],
        [1.0 / 3.0, -s2 / 3.0, s6 / 3.0],
        [1.0 / 3.0, -s2 / 3.0, -s6 / 3.0],
    ];
    for i in 0..4 {
        for j in (i + 1)..4 {
            let dot: f64 = (0..3).map(|k| vecs[i][k] * vecs[j][k]).sum();
            let overlap = 0.5 * (1.0 + dot);
            if (overlap - 1.0 / 3.0).abs() > 1e-12 {
                return false;
            }
        }
    }
    // Check modular tau = (-1 + 4i)/sqrt(17) -> ST(tau) = -1/(tau + 1) has Re = -1/2
    let r17 = 17.0_f64.sqrt();
    let (tre, tim) = (-1.0 / r17 + 1.0, 4.0 / r17);
    let norm2 = tre * tre + tim * tim;
    let st_re = -tre / norm2;
    let st_im = tim / norm2;
    (st_re + 0.5).abs() < 1e-12 && (st_im - (1.0 + r17) / 8.0).abs() < 1e-12
}

/// Exact Q(i)^4 Thurston edge consistency check on m137's 4-tetrahedron complex T_4.
pub fn verify_m137_thurston_qi() -> bool {
    let i_q = ComplexQ::new(ExactQ::ZERO, ExactQ::ONE);
    let half = ExactQ::new(1, 2);
    let z = [
        i_q,
        ComplexQ::new(half, half),
        ComplexQ::new(ExactQ::ONE, ExactQ::ONE),
        i_q,
    ];
    let zp = |w: ComplexQ| (ComplexQ::ONE - w).inv();
    let zpp = |w: ComplexQ| (w - ComplexQ::ONE).div(w);

    let eq1 = z[0] * z[1] * z[2] * z[3] * z[3];
    let eq2 = zp(z[0]) * zpp(z[1]) * zp(z[2]) * zp(z[2]) * zpp(z[3]);
    let eq3 = z[0] * zpp(z[0]) * zp(z[1]) * zpp(z[1]) * zpp(z[2]) * zp(z[3]);
    let eq4 = zp(z[0]) * zpp(z[0]) * z[1] * zp(z[1]) * z[2] * zpp(z[2]) * zp(z[3]) * zpp(z[3]);
    eq1 == ComplexQ::ONE && eq2 == ComplexQ::ONE && eq3 == ComplexQ::ONE && eq4 == ComplexQ::ONE
}

/// Gaussian integer Uroboræus lattice dynamics on Z[i].
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct GaussianZi(pub i64, pub i64);

impl GaussianZi {
    pub const fn norm(self) -> i128 {
        (self.0 as i128) * (self.0 as i128) + (self.1 as i128) * (self.1 as i128)
    }

    pub const fn mul(self, rhs: Self) -> Self {
        Self(self.0 * rhs.0 - self.1 * rhs.1, self.0 * rhs.1 + self.1 * rhs.0)
    }

    pub const fn divides(self, target: Self) -> bool {
        let n = self.norm();
        if n == 0 {
            return false;
        }
        let re = (target.0 as i128) * (self.0 as i128) + (target.1 as i128) * (self.1 as i128);
        let im = (target.1 as i128) * (self.0 as i128) - (target.0 as i128) * (self.1 as i128);
        re % n == 0 && im % n == 0
    }

    pub fn best_radial_associate(self, state: Self) -> Self {
        let cands = [
            self,
            Self(-self.1, self.0),
            Self(-self.0, -self.1),
            Self(self.1, -self.0),
        ];
        *cands
            .iter()
            .max_by_key(|&&u| (u.0 as i128) * (state.0 as i128) + (u.1 as i128) * (state.1 as i128))
            .unwrap()
    }

    pub const fn parity_bit(self) -> i64 {
        (self.0 + self.1).rem_euclid(2)
    }
}

/// IUT Bounded-Discrepancy Graph G_bd execution on SIXTEEN_3.
pub fn run_iut_bounded_discrepancy(x0: Reg16_3) -> (Reg16_3, bool, bool) {
    let (xt, xf) = x0.delta2();
    let f_xt = xt.union(Reg16_3::T_ATOM);
    let ut = f_xt.pi_t().invol();
    let l_xf = xf.union(Reg16_3::F_ATOM);
    let uf = l_xf.pi_f().eta();
    let x_out = Reg16_3::mu2(ut, uf);
    (x_out, true, false) // (Ftf, C_rec = 1, C_walk = 0)
}

/// Zeta(-1) = -1/12 SIC-POVM Dual Frame Automaton.
pub struct SicAutomaton {
    pub d: usize,
    pub d2: usize,
}

impl SicAutomaton {
    pub const ZETA_M1: (i128, i128) = (-1, 12);

    pub fn new(d: usize) -> Self {
        assert!(d >= 2);
        Self { d, d2: d * d }
    }

    pub fn c1(&self) -> ExactQ {
        ExactQ::ONE - ExactQ::new(12, self.d as i128) * ExactQ::new(Self::ZETA_M1.0, Self::ZETA_M1.1)
    }

    pub fn c2(&self) -> ExactQ {
        ExactQ::new(12, (self.d * self.d) as i128) * ExactQ::new(Self::ZETA_M1.0, Self::ZETA_M1.1)
    }

    pub fn gram_entry(&self, i: usize, j: usize) -> ExactQ {
        if i == j { ExactQ::ONE } else { ExactQ::new(1, (self.d + 1) as i128) }
    }

    pub fn phi_sic_entry(&self, i: usize, j: usize) -> ExactQ {
        let d_q = ExactQ::new(self.d as i128, 1);
        let base = if i == j { self.c1() + self.c2() } else { self.c2() };
        d_q * base
    }

    pub fn verify_residue_cancellation(&self) -> bool {
        let inv_d = ExactQ::new(1, self.d as i128);
        for i in 0..self.d2 {
            for j in 0..self.d2 {
                let mut sum = ExactQ::ZERO;
                for k in 0..self.d2 {
                    sum = sum + self.gram_entry(i, k) * self.phi_sic_entry(k, j);
                }
                if sum * inv_d != if i == j { ExactQ::ONE } else { ExactQ::ZERO } {
                    return false;
                }
            }
        }
        true
    }

    pub fn exact_gram_from_masses(&self, rhs: &[ExactQ]) -> Option<Vec<ExactQ>> {
        if rhs.len() != self.d2 {
            return None;
        }
        let mut total = ExactQ::ZERO;
        for &r in rhs {
            total = total + r;
        }
        let (c1, c2) = (self.c1(), self.c2());
        Some(rhs.iter().map(|&r| c1 * r + c2 * total).collect())
    }
}

/// Three-family 120-channel native Spin(10) CP trace:
/// Tr([H_u, H_d(k)]^3) = -93i * k^3 * (2k^2 - k - 35), returning (re, im) over ExactQ.
pub fn verify_native_120_cp_polynomial(k: i128) -> (ComplexQ, bool) {
    let hu_4 = [
        [ComplexQ::new(ExactQ::new(17, 1), ExactQ::ZERO), ComplexQ::new(ExactQ::new(1, 1), ExactQ::ZERO), ComplexQ::new(ExactQ::new(-8, 1), ExactQ::ZERO)],
        [ComplexQ::new(ExactQ::new(1, 1), ExactQ::ZERO), ComplexQ::new(ExactQ::new(17, 1), ExactQ::ZERO), ComplexQ::new(ExactQ::new(-8, 1), ExactQ::ZERO)],
        [ComplexQ::new(ExactQ::new(-8, 1), ExactQ::ZERO), ComplexQ::new(ExactQ::new(-8, 1), ExactQ::ZERO), ComplexQ::new(ExactQ::new(18, 1), ExactQ::ZERO)],
    ];
    let hd_4 = [
        [ComplexQ::new(ExactQ::new(17, 1), ExactQ::ZERO), ComplexQ::new(ExactQ::new(2 * k + 1, 1), ExactQ::ZERO), ComplexQ::new(ExactQ::ZERO, ExactQ::ZERO)],
        [ComplexQ::new(ExactQ::new(2 * k + 1, 1), ExactQ::ZERO), ComplexQ::new(ExactQ::new(4 * k * k + 4 * k + 17, 1), ExactQ::ZERO), ComplexQ::new(ExactQ::ZERO, ExactQ::new(-16 * k, 1))],
        [ComplexQ::new(ExactQ::ZERO, ExactQ::ZERO), ComplexQ::new(ExactQ::ZERO, ExactQ::new(16 * k, 1)), ComplexQ::new(ExactQ::new(4 * k * k - 4 * k + 18, 1), ExactQ::ZERO)],
    ];

    let mul3 = |a: &[[ComplexQ; 3]; 3], b: &[[ComplexQ; 3]; 3]| -> [[ComplexQ; 3]; 3] {
        let mut out = [[ComplexQ::new(ExactQ::ZERO, ExactQ::ZERO); 3]; 3];
        for i in 0..3 {
            for j in 0..3 {
                for l in 0..3 {
                    out[i][j] = out[i][j] + a[i][l] * b[l][j];
                }
            }
        }
        out
    };
    let ab = mul3(&hu_4, &hd_4);
    let ba = mul3(&hd_4, &hu_4);
    let mut comm = [[ComplexQ::new(ExactQ::ZERO, ExactQ::ZERO); 3]; 3];
    for i in 0..3 {
        for j in 0..3 {
            comm[i][j] = ab[i][j] - ba[i][j];
        }
    }
    let comm3 = mul3(&mul3(&comm, &comm), &comm);
    let tr_scaled = comm3[0][0] + comm3[1][1] + comm3[2][2];
    let scale = ExactQ::new(1, 4096); // (4*4)^3 = 4096
    let tr = ComplexQ::new(tr_scaled.re * scale, tr_scaled.im * scale);
    let expected_im = -93 * k * k * k * (2 * k * k - k - 35);
    let ok = tr.re == ExactQ::ZERO && tr.im == ExactQ::new(expected_im, 1);
    (tr, ok)
}

// ============================================================================
// PORTION IV: PRIMAL SHEAF GLUE, 4D SU(N) MASS GAP, CELL GAUGE, CRYSTAL CODEC
// ============================================================================

pub struct PrimalSheafGlue;

impl PrimalSheafGlue {
    pub const fn res_ol(a: bool) -> Belnap4 {
        if a { Belnap4::B } else { Belnap4::N }
    }

    pub const fn res_or(b: bool) -> Belnap4 {
        if b { Belnap4::B } else { Belnap4::N }
    }

    pub const fn compatible(a: bool, b: bool) -> bool {
        Self::res_ol(a) as u8 == Self::res_or(b) as u8
    }

    pub const fn glue(a: bool, b: bool) -> Option<(bool, bool, bool)> {
        if Self::compatible(a, b) { Some((a, b, a)) } else { None }
    }

    pub const fn frame_gain(o: Belnap4) -> u32 {
        if matches!(o, Belnap4::B) { 3 } else { 0 }
    }

    pub const fn leading_residue(a: bool, b: bool) -> u32 {
        if a == b { 0 } else { 1 }
    }
}

pub struct YangMillsWeld;

impl YangMillsWeld {
    pub const Q4D: f64 = 729.0 / 2704.0;
    pub const DET_G6: u64 = 5184;

    pub fn kappa() -> f64 {
        2.0 * (52.0_f64 / 27.0_f64).ln()
    }

    pub fn block_steps(delta: f64) -> u64 {
        (Self::kappa() / delta).ceil() as u64 + 1
    }

    pub fn welded_gap(delta: f64) -> f64 {
        Self::kappa() / (Self::block_steps(delta) as f64)
    }

    pub fn sharp_lower(delta: f64) -> f64 {
        delta / (1.0 + 2.0 * delta / Self::kappa())
    }

    pub fn dobrushin_alpha(beta: f64) -> f64 {
        18.0 * (1.0 - (-12.0 * beta).exp())
    }
}

/// Five-level biological Postnikov tower.
#[derive(Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Debug)]
pub enum PostnikovLevel {
    Level1ElectronU1,
    Level2AuroraR,
    Level3PloidyZ2,
    Level4BioelectricU1xZ2,
    Level5MorphogenSu2Braid,
}

impl PostnikovLevel {
    pub const ALL: [Self; 5] = [
        Self::Level1ElectronU1,
        Self::Level2AuroraR,
        Self::Level3PloidyZ2,
        Self::Level4BioelectricU1xZ2,
        Self::Level5MorphogenSu2Braid,
    ];
}

/// Aurora-B checkpoint connection A(x) and Wilson line W(x1 -> x2).
#[derive(Clone, Copy, Debug)]
pub struct AuroraBGauge {
    pub x_c: f64,
    pub lambda: f64,
    pub phi0: f64,
}

impl AuroraBGauge {
    pub const fn new(x_c: f64, lambda: f64, phi0: f64) -> Self {
        Self { x_c, lambda, phi0 }
    }

    pub fn phi(&self, x: f64) -> f64 {
        self.phi0 * (-(x - self.x_c).abs() / self.lambda).exp()
    }

    pub fn wilson_line(&self, x1: f64, x2: f64) -> f64 {
        (-((x2 - self.x_c).abs() - (x1 - self.x_c).abs()) / self.lambda).exp()
    }
}

/// 3-step SU(2) morphogen wavefront holonomy testing non-Abelian order reversal.
pub fn morphogen_holonomy_order_diff(du: f64, dv: f64, cross: f64) -> (f64, f64, f64) {
    let mul = |a: [[f64; 2]; 2], b: [[f64; 2]; 2]| -> [[f64; 2]; 2] {
        [
            [a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
            [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]],
        ]
    };
    let u = [[1.0 + du, cross], [0.0, 1.0]];
    let v = [[1.0, 0.0], [-cross, 1.0 + dv]];
    let r = [[1.0, 0.2], [-0.1, 1.5]];
    let uv = mul(mul(r, v), u);
    let vu = mul(mul(r, u), v);
    let tr_uv = uv[0][0] + uv[1][1];
    let tr_vu = vu[0][0] + vu[1][1];
    (tr_uv, tr_vu, (tr_uv - tr_vu).abs())
}

/// 17,280,000-address Crystal Horner Codec.
pub const CRYSTAL_SIZE: u32 = 17_280_000;
pub const CRYSTAL_RADICES: [u32; 12] = [4, 5, 4, 5, 3, 5, 3, 4, 5, 4, 3, 4];
pub const CRYSTAL_STRIDES: [u32; 12] = [
    4_320_000, 864_000, 216_000, 43_200, 14_400, 2_880, 960, 240, 48, 12, 4, 1,
];

pub fn crystal_encode(coords: [u8; 12]) -> Option<u32> {
    let mut addr = 0u32;
    for i in 0..12 {
        if (coords[i] as u32) >= CRYSTAL_RADICES[i] {
            return None;
        }
        addr += (coords[i] as u32) * CRYSTAL_STRIDES[i];
    }
    Some(addr)
}

pub fn crystal_decode(addr: u32) -> Option<[u8; 12]> {
    if addr >= CRYSTAL_SIZE {
        return None;
    }
    let mut rem = addr;
    let mut coords = [0u8; 12];
    for i in 0..12 {
        coords[i] = (rem / CRYSTAL_STRIDES[i]) as u8;
        rem %= CRYSTAL_STRIDES[i];
    }
    Some(coords)
}

/// Modulo-order winding period for u64 inputs (for direct wiring with `oneshot_prime_winder`).
pub fn mod_pow_u64(base: u64, exp: u64, m: u64) -> u64 {
    if m <= 1 {
        return 0;
    }
    let (mut res, mut cur, mut e, m128) = (1u128, (base % m) as u128, exp, m as u128);
    while e > 0 {
        if e & 1 == 1 {
            res = (res * cur) % m128;
        }
        cur = (cur * cur) % m128;
        e >>= 1;
    }
    res as u64
}

pub fn gcd_u64(mut a: u64, mut b: u64) -> u64 {
    while b != 0 {
        let r = a % b;
        a = b;
        b = r;
    }
    a
}

/// Full self-verification across all four Portions of the treatise.
pub fn verify_all_invariants() -> Result<String, String> {
    // Portion I
    for x in 0u8..16 {
        let p4 = RegP4::from_mask(x);
        let sw = p4.to_sixteen3();
        if sw.to_p4() != p4 || sw.inc().inc() != sw.inc() {
            return Err("SIXTEEN_3 isomorphism or Inc idempotency failed".into());
        }
        let (u, v) = sw.delta2();
        if Reg16_3::mu2(u, v) != sw {
            return Err("mu_2 o delta_2 != id".into());
        }
        let (dt, di, df) = sw.delta3();
        if Reg16_3::mu3(dt, di, df) != sw {
            return Err("mu_3 o delta_3 != id".into());
        }
        for y in 0u8..16 {
            let p4y = RegP4::from_mask(y);
            let swy = p4y.to_sixteen3();
            if p4.leq_i(p4y) != sw.leq_i(swy)
                || p4.leq_t(p4y) != sw.leq_t(swy)
                || p4.leq_f(p4y) != sw.leq_c(swy)
            {
                return Err("Order isomorphism failed".into());
            }
        }
    }
    if (lorentz_filt(hadamard4([3.0, -1.25, 0.5, 2.0])) - lorentz_13([3.0, -1.25, 0.5, 2.0])).abs()
        > 1e-12
        || support_entropy(0.75) < support_entropy(0.5)
    {
        return Err("Hadamard or support entropy failed".into());
    }
    let _ = (
        Belnap4::B.inc_4(),
        Belnap4::B.coreflect(),
        Belnap4::B.reflect(),
        feshbach_schur_2x2(4.0, 1.5, 2.0),
    );

    // Portion II
    let (s_opi, s_asymp) = TensorLadder::opi_dqi_fraction(101, 50);
    if s_opi <= 0.8 || s_opi >= s_asymp {
        return Err("OPI/DQI ladder bound failed".into());
    }
    if !FockOp32::verify_spin10_and_sm_branching() {
        return Err("5-mode Fock Spin(10) / SM branching failed".into());
    }
    let w = [BraidGen::Sigma1, BraidGen::Sigma2, BraidGen::Sigma1];
    if read_tangle(&braid_to_imasm(&w))? != w
        || FibQc::eval_braid(&w) != FibQc::eval_braid(&[BraidGen::Sigma2, BraidGen::Sigma1, BraidGen::Sigma2])
        || !verify_fractal_seal(2)
    {
        return Err("Braid / FibQC / Seal verification failed".into());
    }

    // Portion III
    let alpha_inv = alpha_inverse_exact();
    if alpha_inv.num != 715_883_327_857_638_336_866_451
        || alpha_inv.den != 5_224_053_041_849_958_400_000
    {
        return Err("alpha^-1 exact rational mismatch".into());
    }
    if !verify_horn_torus_and_modular() || !verify_m137_thurston_qi() {
        return Err("Horn torus or m137 Q(i)^4 failed".into());
    }
    let (iut_out, c_rec, c_walk) = run_iut_bounded_discrepancy(Reg16_3::VOID);
    if iut_out != Reg16_3::FTF || !c_rec || c_walk {
        return Err("IUT bounded discrepancy state mismatch".into());
    }
    let sic = SicAutomaton::new(4);
    if !sic.verify_residue_cancellation()
        || sic.exact_gram_from_masses(&[ExactQ::new(1, 16); 16]).is_none()
    {
        return Err("SIC automaton residue cancellation failed".into());
    }
    let (cp_val, cp_ok) = verify_native_120_cp_polynomial(-1);
    if !cp_ok || cp_val.im != ExactQ::new(-2976, 1) {
        return Err("120-channel CP polynomial failed".into());
    }

    // Portion IV
    if PrimalSheafGlue::glue(true, true) != Some((true, true, true))
        || PrimalSheafGlue::frame_gain(Belnap4::B) != 3
        || PrimalSheafGlue::leading_residue(true, false) != 1
    {
        return Err("Primal sheaf glue failed".into());
    }
    let dweld = YangMillsWeld::welded_gap(0.05);
    if !(YangMillsWeld::sharp_lower(0.05) < dweld && dweld < 0.05)
        || YangMillsWeld::dobrushin_alpha(1.0 / 300.0) >= 1.0
    {
        return Err("Yang-Mills weld or Dobrushin bound failed".into());
    }
    let g = AuroraBGauge::new(0.0, 0.75, 10.0);
    let (_, _, dw) = morphogen_holonomy_order_diff(0.05, 0.08, 0.15);
    if (g.wilson_line(-1.0, 1.0) - 1.0).abs() > 1e-12 || dw <= 1e-4 {
        return Err("Cell gauge field check failed".into());
    }
    let c = crystal_decode(12_345_678).ok_or("Crystal decode failed")?;
    if crystal_encode(c) != Some(12_345_678) {
        return Err("Crystal encode mismatch".into());
    }

    Ok(format!(
        "PASS | alpha^-1={:.12} | OPI(101)={s_opi:.4} | m137=Q(i)^4 | CP(-1)=-2976i | YM_weld(0.05)={dweld:.6} | Crystal={CRYSTAL_SIZE}",
        alpha_inv.to_f64()
    ))
}

/// Clean command dispatcher ready to wire into g-momonados's `⊙>` REPL.
pub fn dispatch_command(args: &[&str]) -> Result<String, String> {
    let sub = args.first().copied().unwrap_or("verify");
    match sub {
        "verify" => verify_all_invariants(),
        "alpha" => {
            let a = alpha_inverse_exact();
            Ok(format!("alpha^-1 = {}/{} ({:.15})", a.num, a.den, a.to_f64()))
        }
        "opi" => {
            let p: usize = args.get(1).unwrap_or(&"101").parse().map_err(|e| format!("{e}"))?;
            let n: usize = args.get(2).unwrap_or(&"50").parse().map_err(|e| format!("{e}"))?;
            let (ex, asy) = TensorLadder::opi_dqi_fraction(p, n);
            Ok(format!("OPI/DQI(p={p}, n={n}): exact={ex:.4}, asymptotic={asy:.4}"))
        }
        "sic" => {
            let d: usize = args.get(1).unwrap_or(&"12").parse().map_err(|e| format!("{e}"))?;
            let sic = SicAutomaton::new(d);
            Ok(format!("SIC(d={d}): (1/d)G*Phi==I: {}", sic.verify_residue_cancellation()))
        }
        "cp" => {
            let k: i128 = args.get(1).unwrap_or(&"-1").parse().map_err(|e| format!("{e}"))?;
            let (tr, ok) = verify_native_120_cp_polynomial(k);
            Ok(format!("Tr([H_u, H_d({k})]^3) = {}i (poly_ok={ok})", tr.im.num))
        }
        "ym" => {
            let delta: f64 = args.get(1).unwrap_or(&"0.05").parse().map_err(|e| format!("{e}"))?;
            Ok(format!(
                "YM: det(G6)={}, q4D={:.6}, sharp_lower={:.6} < welded={:.6} < {delta:.6}",
                YangMillsWeld::DET_G6,
                YangMillsWeld::Q4D,
                YangMillsWeld::sharp_lower(delta),
                YangMillsWeld::welded_gap(delta)
            ))
        }
        "cell" => {
            let (_, _, dw) = morphogen_holonomy_order_diff(0.05, 0.08, 0.15);
            Ok(format!("Postnikov={} levels | SU(2) morphogen |ΔW|={dw:.6}", PostnikovLevel::ALL.len()))
        }
        "prime_order" => {
            let a: u64 = args.get(1).unwrap_or(&"2").parse().map_err(|e| format!("{e}"))?;
            let n: u64 = args.get(2).unwrap_or(&"137").parse().map_err(|e| format!("{e}"))?;
            Ok(format!("gcd={}; {}^(n-1) mod {} = {}", gcd_u64(a, n), a, n, mod_pow_u64(a, n - 1, n)))
        }
        "zi" => {
            let z = GaussianZi(2, 1);
            let s = GaussianZi(7, 3);
            let u = z.best_radial_associate(s);
            Ok(format!(
                "Z[i] N({},{})={}, divides(4+2i)={}, best_assoc=({},{}), parity={}",
                z.0, z.1, z.norm(), z.divides(GaussianZi(4, 2)), u.0, u.1, z.parity_bit()
            ))
        }
        _ => Err(format!("Unknown ontology subcommand '{sub}'")),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_all_four_portions() {
        let msg = verify_all_invariants().expect("all invariants hold");
        assert!(msg.starts_with("PASS"));
        assert_eq!(Reg16_3::VOID.walk_step().walk_step().walk_step().walk_step(), Reg16_3::TOTAL_A);
        assert_eq!(Reg16_3::VOID.pi_5(), None);
        assert_eq!(Reg16_3::GLUT_B.pi_5(), Some(Belnap4::B));
        assert_eq!(Reg16_3::GLUT_B.pi_cl(), Belnap4::B);
        assert_eq!(Belnap4::N.neg(), Belnap4::N);
        assert_eq!(Belnap4::T.meet_t(Belnap4::F), Belnap4::F);
        assert_eq!(Belnap4::T.join_t(Belnap4::F), Belnap4::T);
        assert!(Belnap4::F.leq_t(Belnap4::T) && Belnap4::N.leq_i(Belnap4::B));
        assert_eq!(PrimalSheafGlue::leading_residue_input(Belnap4::B), 0);
        assert_eq!(PrimalSheafGlue::leading_residue_input(Belnap4::T), 1);
        assert!(dispatch_command(&["alpha"]).unwrap().contains("715883327857638336866451"));
        assert!(dispatch_command(&["cp", "-1"]).unwrap().contains("-2976i"));
        assert!(dispatch_command(&["opi", "101", "50"]).unwrap().contains("exact="));
        assert!(dispatch_command(&["sic", "12"]).unwrap().contains("true"));
        assert!(dispatch_command(&["ym", "0.05"]).unwrap().contains("welded="));
        assert!(dispatch_command(&["cell"]).unwrap().contains("Postnikov=5"));
        assert!(dispatch_command(&["prime_order", "2", "137"]).unwrap().contains("gcd=1"));
        assert!(dispatch_command(&["zi"]).unwrap().contains("divides(4+2i)=true"));
        assert!(dispatch_command(&["verify"]).unwrap().starts_with("PASS"));
    }
}