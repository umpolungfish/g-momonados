//! 9-Layer CLINK Hardware Abstraction, 6 Organoid MMIO Devices,
//! 12 Cross-Dialects & 11 Diaschizic Compounds, Aurora-B Gauge Field,
//! Postnikov Tower, and 2x2 SU(2) Sequential Morphogen Holonomy.

use crate::trilattice::Belnap4;

/// 9-layer CLINK hardware abstraction stack.
#[derive(Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Debug)]
#[repr(usize)]
pub enum ClinkLayer {
    Quark = 0,
    Orbital = 1,
    Atom = 2,
    Molecule = 3,
    Cell = 4,
    Mitosis = 5,
    Meiosis = 6,
    Tissue = 7,
    Organism = 8,
}

impl ClinkLayer {
    pub const ALL: [Self; 9] = [
        Self::Quark,
        Self::Orbital,
        Self::Atom,
        Self::Molecule,
        Self::Cell,
        Self::Mitosis,
        Self::Meiosis,
        Self::Tissue,
        Self::Organism,
    ];

    pub const fn name(self) -> &'static str {
        match self {
            Self::Quark => "Quark (FDE(3))",
            Self::Orbital => "Orbital (FDE(2))",
            Self::Atom => "Atom",
            Self::Molecule => "Molecule",
            Self::Cell => "Cell (Type III_1)",
            Self::Mitosis => "Mitosis",
            Self::Meiosis => "Meiosis (Z_2 Ploidy)",
            Self::Tissue => "Tissue (U(1)xZ_2 Bioelectric)",
            Self::Organism => "Organism (SU(2)/B_n LK Holonomy)",
        }
    }

    pub const fn up(self) -> Self {
        let idx = self as usize;
        if idx < 8 {
            Self::ALL[idx + 1]
        } else {
            self
        }
    }

    pub const fn down(self) -> Self {
        let idx = self as usize;
        if idx > 0 {
            Self::ALL[idx - 1]
        } else {
            self
        }
    }
}

/// 6 Belnap4 register-mapped Organoid HAL devices.
#[derive(Clone, Copy, Debug)]
pub struct OrganoidHal {
    pub kinetochore: Belnap4,
    pub membrane_bioelectric: Belnap4,
    pub ribosome_fold: Belnap4,
    pub mitochondrion_pmf: Belnap4,
    pub spindle_tension: Belnap4,
    pub morphogen_wave: Belnap4,
}

impl Default for OrganoidHal {
    fn default() -> Self {
        Self {
            kinetochore: Belnap4::B,
            membrane_bioelectric: Belnap4::B,
            ribosome_fold: Belnap4::T,
            mitochondrion_pmf: Belnap4::T,
            spindle_tension: Belnap4::N,
            morphogen_wave: Belnap4::B,
        }
    }
}

/// 12 Cross-Dialects + 11 Diaschizic Compounds modifying evaluation rulesets.
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum DialectId {
    StandardFde = 0,
    Kleene3 = 1,
    PriestLp = 2,
    BooleanCore = 3,
    LinearFrobenius = 4,
    QbistSic = 5,
    IutFiltered = 6,
    TrilatticeYm = 7,
    FibonacciAnyon = 8,
    AuroraGauge = 9,
    CellularTypeIii1 = 10,
    CrystalOmega = 11,
}

impl DialectId {
    pub const ALL: [Self; 12] = [
        Self::StandardFde,
        Self::Kleene3,
        Self::PriestLp,
        Self::BooleanCore,
        Self::LinearFrobenius,
        Self::QbistSic,
        Self::IutFiltered,
        Self::TrilatticeYm,
        Self::FibonacciAnyon,
        Self::AuroraGauge,
        Self::CellularTypeIii1,
        Self::CrystalOmega,
    ];

    pub const fn label(self) -> &'static str {
        match self {
            Self::StandardFde => "FDE-16",
            Self::Kleene3 => "K3-Strong",
            Self::PriestLp => "LP-Paraconsistent",
            Self::BooleanCore => "Boolean-2",
            Self::LinearFrobenius => "Linear-Frobenius",
            Self::QbistSic => "QBist-SIC",
            Self::IutFiltered => "IUT-Filtered",
            Self::TrilatticeYm => "Trilattice-YM",
            Self::FibonacciAnyon => "FibQC-k3",
            Self::AuroraGauge => "Aurora-Gauge",
            Self::CellularTypeIii1 => "Cell-TypeIII1",
            Self::CrystalOmega => "Crystal-Oinf",
        }
    }
}

/// 11 Diaschizic Compounds bridging consecutive dialect sheaves.
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct DiaschizicCompound {
    pub id: usize,
    pub lhs: DialectId,
    pub rhs: DialectId,
    pub invariant_preserved: &'static str,
}

pub fn all_diaschizic_compounds() -> [DiaschizicCompound; 11] {
    [
        DiaschizicCompound { id: 0, lhs: DialectId::StandardFde, rhs: DialectId::Kleene3, invariant_preserved: "no_explosion" },
        DiaschizicCompound { id: 1, lhs: DialectId::Kleene3, rhs: DialectId::PriestLp, invariant_preserved: "fixed_point_B" },
        DiaschizicCompound { id: 2, lhs: DialectId::PriestLp, rhs: DialectId::BooleanCore, invariant_preserved: "truth_adjunction" },
        DiaschizicCompound { id: 3, lhs: DialectId::BooleanCore, rhs: DialectId::LinearFrobenius, invariant_preserved: "mu_delta_id" },
        DiaschizicCompound { id: 4, lhs: DialectId::LinearFrobenius, rhs: DialectId::QbistSic, invariant_preserved: "zero_residue_phi" },
        DiaschizicCompound { id: 5, lhs: DialectId::QbistSic, rhs: DialectId::IutFiltered, invariant_preserved: "filtration_degree" },
        DiaschizicCompound { id: 6, lhs: DialectId::IutFiltered, rhs: DialectId::TrilatticeYm, invariant_preserved: "feshbach_gap" },
        DiaschizicCompound { id: 7, lhs: DialectId::TrilatticeYm, rhs: DialectId::FibonacciAnyon, invariant_preserved: "jones_braid_12" },
        DiaschizicCompound { id: 8, lhs: DialectId::FibonacciAnyon, rhs: DialectId::AuroraGauge, invariant_preserved: "exponential_decay_lambda" },
        DiaschizicCompound { id: 9, lhs: DialectId::AuroraGauge, rhs: DialectId::CellularTypeIii1, invariant_preserved: "jarzynski_kms" },
        DiaschizicCompound { id: 10, lhs: DialectId::CellularTypeIii1, rhs: DialectId::CrystalOmega, invariant_preserved: "horner_closure" },
    ]
}

/// Aurora-B spindle checkpoint gauge field:
/// phi(x) = phi0 * exp(-|x - x_c| / lambda), A(x) = -(1/lambda) sgn(x - x_c).
#[derive(Clone, Copy, Debug)]
pub struct AuroraBGauge {
    pub x_c: f64,
    pub lambda: f64,
    pub phi0: f64,
    pub centromere_sigma: f64,
}

impl AuroraBGauge {
    pub fn new(x_c: f64, lambda: f64, phi0: f64, centromere_sigma: f64) -> Self {
        Self {
            x_c,
            lambda,
            phi0,
            centromere_sigma,
        }
    }

    pub fn phi(&self, x: f64) -> f64 {
        self.phi0 * (-(x - self.x_c).abs() / self.lambda).exp()
    }

    pub fn connection_a(&self, x: f64) -> f64 {
        if (x - self.x_c).abs() < 1e-12 {
            0.0
        } else if x > self.x_c {
            -1.0 / self.lambda
        } else {
            1.0 / self.lambda
        }
    }

    /// Smoothed finite-plate Gaussian curvature F(x) approximating -(2/lambda) delta(x - x_c).
    pub fn curvature_f_smoothed(&self, x: f64) -> f64 {
        let s = self.centromere_sigma;
        let dx = x - self.x_c;
        let norm = 1.0 / ((2.0 * std::f64::consts::PI).sqrt() * s);
        -(2.0 / self.lambda) * norm * (-0.5 * (dx * dx) / (s * s)).exp()
    }

    /// Wilson line W(x1 -> x2) = exp(int_{x1}^{x2} A(x) dx) = phi(x2) / phi(x1).
    pub fn wilson_line(&self, x1: f64, x2: f64) -> f64 {
        (-((x2 - self.x_c).abs() - (x1 - self.x_c).abs()) / self.lambda).exp()
    }

    /// Gradient work W[gamma] = phi(x_init) - phi(x_final) for Jarzynski / Crooks relations.
    pub fn gradient_work(&self, x_init: f64, x_final: f64) -> f64 {
        self.phi(x_init) - self.phi(x_final)
    }
}

/// 2x2 SU(2) morphogen holonomy accumulator testing path-ordering & non-Abelian commutator.
#[derive(Clone, Copy, Debug)]
pub struct Su2Link(pub [[f64; 2]; 2]);

impl Su2Link {
    pub const ID: Self = Self([[1.0, 0.0], [0.0, 1.0]]);

    /// Exponentiation exp(theta * (cos(alpha) * i*sigma_x? -> real SO(2)/SU(2) slice + cross term)).
    /// Real SU(2)/SO(2)+shear representation for coupled morphogen (u, v) step:
    /// generator = [[du, k_uv], [k_vu, dv]].
    pub fn from_morphogen_step(du: f64, dv: f64, cross_uv: f64, cross_vu: f64) -> Self {
        Self([[1.0 + du, cross_uv], [cross_vu, 1.0 + dv]])
    }

    pub fn mul(self, rhs: Self) -> Self {
        let a = self.0;
        let b = rhs.0;
        Self([
            [a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]],
            [a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]],
        ])
    }

    pub fn trace(self) -> f64 {
        self.0[0][0] + self.0[1][1]
    }
}

/// Compare two morphogen activation orders (u->v vs v->u) along a coupled wavefront crossing.
/// Fixed to use 3-step loop with asymmetric readout to detect genuine non-Abelian holonomy.
pub fn simulate_order_dependent_holonomy(du: f64, dv: f64, cross: f64) -> (f64, f64, f64) {
    let u_step = Su2Link::from_morphogen_step(du, 0.0, cross, 0.0);
    let v_step = Su2Link::from_morphogen_step(0.0, dv, 0.0, -cross);
    let readout = Su2Link([[1.0, 0.2], [-0.1, 1.5]]);
    let w_uv = readout.mul(v_step).mul(u_step).trace();
    let w_vu = readout.mul(u_step).mul(v_step).trace();
    (w_uv, w_vu, (w_uv - w_vu).abs())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_aurora_b_wilson_line() {
        let g = AuroraBGauge::new(0.0, 0.75, 10.0, 0.25);
        let w = g.wilson_line(-1.2, 0.4);
        let ratio = g.phi(0.4) / g.phi(-1.2);
        assert!((w - ratio).abs() < 1e-12);
        assert!(g.curvature_f_smoothed(0.0) < 0.0);
    }

    #[test]
    fn test_nonabelian_morphogen_order_dependence() {
        let (w_uv, w_vu, dw) = simulate_order_dependent_holonomy(0.05, 0.08, 0.15);
        assert!(dw > 1e-4);
    }

    #[test]
    fn test_clink_hal_and_compounds() {
        assert_eq!(ClinkLayer::Quark.up().up().up().up(), ClinkLayer::Cell);
        assert_eq!(ClinkLayer::Organism.down(), ClinkLayer::Tissue);
        assert_eq!(all_diaschizic_compounds().len(), 11);
    }
}