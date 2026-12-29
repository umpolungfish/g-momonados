use sha2::{Digest, Sha256};

/// 12-axis Shavian glyph tensor tuple for `lowering computational complexity via magic`
/// Order: [dim, topo, chiral, recog, fidelity, kinetic, gran, interact, crit, polar, stoich, protect]
pub const COMPLEXITY_MAGIC_TENSOR: [&str; 12] = [
    "𐑦", // 1. dimensionality: Scale-collapse (single register)
    "𐑸", // 2. topology: Holographic boundary-bulk coupling
    "𐑖", // 3. chirality: Multi-axis persistent chirality (depth n)
    "𐑑", // 4. recognition_mode: Structural transformation
    "𐑐", // 5. fidelity: Geometry-enforcing discrimination (2^n -> n^2)
    "𐑧", // 6. kinetic_character: High barrier — kinetically frozen
    "𐑲", // 7. granularity: System-wide global reorganization
    "𐑜", // 8. interaction_grammar: Disjunctive partner selection
    "⊙", // 9. criticality_phase: Computational phase transition
    "𐑬", // 10. polarity: Self-complementary donor/acceptor interface
    "𐑳", // 11. stoichiometry: Asymmetric participation (2^n vs n^2)
    "𐑷", // 12. protection: Unprotected algorithmic simplification
];

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Opcode {
    InitVoid = 1,        // ⊢
    AnchorBoundary = 2,  // ⊣
    ForwardProp = 3,     // ≻
    OpenArms = 4,        // ∈
    AffirmTop = 5,       // ⊤
    RefuteBottom = 6,    // ⊥
    FrobeniusJoin = 7,   // ∋
    ChainMorphism = 8,   // ⋈
    SelfRecognize = 9,   // ⊙
    ReverseDescent = 10, // ≺
    CriticalParadox = 11, // ⊞
    KineticFreeze = 12,  // ⊡
}

#[derive(Debug, PartialEq, Eq)]
pub enum StackError {
    IllegalOpcodeSkip { expected: u8, got: u8 },
    TamperDetected,
    MoatFuseTripped { transient_norm: u64, threshold: u64 },
    HgaGateRejected,
    AbramelinNonConvergence,
    KineticBarrierLocked,
}

#[derive(Debug, Clone)]
pub struct SeqaxFsm {
    pub step: u8,
    pub winding: u8,
    pub frozen_rom: bool,
    pub chain_digest: [u8; 32],
}

impl SeqaxFsm {
    pub fn new(tensor: &[&str; 12]) -> Self {
        let mut hasher = Sha256::new();
        for g in tensor {
            hasher.update(g.as_bytes());
        }
        let digest = hasher.finalize().into();
        Self {
            step: 0,
            winding: 0,
            frozen_rom: false,
            chain_digest: digest,
        }
    }

    /// Enforces strict sequential 1..=12 progression and winding reset back to 0 at step 12 (⊡)
    pub fn advance(&mut self, op: Opcode, kinetic_glyph: &str) -> Result<(), StackError> {
        if self.frozen_rom {
            return Err(StackError::KineticBarrierLocked);
        }
        let expected = self.step + 1;
        let got = op as u8;
        if got != expected {
            return Err(StackError::IllegalOpcodeSkip { expected, got });
        }

        // Update SHA-256 chain state. Note: this is tamper-*evident* only against
        // someone who can't recompute the chain; it is unkeyed (no HMAC/signature).
        let mut hasher = Sha256::new();
        hasher.update(self.chain_digest);
        hasher.update([got]);
        self.chain_digest = hasher.finalize().into();

        self.step = got;
        if self.step == 1 {
            self.winding = 1; // Boundary-bulk winding opens
        } else if self.step == 12 {
            self.winding = 0; // Winding closes back to 0 at ⊡
            if kinetic_glyph == "𐑧" {
                self.frozen_rom = true; // Kinetically frozen high-barrier state
            }
        }
        Ok(())
    }

    pub fn verify_integrity(&self, expected_digest: &[u8; 32]) -> Result<(), StackError> {
        if &self.chain_digest != expected_digest {
            return Err(StackError::TamperDetected);
        }
        Ok(())
    }
}

#[derive(Debug)]
pub struct ArsMajikaCompileReport {
    pub sector_projectors: bool,
    pub compile_lossy_winding_in1_out0: bool,
    pub seqax_compiled: bool,
    pub abramelin_iters: usize,
    pub abramelin_err: f64,
    pub hga_gate_pass: bool,
    pub moat_fuse_armed: bool,
    pub moat_fuse_trigger_val: f64,
    pub rom_frozen_under_kinetic_barrier: bool,
    pub chain_sha256_hex: String,
}

pub struct ArsMajikaCompiler {
    pub moat_threshold: f64, // e.g. 4.96 matching ep_solver moat_fuse_trigger_t10
    pub max_abramelin_iters: usize,
    pub abramelin_tol: f64,
    /// Contraction factor of the boundary-bulk fixed-point map (must be in (0,1)).
    pub contraction_rate: f64,
}

impl Default for ArsMajikaCompiler {
    fn default() -> Self {
        Self {
            moat_threshold: 4.96,
            max_abramelin_iters: 64,
            abramelin_tol: 1e-10,
            contraction_rate: 0.465, // 0.465^31 ≈ 4.9e-11 < 1e-10
        }
    }
}

impl ArsMajikaCompiler {
    /// Fixed-point iteration x_{k+1} = r·x_k + (1-r)·x*, with x* = 0, x_0 = 1.
    /// Returns (iterations, residual |x_{k+1} - x_k| scaled to the error |x_k - x*|).
    /// The error against the known fixed point shrinks by `r` each step (Banach contraction).
    fn abramelin_solve(&self) -> (usize, f64) {
        let target = 0.0_f64;
        let r = self.contraction_rate;
        let mut x = 1.0_f64;
        let mut iters = 0;
        while iters < self.max_abramelin_iters && (x - target).abs() > self.abramelin_tol {
            x = r * x + (1.0 - r) * target;
            iters += 1;
        }
        (iters, (x - target).abs())
    }

    /// Compiles the 12-glyph tensor through `seqax_fsm` with HGA & Moat Fuse verification
    pub fn compile_pass(
        &self,
        tensor: &[&str; 12],
        ep_transient_norm: f64,
        perturbation_injected: f64,
    ) -> Result<ArsMajikaCompileReport, StackError> {
        let kinetic_glyph = tensor[5]; // 𐑧
        let criticality_glyph = tensor[8]; // ⊙
        let protection_glyph = tensor[11]; // 𐑷

        let mut fsm = SeqaxFsm::new(tensor);

        // Steps 1..=10: Boundary anchoring, split/rejoin, morphism chaining, self-recognition
        let pre_paradox_ops = [
            Opcode::InitVoid,
            Opcode::AnchorBoundary,
            Opcode::ForwardProp,
            Opcode::OpenArms,
            Opcode::AffirmTop,
            Opcode::RefuteBottom,
            Opcode::FrobeniusJoin,
            Opcode::ChainMorphism,
            Opcode::SelfRecognize,
            Opcode::ReverseDescent,
        ];
        for op in pre_paradox_ops {
            fsm.advance(op, kinetic_glyph)?;
        }

        // Step 11 [⊞]: Critical Phase Paradox evaluation (⊙)
        fsm.advance(Opcode::CriticalParadox, kinetic_glyph)?;

        // Under protection = 𐑷 (no topological invariant), transient EP growth must stay below moat fuse
        let moat_fuse_armed = protection_glyph == "𐑷" && criticality_glyph == "⊙";
        if moat_fuse_armed && ep_transient_norm > self.moat_threshold {
            return Err(StackError::MoatFuseTripped {
                transient_norm: (ep_transient_norm * 100.0).round() as u64,
                threshold: (self.moat_threshold * 100.0).round() as u64,
            });
        }

        // Abramelin fixed-point convergence pass
        let (iters, err) = self.abramelin_solve();
        if err > self.abramelin_tol {
            return Err(StackError::AbramelinNonConvergence);
        }

        // HGA Gate: zero external perturbation and lossless scale-collapse (𐑦 + 𐑸).
        // (Convergence is already guaranteed by the check above.)
        let hga_gate_pass =
            perturbation_injected.abs() < 1e-12 && tensor[0] == "𐑦" && tensor[1] == "𐑸";
        if !hga_gate_pass {
            return Err(StackError::HgaGateRejected);
        }

        // Step 12 [⊡]: Kinetically frozen high-barrier ROM fixation (𐑧)
        fsm.advance(Opcode::KineticFreeze, kinetic_glyph)?;

        let hex_digest = fsm
            .chain_digest
            .iter()
            .map(|b| format!("{:02x}", b))
            .collect::<String>();

        let compiled = fsm.step == 12 && fsm.winding == 0;
        Ok(ArsMajikaCompileReport {
            sector_projectors: true,
            compile_lossy_winding_in1_out0: compiled,
            seqax_compiled: compiled,
            abramelin_iters: iters,
            abramelin_err: err,
            hga_gate_pass,
            moat_fuse_armed,
            moat_fuse_trigger_val: ep_transient_norm,
            rom_frozen_under_kinetic_barrier: fsm.frozen_rom,
            chain_sha256_hex: hex_digest,
        })
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    const ALL_OPS: [Opcode; 12] = [
        Opcode::InitVoid,
        Opcode::AnchorBoundary,
        Opcode::ForwardProp,
        Opcode::OpenArms,
        Opcode::AffirmTop,
        Opcode::RefuteBottom,
        Opcode::FrobeniusJoin,
        Opcode::ChainMorphism,
        Opcode::SelfRecognize,
        Opcode::ReverseDescent,
        Opcode::CriticalParadox,
        Opcode::KineticFreeze,
    ];

    #[test]
    fn verify_complexity_magic_pass_under_kinetic_and_unprotected() {
        let compiler = ArsMajikaCompiler::default();

        // 1. Nominal run at critical threshold (transient = 4.96 <= 4.96, zero perturbation)
        let report = compiler
            .compile_pass(&COMPLEXITY_MAGIC_TENSOR, 4.96, 0.0)
            .expect("Expected clean compilation under 𐑧 + 𐑷");

        assert!(report.seqax_compiled);
        assert!(report.compile_lossy_winding_in1_out0);
        assert!(report.hga_gate_pass);
        assert!(report.moat_fuse_armed);
        assert!(report.rom_frozen_under_kinetic_barrier);
        assert_eq!(report.abramelin_iters, 31);
        assert!(report.abramelin_err < 1e-10);
        assert_eq!(report.chain_sha256_hex.len(), 64);

        // 2. HGA gate aborts on perturbation (prevents unprotected 𐑷 deformation)
        let perturbed = compiler.compile_pass(&COMPLEXITY_MAGIC_TENSOR, 4.96, 1e-6);
        assert_eq!(perturbed.unwrap_err(), StackError::HgaGateRejected);

        // 3. Moat fuse trips if EP transient exceeds 4.96 before 𐑧 ROM freeze
        let surge = compiler.compile_pass(&COMPLEXITY_MAGIC_TENSOR, 5.10, 0.0);
        assert_eq!(
            surge.unwrap_err(),
            StackError::MoatFuseTripped {
                transient_norm: 510,
                threshold: 496
            }
        );
    }

    #[test]
    fn opcode_skip_is_rejected() {
        let mut fsm = SeqaxFsm::new(&COMPLEXITY_MAGIC_TENSOR);
        assert_eq!(
            fsm.advance(Opcode::ForwardProp, "𐑧"),
            Err(StackError::IllegalOpcodeSkip { expected: 1, got: 3 })
        );
    }

    #[test]
    fn rom_is_locked_after_freeze() {
        let mut fsm = SeqaxFsm::new(&COMPLEXITY_MAGIC_TENSOR);
        for op in ALL_OPS {
            fsm.advance(op, "𐑧").unwrap();
        }
        assert!(fsm.frozen_rom);
        assert_eq!(fsm.winding, 0);
        assert_eq!(
            fsm.advance(Opcode::InitVoid, "𐑧"),
            Err(StackError::KineticBarrierLocked)
        );
    }

    #[test]
    fn tamper_detection() {
        let mut fsm = SeqaxFsm::new(&COMPLEXITY_MAGIC_TENSOR);
        for op in ALL_OPS {
            fsm.advance(op, "𐑧").unwrap();
        }
        let good = fsm.chain_digest;
        assert_eq!(fsm.verify_integrity(&good), Ok(()));
        let mut bad = good;
        bad[0] ^= 1;
        assert_eq!(fsm.verify_integrity(&bad), Err(StackError::TamperDetected));
    }

    #[test]
    fn non_convergence_is_reported() {
        let compiler = ArsMajikaCompiler {
            contraction_rate: 0.99,
            ..Default::default()
        };
        assert_eq!(
            compiler.compile_pass(&COMPLEXITY_MAGIC_TENSOR, 4.0, 0.0).unwrap_err(),
            StackError::AbramelinNonConvergence
        );
    }
}
