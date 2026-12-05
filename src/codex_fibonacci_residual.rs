//! Exact Z[zeta_20] Fibonacci B_3 braid matrices + Reg16_3 non-commutative Codex residual.
//! Unifies `cyclotomic_exact::Cyc20` and `reg16_3_ext` with Appendix A of THE_CODEX_FIBONACCI.md.

use crate::cyclotomic_exact::Cyc20;
use crate::reg16_3_ext::{reg16_fuse_ntf, reg16_inc_noncomm, reg16_join_i, reg16_split_ntf};

/// Exact 2x2 matrix over Z[zeta_20] (zero FPU) for the 3-anyon tau-sector fusion space.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct FibMat2(pub [[Cyc20; 2]; 2]);

impl FibMat2 {
    pub const ID: Self = Self([[Cyc20::ONE, Cyc20::ZERO], [Cyc20::ZERO, Cyc20::ONE]]);

    /// Similarity-rescaled Fibonacci F-matrix (`phi^{-1} = zeta_5 + zeta_5^4` in Z[zeta_20], `F^2 = I`).
    pub fn f_matrix() -> Self {
        let z5 = Cyc20::ZETA5;
        let z5_4 = z5.mul(z5).mul(z5).mul(z5);
        let x = z5.add(z5_4); // phi^-1 = zeta_5 + zeta_5^-1
        Self([[x, Cyc20::ONE], [x, Cyc20::ZERO.sub(x)]])
    }

    /// `sigma_1 = diag(R_1, R_tau)` with `R_1 = zeta_5^3 = e^{-4 pi i / 5}`, `R_tau = -zeta_5^4 = e^{3 pi i / 5}`.
    pub fn sigma_1() -> Self {
        let z5 = Cyc20::ZETA5;
        let z5_2 = z5.mul(z5);
        let z5_3 = z5_2.mul(z5);
        let z5_4 = z5_2.mul(z5_2);
        let r1 = z5_3;
        let r_tau = Cyc20::ZERO.sub(z5_4);
        Self([[r1, Cyc20::ZERO], [Cyc20::ZERO, r_tau]])
    }

    /// `sigma_2 = F * sigma_1 * F` (exact conjugate in Z[zeta_20]).
    pub fn sigma_2() -> Self {
        let f = Self::f_matrix();
        f.mul(Self::sigma_1()).mul(f)
    }

    pub fn mul(self, rhs: Self) -> Self {
        let a = self.0;
        let b = rhs.0;
        let c00 = a[0][0].mul(b[0][0]).add(a[0][1].mul(b[1][0]));
        let c01 = a[0][0].mul(b[0][1]).add(a[0][1].mul(b[1][1]));
        let c10 = a[1][0].mul(b[0][0]).add(a[1][1].mul(b[1][0]));
        let c11 = a[1][0].mul(b[0][1]).add(a[1][1].mul(b[1][1]));
        Self([[c00, c01], [c10, c11]])
    }
}

/// SIXTEEN_3 (`Reg16_3`) residual preserving `{T,F}` (0x06) separately from `{B}` (0x01)
/// and distinguishing non-commutative braid order via `reg16_inc_noncomm`.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct CodexBraidResidual {
    pub comp: u8,
    pub leak: u8,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum CodexTier {
    Terminal,         // comp=T(0x04), leak=T(0x04)
    UnresolvedLeak,   // comp=T, leak=N(0x08)/0x00
    Crowley,          // comp has T, leak is dialetheic ({T,F}=0x06 or {B}=0x01 or IsBoth)
    Contaminated,     // comp=T, leak=F(0x02)
    InconsistentBoth, // comp is IsBoth AND leak retains independent state
    Failed,
}

impl CodexBraidResidual {
    #[inline]
    pub const fn new(comp: u8, leak: u8) -> Self {
        Self { comp: comp & 0x0F, leak: leak & 0x0F }
    }

    #[inline]
    pub const fn is_both(reg16: u8) -> bool {
        ((reg16 & 0x05) != 0) && ((reg16 & 0x03) != 0)
    }

    pub const fn tier(self) -> CodexTier {
        if Self::is_both(self.comp) {
            return CodexTier::InconsistentBoth;
        }
        if (self.comp & 0x02) != 0 {
            return CodexTier::Failed;
        }
        if (self.comp & 0x04) == 0 {
            return CodexTier::UnresolvedLeak;
        }
        if Self::is_both(self.leak) {
            CodexTier::Crowley
        } else if (self.leak & 0x02) != 0 {
            CodexTier::Contaminated
        } else if (self.leak & 0x04) != 0 {
            CodexTier::Terminal
        } else {
            CodexTier::UnresolvedLeak
        }
    }

    /// Commutative evidence accumulation (`join_i`) for unordered arm fusion.
    #[inline]
    pub const fn fuse_unordered(self, other: Self) -> Self {
        Self::new(reg16_join_i(self.comp, other.comp), reg16_join_i(self.leak, other.leak))
    }

    /// Non-commutative ordered composition (`Inc`) preserving braid order `a -> b != b -> a`.
    #[inline]
    pub const fn compose_ordered(self, next: Self) -> Self {
        Self::new(reg16_inc_noncomm(self.comp, next.comp), reg16_inc_noncomm(self.leak, next.leak))
    }

    /// Exact 3-way Frobenius split & fuse (`mu o delta = id` on all 256 states).
    #[inline]
    pub const fn split_fuse_closed(self) -> bool {
        let (cn, ct, cf) = reg16_split_ntf(self.comp);
        let (ln, lt, lf) = reg16_split_ntf(self.leak);
        reg16_fuse_ntf(cn, ct, cf) == self.comp && reg16_fuse_ntf(ln, lt, lf) == self.leak
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn fibonacci_yang_baxter_and_non_commutativity_exact() {
        let f = FibMat2::f_matrix();
        assert_eq!(f.mul(f), FibMat2::ID);

        let s1 = FibMat2::sigma_1();
        let s2 = FibMat2::sigma_2();
        assert_ne!(s1.mul(s2), s2.mul(s1));
        assert_eq!(s1.mul(s2).mul(s1), s2.mul(s1).mul(s2));
    }

    #[test]
    fn reg16_crowley_and_exact_split_fuse() {
        let clean = CodexBraidResidual::new(0x04, 0x04);
        let dirty = CodexBraidResidual::new(0x04, 0x02);
        let crowley = clean.fuse_unordered(dirty);
        assert_eq!(crowley.leak, 0x06); // {T, F} distinct from {B}=0x01
        assert_eq!(crowley.tier(), CodexTier::Crowley);
        assert!(crowley.split_fuse_closed());

        // Non-commutative ordered composition distinguishes {T}->{F} vs {F}->{T}
        let a = CodexBraidResidual::new(0x04, 0x04);
        let b = CodexBraidResidual::new(0x02, 0x02);
        assert_ne!(a.compose_ordered(b), b.compose_ordered(a));
    }
}
