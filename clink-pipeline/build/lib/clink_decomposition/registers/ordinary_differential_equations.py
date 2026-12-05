"""
OrdinaryDifferentialEquations Discipline Register
Maps CLINK primitives to concepts in OrdinaryDifferentialEquations
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class OrdinaryDifferentialEquationsRegister(TemplateDisciplineRegister):
    """OrdinaryDifferentialEquations - ODEs: existence, uniqueness, stability, and solution flows"""

    @classmethod
    def get_name(cls):
        return "ordinary_differential_equations"

    @classmethod
    def get_description(cls):
        return "ODEs: existence, uniqueness, stability, and solution flows"

    def to_lean_imports(self):
        return ["Mathlib.Analysis.ODE.Gronwall", "Mathlib.Analysis.Calculus.FDeriv.Basic"]

    def to_lean_definitions(self):
        return """
-- ODE definitions for CLINK decomposition

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

def ODESolution (f : E → E) (u₀ : E) (u : ℝ → E) : Prop :=
  HasFDerivWithinAt u (fun _ => f) Ici 0 ∧ u 0 = u₀
def ExistenceInterval (f : E → E) (u₀ : E) : Prop := sorry
def UniquenessFlow (f : E → E) : Prop := sorry
def Equilibrium (f : E → E) (x : E) : Prop := f x = 0
def LyapunovStable (f : E → E) (x : E) : Prop := sorry
def FlowMap (f : E → E) : ℝ → E → E := sorry

"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"u' = f(t, u), u(t₀) = u₀",
                "lean_expression": "ODESolution f u₀ u",
                "description": "Initial value problem with solution u",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            1: {
                "conventional_math": r"∂u/∂t on [a,b]",
                "lean_expression": "HasFDerivWithinAt u f Ici a",
                "description": "Derivative of flow on time interval",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"u(t) → u∞",
                "lean_expression": "Tendsto u atTop (nhds u∞)",
                "description": "Asymptotic direction of the solution",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"u ≠ v for distinct ICs",
                "lean_expression": "u₀ ≠ v₀ → u ≠ v",
                "description": "Distinct initial conditions give distinct flows",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"[a,b] ⊂ ℝ, u: [a,b] → E",
                "lean_expression": "u : Set.Icc a b → E",
                "description": "Solution defined on closed interval",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"|u(t)| ≤ M on supremum",
                "lean_expression": "BoundOn supₜ ‖u t‖ M",
                "description": "Supremum bound on the trajectory",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            6: {
                "conventional_math": r"u₀ ∈ U",
                "lean_expression": "u₀ ∈ U",
                "description": "Initial state in basin U",
                "promoted_atom": "HOLOBOUND",
            },
            7: {
                "conventional_math": r"𝔽(u) flow family",
                "lean_expression": "FlowMap f family",
                "description": "Flow family through states",
                "promoted_atom": "ZWIND",
            },
            8: {
                "conventional_math": r"\\xi → ∞ ∧ μ∘δ = id",
                "lean_expression": "IsFrobeniusCarrier ∧ mu >>= delta = id",
                "description": "Flow self-consistency: Frobenius identity on the solution flow",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"f(t₀) = 0 equilibrium",
                "lean_expression": "Equilibrium f x",
                "description": "Equilibrium point of the vector field",
                "promoted_atom": "PM_Z2",
            },
            10: {
                "conventional_math": r"u ≡ u* constant",
                "lean_expression": "∀ t, u t = u*",
                "description": "Constant solution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            11: {
                "conventional_math": r"∮ u' dt = u(b) − u(a)",
                "lean_expression": "∫ t in a..b, f t = u b - u a",
                "description": "Integral form of the fundamental theorem over the solution",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
        }
