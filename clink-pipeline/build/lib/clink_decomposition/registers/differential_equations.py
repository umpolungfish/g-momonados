"""
DifferentialEquations Discipline Register
Maps CLINK primitives to concepts in DifferentialEquations
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class DifferentialEquationsRegister(TemplateDisciplineRegister):
    """DifferentialEquations - Ordinary and partial differential equations"""
    
    @classmethod
    def get_name(cls):
        return "differential_equations"
    
    @classmethod
    def get_description(cls):
        return "Ordinary and partial differential equations"
    
    def to_lean_imports(self):
        return ["Mathlib.Analysis.Calculus.ODE.Basic", "Mathlib.Analysis.Calculus.Deriv.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {α : Type*} [NormedAddCommGroup α] [NormedSpace ℝ α]

def IsLipschitz (f : ℝ → α) : Prop := sorry
def IsWellPosed (f : ℝ → α → α) : Prop := sorry
def odeSolution (f : ℝ → α → α) (y0 : α) : ℝ → α := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"order(n) = k",
                "lean_expression": "order n = k",
                "description": "Differential equation has order k",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"u \in C^k",
                "lean_expression": "u ∈ C^k",
                "description": "Solution u is k-times continuously differentiable",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"y' = f(t,y)",
                "lean_expression": "deriv y t = f t (y t)",
                "description": "First-order ODE",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(y1 = y2)",
                "lean_expression": "y1 != y2",
                "description": "y1 and y2 are distinct solutions",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"f is Lipschitz",
                "lean_expression": "IsLipschitz f",
                "description": "f is Lipschitz continuous",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"∫ f(t) dt = F(t) + C",
                "lean_expression": "integral t, f t = F t + C",
                "description": "Antiderivative of f is F + C",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall t \in [a,b]. |y(t)| < \infty",
                "lean_expression": "forall t in Set.Icc a b, norm (y t) < infinity",
                "description": "Solution is bounded on [a,b]",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"y'' + y = 0",
                "lean_expression": "deriv (deriv y) + y = 0",
                "description": "Simple harmonic oscillator equation",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"∃! y: y' = f(t,y) \land \mu\circ\delta = id",
                "lean_expression": "ExistsUnique y, deriv y = fun t => f t (y t) and mu >>= delta = id",
                "description": "Unique solution with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists L: X\to X. L^2 = I",
                "lean_expression": "Exists L : X -> X, L * L = LinearMap.id",
                "description": "X admits a symmetric operator",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall y1,y2. type(y1) = type(y2)",
                "lean_expression": "forall y1 y2, type y1 = type y2",
                "description": "All solutions have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"Equation is well-posed",
                "lean_expression": "IsWellPosed",
                "description": "The differential equation is well-posed",
                "promoted_atom": "ZWIND",
            },
        }
