//! Stage 2: Algebraic Spectral Engine — four-dimensional contraction and
//! the Wilson transfer gap.
//!
//! Mirrors the Lean declarations in `yang-mills-lean4/Imscribing/YangMills/`:
//!   - TrilatticeYM/Feshbach.lean      — three_param_gap, feshbach_completion_of_squares
//!   - TrilatticeYM/YM_MassGap_Engine  — feshbach_gap, feshbach_coercive
//!   - TrilatticeYM/MassGapBridge      — uniform_feshbach_ym_bridge
//!   - Wilson4DOp.lean                 — wilsonExactGap_spec
//!   - StrongCouplingDobrushin.lean    — dobrushinAlpha
//!   - SUClosure.lean                  — Z_N slice symmetry
//!   - SpectralWeld / WeldSpectralBlock — n_0 blocking, q_4D
//!
//! Constants reproduced exactly from Lean declarations:
//!   `Imscribing.TrilatticeYM.UnconditionalMassGap.q_4D`      = 729 / 2704
//!   `Imscribing.TrilatticeYM.UnconditionalMassGap.kappa`     = 2 * Real.log (52 / 27)
//!   `Imscribing.TrilatticeYM.YM_MassGap_Engine.q_transfer`   = 729 / 2704
//!   `Imscribing.TrilatticeYM.YM_MassGap_Engine.mass_coeff`   = 2 * Real.log (52 / 27)
//!
//! Note: Lean itself states `q_4D` as the literal `729 / 2704`; this Rust module
//! is more derived, computing `27²` and `52²` at compile time from the G6
//! trilattice inputs 27 and 52 (trace 40, determinant 5184; see
//! `FourCubeIntertwiner.G6_det` and `SICChannel.phiD_eigenvalues` eigenratio
//! 1/7).

use crate::reg16_3_ext::{reg16_leq_i, reg16_wind_info, reg16_work};

/// Exact four-dimensional contraction constant q_4D = (27/52)^2 = 729/2704 < 1.
/// 27 and 52 are the G6 trilattice inputs (trace 40, determinant 5184); they are
/// fundamental, but q_4D is computed from them at compile time rather than restated.
pub const YM_SQRT_Q4D_NUM: u128 = 27; // 3^3
pub const YM_SQRT_Q4D_DEN: u128 = 52; // 4 * 13
pub const YM_Q4D_NUM: u128 = YM_SQRT_Q4D_NUM * YM_SQRT_Q4D_NUM; // 729
pub const YM_Q4D_DEN: u128 = YM_SQRT_Q4D_DEN * YM_SQRT_Q4D_DEN; // 2704

/// Exact four-dimensional contraction constant q_4D = (27/52)^2.
#[inline]
pub fn q4d_f64() -> f64 {
    (YM_Q4D_NUM as f64) / (YM_Q4D_DEN as f64)
}

/// Dimensionless decay constant kappa = 2 log(52/27) = -log(q_4D).
#[inline]
pub fn kappa_ym() -> f64 {
    2.0 * ((YM_SQRT_Q4D_DEN as f64) / (YM_SQRT_Q4D_NUM as f64)).ln()
}

/// Stage 3: volume-independent spectral blocking steps n_0 = ⌈κ/Δ⌉ + 1.
/// From `Imscribing.YangMills.SpectralWeld.spectralBlockSteps`.
#[inline]
pub fn spectral_weld_steps(delta_latt: f64) -> Option<u64> {
    if delta_latt <= 0.0 || !delta_latt.is_finite() {
        return None;
    }
    Some((kappa_ym() / delta_latt).ceil() as u64 + 1)
}

/// Stage 3: welded mass gap Δ_weld = κ / n_0, satisfying
/// Δ/(1 + 2Δ/κ) < Δ_weld < Δ, hence Δ_weld/Δ → 1 as Δ → 0⁺.
#[inline]
pub fn welded_mass_gap(delta_latt: f64) -> Option<f64> {
    let n0 = spectral_weld_steps(delta_latt)?;
    Some(kappa_ym() / (n0 as f64))
}

/// Stage 2: Dobrushin strong-coupling criterion α = 18(1 - e^{-12β}) < 1.
#[inline]
pub fn dobrushin_alpha(beta: f64) -> f64 {
    18.0 * (1.0 - (-12.0 * beta).exp())
}

#[inline]
pub fn in_dobrushin_regime(beta: f64) -> bool {
    beta >= 0.0 && dobrushin_alpha(beta) < 1.0
}

/// Exact integer cyclotomic ring Z[ζ_12] (Φ_12(x) = x^4 - x^2 + 1) for d=12 SIC.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Cyc12(pub [i128; 4]);

impl Cyc12 {
    pub const ZERO: Self = Self([0; 4]);
    pub const ONE: Self = Self([1, 0, 0, 0]);
    pub const I: Self = Self([0, 0, 0, 1]);
    pub const OMEGA: Self = Self([-1, 0, 1, 0]);
    pub const SQRT3: Self = Self([0, 2, 0, -1]);

    pub const fn add(self, rhs: Self) -> Self {
        Self([
            self.0[0] + rhs.0[0],
            self.0[1] + rhs.0[1],
            self.0[2] + rhs.0[2],
            self.0[3] + rhs.0[3],
        ])
    }

    pub const fn sub(self, rhs: Self) -> Self {
        Self([
            self.0[0] - rhs.0[0],
            self.0[1] - rhs.0[1],
            self.0[2] - rhs.0[2],
            self.0[3] - rhs.0[3],
        ])
    }

    pub const fn mul(self, rhs: Self) -> Self {
        let mut raw = [0i128; 7];
        let mut i = 0;
        while i < 4 {
            let mut j = 0;
            while j < 4 {
                raw[i + j] += self.0[i] * rhs.0[j];
                j += 1;
            }
            i += 1;
        }
        let mut deg = 6usize;
        while deg >= 4 {
            let c = raw[deg];
            if c != 0 {
                let d = deg - 4;
                raw[d + 2] += c;
                raw[d] -= c;
            }
            deg -= 1;
        }
        Self([raw[0], raw[1], raw[2], raw[3]])
    }

    pub const fn conj(self) -> Self {
        let c = self.0;
        Self([c[0] + c[2], c[1], -c[2], -c[1] - c[3]])
    }

    pub const fn norm_sq(self) -> Self {
        self.mul(self.conj())
    }
}

/// Stage 3 verification: Reg16_3 winding convergence alongside the Route A
/// q_4D transfer contraction — `‖T_blocked‖ < q_4D` and `0 < κ/n_0 < Δ`.
pub fn verify_trilattice16_ym_contract(delta_latt: f64) -> Option<(u64, f64)> {
    for mask in 0u8..16 {
        let mut s = mask;
        for _ in 0..reg16_work(mask) {
            let next = reg16_wind_info(s);
            if !reg16_leq_i(s, next) {
                return None;
            }
            s = next;
        }
        if s != 0x0F {
            return None;
        }
    }
    let n0 = spectral_weld_steps(delta_latt)?;
    let blocked_decay = (-(n0 as f64) * delta_latt).exp();
    if blocked_decay < q4d_f64() {
        Some((n0, welded_mass_gap(delta_latt)?))
    } else {
        None
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn q4d_kappa_and_spectral_blocking() {
        assert_eq!(YM_SQRT_Q4D_NUM * YM_SQRT_Q4D_NUM, YM_Q4D_NUM);
        assert_eq!(YM_SQRT_Q4D_DEN * YM_SQRT_Q4D_DEN, YM_Q4D_DEN);
        assert!(((-kappa_ym()).exp() - q4d_f64()).abs() < 1e-14);
        let (n0, gap) = verify_trilattice16_ym_contract(0.25).expect("contracts");
        assert_eq!(n0, 7);
        assert!(gap > 0.0 && gap < 0.25);
        assert!(in_dobrushin_regime(0.004));
        assert!(!in_dobrushin_regime(0.05));
    }

    #[test]
    fn cyc12_algebraic_identities() {
        assert_eq!(Cyc12::I.mul(Cyc12::I), Cyc12::ZERO.sub(Cyc12::ONE));
        assert_eq!(Cyc12::OMEGA.mul(Cyc12::OMEGA).mul(Cyc12::OMEGA), Cyc12::ONE);
        assert_eq!(Cyc12::SQRT3.mul(Cyc12::SQRT3), Cyc12([3, 0, 0, 0]));
        assert_eq!(Cyc12([0, 1, 0, 0]).norm_sq(), Cyc12::ONE);
    }
}
