"""
ControlTheory Discipline Register
Maps CLINK primitives to concepts in ControlTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class ControlTheoryRegister(TemplateDisciplineRegister):
    """ControlTheory - Dynamical control systems: controllability, observability, stability, optimal control"""

    @classmethod
    def get_name(cls):
        return "control_theory"

    @classmethod
    def get_description(cls):
        return "Dynamical control systems: controllability, observability, stability, optimal control"

    def to_lean_imports(self):
        return ["Mathlib.Analysis.Matrix", "Mathlib.LinearAlgebra.Eigenspace.Basic"]

    def to_lean_definitions(self):
        return """
-- Control theory definitions for CLINK decomposition

variable {X U Y : Type*}

def ControlSystem (A : X → X) (B : U → X) : Prop := sorry
def Controllable (A B : Type) : Prop := sorry
def Observable (A : X → X) (C : X → Y) : Prop := sorry
def Stabilizable (A : X → X) (K : X → U) : Prop := sorry
def Cost (J : X → U → ℝ) : Prop := sorry
def FeedbackLaw (K : X → U) : Prop := sorry

"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"ẋ = Ax + Bu, y = Cx",
                "lean_expression": "ControlSystem A B ∧ Observable A C",
                "description": "State-space control system with output",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            1: {
                "conventional_math": r"u(t) input over [t₀,t₁]",
                "lean_expression": "u : ℝ → U",
                "description": "Control input over the driving interval",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"K: state → input flow",
                "lean_expression": "FeedbackLaw K",
                "description": "Feedback law directing the state flow",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"	systems not equivalent",
                "lean_expression": "‹Sys P› ≄ ‹Sys Q›",
                "description": "Non-equivalent controlled systems",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"(A,B,C) triple",
                "lean_expression": "A × B × C system triple",
                "description": "Joint state-input-output formulation",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"min J over sup horizon",
                "lean_expression": "IsMinOn J (univ × univ)",
                "description": "Optimal cost over horizon",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            6: {
                "conventional_math": r"x₀ reachable",
                "lean_expression": "x₀ ∈ ReachableSet (A, B)",
                "description": "Initial state in the reachable set",
                "promoted_atom": "HOLOBOUND",
            },
            7: {
                "conventional_math": r"𝒰 admissible controls",
                "lean_expression": "U_adm ⊆ (ℝ → U)",
                "description": "Family of admissible control functions",
                "promoted_atom": "ZWIND",
            },
            8: {
                "conventional_math": r"\\xi → ∞ ∧ μ∘δ = id",
                "lean_expression": "IsFrobeniusCarrier ∧ mu >>= delta = id",
                "description": "Closed-loop self-consistency: Frobenius identity on the feedback loop",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"Re(λ(A−BK)) < 0 stability",
                "lean_expression": "∀ i, (A - B * K).eigenvalues[i].re < 0",
                "description": "Closed-loop Hurwitz stability",
                "promoted_atom": "PM_Z2",
            },
            10: {
                "conventional_math": r"dim 𝒰 = 1",
                "lean_expression": "Module.rank U = 1",
                "description": "Single input channel",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            11: {
                "conventional_math": r"∫₀^∞ (xᵀQx + uᵀRu) dt",
                "lean_expression": "∫ t in 0..∞, (xᵀ Q x + uᵀ R u)",
                "description": "Quadratic LQR cost integral",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
        }
