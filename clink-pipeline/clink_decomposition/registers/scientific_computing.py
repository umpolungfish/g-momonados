"""
ScientificComputing Discipline Register
Maps CLINK primitives to concepts in ScientificComputing
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class ScientificComputingRegister(TemplateDisciplineRegister):
    """ScientificComputing - Numerical methods: discretization error, iterative solvers, floating-point analysis"""

    @classmethod
    def get_name(cls):
        return "scientific_computing"

    @classmethod
    def get_description(cls):
        return "Numerical methods: discretization error, iterative solvers, floating-point analysis"

    def to_lean_imports(self):
        return ["Mathlib.Analysis.SpecialFunctions.ExpLower", "Mathlib.Data.Complex.Basic"]

    def to_lean_definitions(self):
        return """
-- Scientific computing definitions for CLINK decomposition

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

def DiscretizationError (u_exact u_num : ℝ → V) (h : ℝ) : Prop := sorry
def ConvergenceRate (e : ℕ → ℝ) (p : ℝ) : Prop := ∃ C, ∀ k, e k ≤ C * (1 / (k + 1)) ^ p
def Iteration (f : V → V) : ℕ → V → V := sorry
def MachineEpsilon : ℝ :=sorry
def StabilityCondition (h : ℝ) : Prop := sorry

"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"u_h ≈ u solution",
                "lean_expression": "DiscretizationError u_exact u_num h",
                "description": "Discrete solution approximating exact solution",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            1: {
                "conventional_math": r"∂/∂x ≈ (Δ_h) stencil",
                "lean_expression": "Discretize ∂ h",
                "description": "Stencil approximation of the derivative",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"residual r_h = b − A x_h",
                "lean_expression": "r_h = b - A x_h",
                "description": "Residual direction of the solver",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"a_h not equal a exact",
                "lean_expression": "a_h ≠ a",
                "description": "Discrete coefficient mismatch",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"grid refinement pair",
                "lean_expression": "RefineGrid h h/2 pairing",
                "description": "Paired grid levels",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"‖e_h‖ → 0 convergence",
                "lean_expression": "Tendsto (fun k => ‖e k‖) atTop (nhds 0)",
                "description": "Supremum error tending to zero",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            6: {
                "conventional_math": r"x_O ∈ grid",
                "lean_expression": "x_0 ∈ Grid h",
                "description": "Point in the discretization grid",
                "promoted_atom": "HOLOBOUND",
            },
            7: {
                "conventional_math": r"{u_h^k} iterate family",
                "lean_expression": "Iteration f chain",
                "description": "Iterate family of the solver",
                "promoted_atom": "ZWIND",
            },
            8: {
                "conventional_math": r"\\xi → ∞ ∧ μ∘δ = id",
                "lean_expression": "IsFrobeniusCarrier ∧ mu >>= delta = id",
                "description": "Roundoff self-consistency: Frobenius identity on the numerical scheme closure",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"e_h = u − u_h error",
                "lean_expression": "e_h = u - u_h",
                "description": "Discretization error",
                "promoted_atom": "PM_Z2",
            },
            10: {
                "conventional_math": r"p = order accuracy 1",
                "lean_expression": "ConvergenceRate e 1",
                "description": "First-order accurate scheme",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            11: {
                "conventional_math": r"CFL: ∑ conditions",
                "lean_expression": "StabilityCondition h",
                "description": "CFL / stability condition sum",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
        }
