"""
MathematicalPhysics Discipline Register
Maps CLINK primitives to concepts in MathematicalPhysics
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class MathematicalPhysicsRegister(TemplateDisciplineRegister):
    """MathematicalPhysics - Rigorous formulations of physical theory: Hamiltonian systems, spectral theory, statistical mechanics"""

    @classmethod
    def get_name(cls):
        return "mathematical_physics"

    @classmethod
    def get_description(cls):
        return "Rigorous formulations of physical theory: Hamiltonian systems, spectral theory, statistical mechanics"

    def to_lean_imports(self):
        return ["Mathlib.Analysis.Calculus.FDeriv.Basic", "Mathlib.LinearAlgebra.Matrix.Spectrum"]

    def to_lean_definitions(self):
        return """
-- Mathematical physics definitions for CLINK decomposition

variable {M : Type*} [PlotTopology M]

def Hamiltonian (H : ℕ → ℝ) (q p : ℕ → ℝ) : Prop := sorry
def PoissonBracket (f g : ℕ → ℝ) : ℝ := sorry
def PartitionFunction (β : ℝ) (E : ℕ → ℝ) : ℝ := ∑ i, exp (-β * E i)
def Conserved (f : (ℝ → ℝ) → Prop) : Prop := sorry
def SymplecticForm (ω : Type) : Prop := sorry

"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"(q(t), p(t)) ∈ phase space",
                "lean_expression": "q p phase trajectory",
                "description": "Phase-space trajectory",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            1: {
                "conventional_math": r"ṗ = −∂H/∂q",
                "lean_expression": "p' = -∂ H / ∂ q",
                "description": "Canonical momentum evolution",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"Φ_t time-evolution flow",
                "lean_expression": "Φ_t symplectic flow",
                "description": "Hamiltonian flow direction",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"{f, g} ≠ 0 non-commuting",
                "lean_expression": "PoissonBracket f g ≠ 0",
                "description": "Non-vanishing Poisson bracket",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"Cantor tensor observable product",
                "lean_expression": "Pairing of observables",
                "description": "Observable pairing",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"Z(β) → ∞, H min",
                "lean_expression": "PartitionFunction β E",
                "description": "Partition function binding configuration weights",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            6: {
                "conventional_math": r"x ∈ invariance set",
                "lean_expression": "x ∈ FixedSet Φ_t",
                "description": "State in invariant set",
                "promoted_atom": "HOLOBOUND",
            },
            7: {
                "conventional_math": r"{H_i} symmetry algebra",
                "lean_expression": "Lie algebra of symmetries",
                "description": "Symmetry generator family",
                "promoted_atom": "ZWIND",
            },
            8: {
                "conventional_math": r"\\xi → ∞ ∧ μ∘δ = id",
                "lean_expression": "IsFrobeniusCarrier ∧ mu >>= delta = id",
                "description": "Canonical self-consistency: Frobenius identity on the symplectic manifold",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"f conserved if {f,H} = 0",
                "lean_expression": "PoissonBracket f H = 0",
                "description": "Conserved quantity / vanishing bracket",
                "promoted_atom": "PM_Z2",
            },
            10: {
                "conventional_math": r"single DOF limit",
                "lean_expression": "FreeModule.rank = 1",
                "description": "One-degree-of-freedom system",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            11: {
                "conventional_math": r"∮ p dq = action",
                "lean_expression": "∮ p dq = S",
                "description": "Action integral over closed orbit",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
        }
