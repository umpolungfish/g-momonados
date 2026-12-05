"""
PartialDifferentialEquations Discipline Register
Maps CLINK primitives to concepts in PartialDifferentialEquations
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class PartialDifferentialEquationsRegister(TemplateDisciplineRegister):
    """PartialDifferentialEquations - PDEs: weak solutions, elliptic/parabolic/hyperbolic regularity, Sobolev spaces"""

    @classmethod
    def get_name(cls):
        return "partial_differential_equations"

    @classmethod
    def get_description(cls):
        return "PDEs: weak solutions, elliptic/parabolic/hyperbolic regularity, Sobolev spaces"

    def to_lean_imports(self):
        return ["Mathlib.Analysis.Calculus.FDeriv.Basic", "Mathlib.Analysis.InnerProductSpace.Basic"]

    def to_lean_definitions(self):
        return """
-- PDE definitions for CLINK decomposition

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

def WeakSolution (L : E → E → ℝ) (f : E) (u : E → ℝ) : Prop := sorry
def SobolevSpace (k : ℕ) (p : ℝ≥0∞) : Type := sorry
def Elliptic (L : E → E → ℝ) : Prop := sorry
def DirichletBC (u : E → ℝ) (g : E → ℝ) : Prop := sorry
def HolderRegularity (u : E → ℝ) (α : ℝ) : Prop := sorry
def MaximumPrinciple (u : E → ℝ) : Prop := sorry

"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"Lu = f in Ω",
                "lean_expression": "WeakSolution L f u",
                "description": "Weak solution of Lu = f in domain Ω",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            1: {
                "conventional_math": r"∇u ⋅ n = g on ∂Ω",
                "lean_expression": "DirichletBC u g",
                "description": "Boundary trace data on ∂Ω",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"u ↦ Lu operator direction",
                "lean_expression": "L maps u to f",
                "description": "PDE operator maps solution to source",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬C² smoothness",
                "lean_expression": "¬ Differentiable ℝ u",
                "description": "Failure of classical smoothness",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"u ∈ H¹(Ω)",
                "lean_expression": "u ∈ SobolevSpace 1 2",
                "description": "u in Sobolev space H¹",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"sup_Ω u = sup_∂Ω u",
                "lean_expression": "MaximumPrinciple u",
                "description": "Maximum principle at the boundary",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            6: {
                "conventional_math": r"u_ε ∈ C_c^∞(Ω)",
                "lean_expression": "u_ε ∈ ContDiffBump Ω",
                "description": "Test functions compactly supported in Ω",
                "promoted_atom": "HOLOBOUND",
            },
            7: {
                "conventional_math": r"{u_k} approximating sequence",
                "lean_expression": "u_k ⇀ u in H¹",
                "description": "Approximating sequence family / weak convergence",
                "promoted_atom": "ZWIND",
            },
            8: {
                "conventional_math": r"\\xi → ∞ ∧ μ∘δ = id",
                "lean_expression": "IsFrobeniusCarrier ∧ mu >>= delta = id",
                "description": "Weak-solution self-consistency: Frobenius identity on the operator solution pair",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"u = 0 boundary value",
                "lean_expression": "∀ x ∈ ∂Ω, u x = 0",
                "description": "Zero Dirichlet boundary condition",
                "promoted_atom": "PM_Z2",
            },
            10: {
                "conventional_math": r"u|_{∂Ω} = const",
                "lean_expression": "IsConstOn (boundary Ω) u c",
                "description": "Constant boundary trace",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            11: {
                "conventional_math": r"∫_Ω ∇u·∇v = ∫_Ω fv for all v",
                "lean_expression": "∫ Ω, ∇u ⋅ ∇v = ∫ Ω, f * v ∀ v",
                "description": "Energy / weak formulation integral identity",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
        }
