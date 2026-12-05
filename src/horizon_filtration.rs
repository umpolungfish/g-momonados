#![allow(dead_code)]

//! Native FOUR-ambient and SIXTEEN_3 horizon tensor-filtration kernel.
//!
//! Pure `core`/`no_std` module implementing:
//! - `Four` and `BelnapC4` (ambient four-valued logic with i^2 = B)
//! - `HorizonReg16_3` (1-byte register over lanes T, F, t, f and all 12 gates)
//! - `glue_horizon_slices`, `run_tensor_filtration_pass`, and `propagate_selective`
//! - `FixedPointBounds` (least/greatest fixed points via information duality)
//! - `HorizonOrbitClock` (certified transient tau, primitive period p, O(1) readout)
//! - `CrystalAddress` (12-primitive mixed-radix Horner bijection over 17,280,000 types)
//! - `d2_tetrahedral_recover` and `rationalized_m2048` (zeta(-1) = -1/12 dual frame)

/// Native 2-bit Belnap FOUR value: N=00, T=01, F=10, B=11.
#[derive(Copy, Clone, Eq, PartialEq, Debug)]
#[repr(transparent)]
pub struct Four(pub u8);

impl Four {
    pub const N: Self = Self(0b00);
    pub const T: Self = Self(0b01);
    pub const F: Self = Self(0b10);
    pub const B: Self = Self(0b11);

    #[inline]
    pub const fn neg(self) -> Self {
        Self(((self.0 & 0b01) << 1) | ((self.0 & 0b10) >> 1))
    }

    #[inline]
    pub const fn join_k(self, rhs: Self) -> Self {
        Self(self.0 | rhs.0)
    }

    #[inline]
    pub const fn meet_k(self, rhs: Self) -> Self {
        Self(self.0 & rhs.0)
    }

    #[inline]
    pub const fn join_t(self, rhs: Self) -> Self {
        Self(((self.0 | rhs.0) & 0b01) | ((self.0 & rhs.0) & 0b10))
    }

    #[inline]
    pub const fn meet_t(self, rhs: Self) -> Self {
        Self(((self.0 & rhs.0) & 0b01) | ((self.0 | rhs.0) & 0b10))
    }

    /// Setwise product over {+1, -1} subsets: T is unit, F negates, N absorbs, B absorbs nonzero.
    #[inline]
    pub const fn mul(self, rhs: Self) -> Self {
        if self.0 == 0 || rhs.0 == 0 {
            Self::N
        } else if self.0 == 0b11 || rhs.0 == 0b11 {
            Self::B
        } else if self.0 == rhs.0 {
            Self::T
        } else {
            Self::F
        }
    }
}

/// Belnap C4 complex pair over FOUR where i^2 = B.
#[derive(Copy, Clone, Eq, PartialEq, Debug)]
pub struct BelnapC4 {
    pub re: Four,
    pub im: Four,
}

impl BelnapC4 {
    pub const ZERO: Self = Self { re: Four::N, im: Four::N };
    pub const ONE: Self = Self { re: Four::T, im: Four::N };
    pub const IMAG: Self = Self { re: Four::N, im: Four::T };

    #[inline]
    pub const fn add(self, rhs: Self) -> Self {
        Self {
            re: self.re.join_k(rhs.re),
            im: self.im.join_k(rhs.im),
        }
    }

    #[inline]
    pub const fn conj(self) -> Self {
        Self {
            re: self.re,
            im: self.im.neg(),
        }
    }

    #[inline]
    pub const fn mul(self, rhs: Self) -> Self {
        let ac = self.re.mul(rhs.re);
        let bd = Four::B.mul(self.im.mul(rhs.im));
        let ad = self.re.mul(rhs.im);
        let bc = self.im.mul(rhs.re);
        Self {
            re: ac.join_k(bd),
            im: ad.join_k(bc),
        }
    }
}

/// 1-byte SIXTEEN_3 register over lanes (T=1, F=2, t=4, f=8).
#[derive(Copy, Clone, Eq, PartialEq, Debug)]
#[repr(transparent)]
pub struct HorizonReg16_3(pub u8);

impl HorizonReg16_3 {
    pub const EMPTY: Self = Self(0x0);
    pub const T: Self = Self(0x1);
    pub const F: Self = Self(0x2);
    pub const TF_GLUT: Self = Self(0x3);
    pub const L_T: Self = Self(0x4);
    pub const L_F: Self = Self(0x8);
    pub const ALL: Self = Self(0xF);

    const MASK_TT: u8 = 0x5;
    const MASK_FF: u8 = 0xA;
    const MASK_TF: u8 = 0x3;
    const MASK_TF_LOW: u8 = 0xC;

    #[inline]
    pub const fn union(self, rhs: Self) -> Self {
        Self((self.0 | rhs.0) & 0xF)
    }

    #[inline]
    pub const fn meet_i(self, rhs: Self) -> Self {
        Self((self.0 & rhs.0) & 0xF)
    }

    #[inline]
    pub const fn meet_t(self, rhs: Self) -> Self {
        Self(((self.0 & rhs.0) & Self::MASK_TT) | ((self.0 | rhs.0) & Self::MASK_FF))
    }

    #[inline]
    pub const fn join_t(self, rhs: Self) -> Self {
        Self(((self.0 | rhs.0) & Self::MASK_TT) | ((self.0 & rhs.0) & Self::MASK_FF))
    }

    #[inline]
    pub const fn meet_c(self, rhs: Self) -> Self {
        Self(((self.0 & rhs.0) & Self::MASK_TF) | ((self.0 | rhs.0) & Self::MASK_TF_LOW))
    }

    #[inline]
    pub const fn join_c(self, rhs: Self) -> Self {
        Self(((self.0 | rhs.0) & Self::MASK_TF) | ((self.0 & rhs.0) & Self::MASK_TF_LOW))
    }

    #[inline]
    pub const fn truth_swap(self) -> Self {
        Self(((self.0 & Self::MASK_TT) << 1) | ((self.0 & Self::MASK_FF) >> 1))
    }

    #[inline]
    pub const fn const_swap(self) -> Self {
        Self(((self.0 & Self::MASK_TF) << 2) | ((self.0 & Self::MASK_TF_LOW) >> 2))
    }

    #[inline]
    pub const fn info_swap(self) -> Self {
        Self((!self.truth_swap().const_swap().0) & 0xF)
    }

    #[inline]
    pub const fn invol(self) -> Self {
        Self((!self.0) & 0xF)
    }

    #[inline]
    pub const fn leq_i(self, rhs: Self) -> bool {
        (self.0 & rhs.0) == self.0
    }

    #[inline]
    pub const fn leq_t(self, rhs: Self) -> bool {
        ((self.0 & Self::MASK_TT) & !rhs.0) == 0 && ((rhs.0 & Self::MASK_FF) & !self.0) == 0
    }

    #[inline]
    pub const fn leq_c(self, rhs: Self) -> bool {
        ((self.0 & Self::MASK_TF) & !rhs.0) == 0 && ((rhs.0 & Self::MASK_TF_LOW) & !self.0) == 0
    }

    /// Engagement combinator combining truth join and information preservation.
    #[inline]
    pub const fn engage(self, rhs: Self) -> Self {
        self.join_t(rhs).union(self.meet_c(rhs))
    }

    /// Frobenius unfolding: delta(x) = (x, x).
    #[inline]
    pub const fn frob_delta(self) -> (Self, Self) {
        (self, self)
    }

    /// Frobenius folding: mu(a, b) = a & b (exact identity on delta(x)).
    #[inline]
    pub const fn frob_mu(pair: (Self, Self)) -> Self {
        Self(pair.0 .0 & pair.1 .0)
    }

    /// Chained horizon filtration step: union -> meet_t -> truth_swap -> Frobenius roundtrip.
    #[inline]
    pub const fn filtration_step(infalling: Self, exterior: Self) -> Self {
        let glued = infalling.union(exterior);
        let filtered = glued.meet_t(exterior);
        let swapped = filtered.truth_swap();
        Self::frob_mu(swapped.frob_delta())
    }
}

/// Glues infalling and exterior fiber slices in place.
/// Returns count of sites carrying simultaneous {T, F} horizon complementarity.
pub fn glue_horizon_slices(
    infalling: &[HorizonReg16_3],
    exterior: &[HorizonReg16_3],
    horizon_out: &mut [HorizonReg16_3],
) -> usize {
    let n = infalling.len();
    let mut i = 0;
    let mut both_count = 0;
    while i < n && i < exterior.len() && i < horizon_out.len() {
        let g = infalling[i].union(exterior[i]);
        horizon_out[i] = g;
        if (g.0 & HorizonReg16_3::TF_GLUT.0) == HorizonReg16_3::TF_GLUT.0 {
            both_count += 1;
        }
        i += 1;
    }
    both_count
}

/// Runs a batched tensor-filtration pass over a slice of HorizonReg16_3 sites.
pub fn run_tensor_filtration_pass(
    state: &mut [HorizonReg16_3],
    coupling: &[HorizonReg16_3],
) {
    let n = state.len();
    let mut i = 0;
    while i < n && i < coupling.len() {
        state[i] = HorizonReg16_3::filtration_step(state[i], coupling[i]);
        i += 1;
    }
}

/// Propagates updates along indices sharing variables with mask.
pub fn propagate_selective(
    state: &mut [HorizonReg16_3],
    source: HorizonReg16_3,
    coupled_mask: &[bool],
) {
    let n = state.len();
    let mut i = 0;
    while i < n && i < coupled_mask.len() {
        if coupled_mask[i] {
            state[i] = state[i].union(source);
        }
        i += 1;
    }
}

/// Least and greatest fixed-point bounds via information-order duality.
#[derive(Copy, Clone, Eq, PartialEq, Debug)]
pub struct FixedPointBounds {
    pub mu: HorizonReg16_3,
    pub nu: HorizonReg16_3,
}

impl FixedPointBounds {
    pub fn compute<F: Fn(HorizonReg16_3) -> HorizonReg16_3>(f: F) -> Self {
        let mut lo = HorizonReg16_3::EMPTY;
        let mut hi_dual = HorizonReg16_3::EMPTY;
        let mut step = 0;
        while step < 4 {
            lo = f(lo);
            hi_dual = f(hi_dual.info_swap()).info_swap();
            step += 1;
        }
        Self {
            mu: lo,
            nu: hi_dual.info_swap(),
        }
    }

    #[inline]
    pub const fn encloses(self, x: HorizonReg16_3) -> bool {
        self.mu.leq_i(x) && x.leq_i(self.nu)
    }

    #[inline]
    pub const fn is_unique(self) -> bool {
        self.mu.0 == self.nu.0
    }
}

/// Certified finite-orbit modular clock evaluating F^N(seed) in O(1).
pub struct HorizonOrbitClock {
    pub orbit: [HorizonReg16_3; 16],
    pub tau: usize,
    pub period: usize,
}

impl HorizonOrbitClock {
    pub fn certify<F: Fn(HorizonReg16_3) -> HorizonReg16_3>(seed: HorizonReg16_3, step: F) -> Self {
        let mut orbit = [HorizonReg16_3::EMPTY; 16];
        let mut seen = [usize::MAX; 16];
        let mut cur = seed;
        let mut len = 0usize;
        while seen[(cur.0 & 0xF) as usize] == usize::MAX {
            seen[(cur.0 & 0xF) as usize] = len;
            orbit[len] = cur;
            cur = step(cur);
            len += 1;
        }
        let tau = seen[(cur.0 & 0xF) as usize];
        let period = len - tau;
        Self { orbit, tau, period }
    }

    #[inline]
    pub const fn read(&self, tick: u64) -> HorizonReg16_3 {
        let t = tick as usize;
        if t < self.tau {
            self.orbit[t]
        } else {
            self.orbit[self.tau + ((t - self.tau) % self.period)]
        }
    }
}

/// 12-primitive mixed-radix Crystal of 17,280,000 types.
pub struct CrystalAddress;

impl CrystalAddress {
    pub const TOTAL_TYPES: u32 = 17_280_000;
    pub const RADICES: [u32; 12] = [4, 5, 4, 5, 3, 5, 3, 4, 5, 4, 3, 4];
    pub const STRIDES: [u32; 12] = [
        4_320_000, 864_000, 216_000, 43_200, 14_400, 2_880, 960, 240, 48, 12, 4, 1,
    ];

    pub const fn encode(digits: [u32; 12]) -> Option<u32> {
        let mut acc = 0u32;
        let mut i = 0usize;
        while i < 12 {
            if digits[i] >= Self::RADICES[i] {
                return None;
            }
            acc += digits[i] * Self::STRIDES[i];
            i += 1;
        }
        Some(acc)
    }

    pub const fn decode(addr: u32) -> Option<[u32; 12]> {
        if addr >= Self::TOTAL_TYPES {
            return None;
        }
        let mut rem = addr;
        let mut out = [0u32; 12];
        let mut i = 0usize;
        while i < 12 {
            out[i] = rem / Self::STRIDES[i];
            rem %= Self::STRIDES[i];
            i += 1;
        }
        Some(out)
    }
}

/// Pure core/no_std Newton square root for f64.
#[inline]
pub fn newton_sqrt_f64(val: f64, seed: f64) -> f64 {
    let mut x = seed;
    let mut k = 0;
    while k < 8 {
        x = 0.5 * (x + val / x);
        k += 1;
    }
    x
}

/// Integer-exact dual-frame weights scaled by d^2 via zeta(-1) = -1/12:
/// diagonal multiplier d*(d+1), uniform trace shift -1.
#[inline]
pub const fn zeta_dual_coeffs_scaled(d: i64) -> (i64, i64) {
    (d * (d + 1), -1)
}

/// Complex 2x2 Hermitian matrix entries [m00_re, m01_re, m01_im, m11_re].
pub fn d2_tetrahedral_projectors() -> [[f64; 4]; 4] {
    let s3 = newton_sqrt_f64(3.0, 1.7);
    let inv = 1.0 / s3;
    let signs: [(f64, f64, f64); 4] = [
        (1.0, 1.0, 1.0),
        (1.0, -1.0, -1.0),
        (-1.0, -1.0, 1.0),
        (-1.0, 1.0, -1.0),
    ];
    let mut out = [[0.0_f64; 4]; 4];
    let mut k = 0;
    while k < 4 {
        let (sx, sy, sz) = signs[k];
        out[k] = [
            0.5 * (1.0 + sz * inv),
            0.5 * (sx * inv),
            -0.5 * (sy * inv),
            0.5 * (1.0 - sz * inv),
        ];
        k += 1;
    }
    out
}

/// Dual-frame reconstruction of a 2x2 Hermitian operator from 4 tetrahedral Born probabilities
/// via zeta(-1) = -1/12: c1 = 1 - (12/2)*zeta(-1) = 3/2, c2 = (12/2)*zeta(-1) = -1/2.
pub fn d2_tetrahedral_recover(probs: [f64; 4]) -> [f64; 4] {
    let pis = d2_tetrahedral_projectors();
    let zeta_m1 = -1.0_f64 / 12.0_f64;
    let d = 2.0_f64;
    let c1 = 1.0 - (12.0 / d) * zeta_m1;
    let c2 = (12.0 / d) * zeta_m1;
    let mut rec = [0.0_f64; 4];
    let mut k = 0;
    while k < 4 {
        let w = d * c1 * probs[k] + c2;
        rec[0] += w * pis[k][0];
        rec[1] += w * pis[k][1];
        rec[2] += w * pis[k][2];
        rec[3] += w * pis[k][3];
        k += 1;
    }
    rec
}

/// Rationalized, cancellation-free evaluation of the d=2048 conductor monomial M_2048.
pub fn rationalized_m2048() -> f64 {
    const A: i128 = -73_534_985_899_138_338_825;
    const B: i128 = 35_923_312_651_511_805;
    const NM: i128 = -35_905_737_691_441_125;
    let rt = newton_sqrt_f64(4_190_205.0, 2048.0);
    (2.0 * (NM as f64)) / ((A as f64) - (B as f64) * rt)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn verify_all_reg16_3_axioms_and_frobenius() {
        for x_raw in 0u8..16 {
            let x = HorizonReg16_3(x_raw);
            assert_eq!(HorizonReg16_3::frob_mu(x.frob_delta()), x);
            assert_eq!(x.truth_swap().truth_swap(), x);
            assert_eq!(x.const_swap().const_swap(), x);
            assert_eq!(x.info_swap().info_swap(), x);
            for y_raw in 0u8..16 {
                let y = HorizonReg16_3(y_raw);
                assert_eq!(x.leq_t(y), y.truth_swap().leq_t(x.truth_swap()));
                assert_eq!(x.leq_c(y), x.truth_swap().leq_c(y.truth_swap()));
                assert_eq!(x.leq_i(y), x.truth_swap().leq_i(y.truth_swap()));
                assert_eq!(x.leq_c(y), y.const_swap().leq_c(x.const_swap()));
                assert_eq!(x.leq_i(y), y.info_swap().leq_i(x.info_swap()));
                assert_eq!(x.leq_t(y), x.info_swap().leq_t(y.info_swap()));
                assert_eq!(x.leq_c(y), x.info_swap().leq_c(y.info_swap()));
            }
        }
    }

    #[test]
    fn verify_belnap_c4_i_squared_equals_b() {
        let i_sq = BelnapC4::IMAG.mul(BelnapC4::IMAG);
        assert_eq!(i_sq, BelnapC4 { re: Four::B, im: Four::N });
        assert_eq!(Four::B.neg(), Four::B);
    }

    #[test]
    fn verify_horizon_gluing_and_cone_isolation() {
        let infalling = [HorizonReg16_3::T, HorizonReg16_3::T, HorizonReg16_3::EMPTY];
        let exterior = [HorizonReg16_3::F, HorizonReg16_3::EMPTY, HorizonReg16_3::F];
        let mut horizon = [HorizonReg16_3::EMPTY; 3];
        let gluts = glue_horizon_slices(&infalling, &exterior, &mut horizon);
        assert_eq!(gluts, 1);
        assert_eq!(horizon[0], HorizonReg16_3::TF_GLUT);

        let mut detectors = [HorizonReg16_3::T, HorizonReg16_3::F, HorizonReg16_3::T];
        let coupled = [true, false, false];
        propagate_selective(&mut detectors, HorizonReg16_3::TF_GLUT, &coupled);
        assert_eq!(detectors[0], HorizonReg16_3::TF_GLUT);
        assert_eq!(detectors[1], HorizonReg16_3::F);
        assert_eq!(detectors[2], HorizonReg16_3::T);
    }

    #[test]
    fn verify_fixed_point_bounds_and_uniqueness() {
        let f_interval = |x: HorizonReg16_3| HorizonReg16_3(0x1 | (x.0 & 0x6));
        let bounds = FixedPointBounds::compute(f_interval);
        assert_eq!(bounds.mu, HorizonReg16_3::T);
        assert_eq!(bounds.nu, HorizonReg16_3(0x7));
        assert!(!bounds.is_unique());
        assert!(bounds.encloses(HorizonReg16_3::TF_GLUT));

        let f_unique = |x: HorizonReg16_3| HorizonReg16_3(0x1 | ((x.0 & 0x2) >> 1));
        let ubounds = FixedPointBounds::compute(f_unique);
        assert!(ubounds.is_unique());
        assert_eq!(ubounds.mu, HorizonReg16_3::T);
    }

    #[test]
    fn verify_horizon_clock_o1_readout() {
        let step = |x: HorizonReg16_3| {
            HorizonReg16_3(x.0 ^ 0x5).truth_swap().union(HorizonReg16_3(x.0 & 0x4))
        };
        let clock = HorizonOrbitClock::certify(HorizonReg16_3::EMPTY, step);
        assert_eq!(clock.tau, 3);
        assert_eq!(clock.period, 4);
        let mut cur = HorizonReg16_3::EMPTY;
        for _ in 0..1000 {
            cur = step(cur);
        }
        assert_eq!(clock.read(1000), cur);
        assert_eq!(clock.read(1_000_000_000), HorizonReg16_3::L_T);
    }

    #[test]
    fn verify_crystal_horner_bijection() {
        for &addr in &[0u32, 1, 6_687_051, 12_089_822, 17_279_999] {
            let digits = CrystalAddress::decode(addr).unwrap();
            assert_eq!(CrystalAddress::encode(digits), Some(addr));
        }
        assert_eq!(CrystalAddress::decode(17_280_000), None);
    }

    #[test]
    fn verify_d2_tetrahedral_dual_frame_and_m2048() {
        let s3 = newton_sqrt_f64(3.0, 1.7);
        let probs = [
            0.25,
            0.25,
            0.25 + s3 / 12.0,
            0.25 - s3 / 12.0,
        ];
        let rec = d2_tetrahedral_recover(probs);
        let expected = [0.75_f64, 0.0_f64, 0.25_f64, 0.25_f64];
        let mut i = 0;
        while i < 4 {
            let diff = rec[i] - expected[i];
            assert!(diff > -1e-12 && diff < 1e-12);
            i += 1;
        }

        let m = rationalized_m2048();
        let target = 1.0 / 2048.0 - 2.0 / (2048.0 * 2048.0 * 2048.0);
        let mdiff = m - target;
        assert!(mdiff > -1e-12 && mdiff < 1e-12);
    }
}
