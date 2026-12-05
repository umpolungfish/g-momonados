"""
Optimization Discipline Register
Maps CLINK primitives to concepts in Optimization
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class OptimizationRegister(TemplateDisciplineRegister):
    """Optimization - Mathematical optimization and optimization theory"""
    
    @classmethod
    def get_name(cls):
        return "optimization"
    
    @classmethod
    def get_description(cls):
        return "Mathematical optimization and optimization theory"
    
    def to_lean_imports(self):
        return ["Mathlib.Analysis.Convex.Basic", "Mathlib.Analysis.Convex.Function"]
    
    def to_lean_definitions(self):
        return """
variable {α : Type*} [InnerProductSpace α ℝ]

def Convex (f : α -> ℝ) : Prop := sorry
def Minimize (f : α -> ℝ) : α := sorry
def grad (f : α -> ℝ) (x : α) : α := sorry
def IsGlobalMinimum (x : α) (f : α -> ℝ) : Prop := sorry
def IsConvexProblem (f : α -> ℝ) (S : Set α) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"min f(x)",
                "lean_expression": "Minimize f",
                "description": "Minimize function f",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"x* \in S",
                "lean_expression": "x* ∈ S",
                "description": "Optimal solution x* is in feasible set S",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"f \cong g",
                "lean_expression": "f ∼ g",
                "description": "f and g are equivalent objectives",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(x = y)",
                "lean_expression": "x != y",
                "description": "x and y are distinct solutions",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"f is convex",
                "lean_expression": "Convex f",
                "description": "f is a convex function",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"\nabla f(x) = 0",
                "lean_expression": "grad f x = 0",
                "description": "Gradient of f at x is zero",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall x \in S. |f(x)| < \infty",
                "lean_expression": "forall x in S, |f x| < infinity",
                "description": "Objective is bounded on feasible set",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"S × T",
                "lean_expression": "S × T",
                "description": "Product of constraint sets",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"x* is global minimum \land \mu\circ\δ = id",
                "lean_expression": "IsGlobalMinimum x* and mu >>= delta = id",
                "description": "x* is a global minimum with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: S→S. f^2 = id",
                "lean_expression": "Exists f : S -> S, f >> f = id",
                "description": "Feasible set has an involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall x,y \in S. type(x) = type(y)",
                "lean_expression": "forall x y in S, type x = type y",
                "description": "All feasible points have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"Problem is convex",
                "lean_expression": "IsConvexProblem",
                "description": "The optimization problem is convex",
                "promoted_atom": "ZWIND",
            },
        }
