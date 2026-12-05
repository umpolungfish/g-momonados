"""
Algorithms Discipline Register
Maps CLINK primitives to concepts in Algorithms
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class AlgorithmsRegister(TemplateDisciplineRegister):
    """Algorithms - Algorithms, complexity, and computational procedures"""
    
    @classmethod
    def get_name(cls):
        return "algorithms"
    
    @classmethod
    def get_description(cls):
        return "Algorithms, complexity, and computational procedures"
    
    def to_lean_imports(self):
        return ["Mathlib.Data.Nat.Basic", "Mathlib.Algebra.Function.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {α β : Type*}

def TimeComplexity (A : α -> β) : ℕ -> ℕ := sorry
def IsCorrect (A : α -> β) (P : α -> β -> Prop) : Prop := sorry
def Terminates (A : α -> β) : Prop := sorry
def IsOptimal (A : α -> β) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"T(n) = O(f(n))",
                "lean_expression": "TimeComplexity n = O (f n)",
                "description": "Algorithm has time complexity O(f(n))",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"A \subseteq B",
                "lean_expression": "A ⊆ B",
                "description": "A is a subalgorithm of B",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"A ≡ B",
                "lean_expression": "A ∼ B",
                "description": "A and B are equivalent algorithms",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(A = B)",
                "lean_expression": "A != B",
                "description": "A and B are distinct algorithms",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"A is correct",
                "lean_expression": "IsCorrect A",
                "description": "Algorithm A is correct",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"A(x) = y",
                "lean_expression": "A x = y",
                "description": "Algorithm A on input x produces output y",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall x. |A(x)| < \infty",
                "lean_expression": "forall x, |A x| < infinity",
                "description": "Algorithm A produces finite outputs",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"A; B",
                "lean_expression": "A >> B",
                "description": "Sequential composition of A and B",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"A terminates \land \mu\circ\δ = id",
                "lean_expression": "Terminates A and mu >>= delta = id",
                "description": "Algorithm A terminates with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: A→A. f^2 = id",
                "lean_expression": "Exists f : A -> A, f >> f = id",
                "description": "A has an involution transformation",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall A,B. type(A) = type(B)",
                "lean_expression": "forall A B, type A = type B",
                "description": "All algorithms have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"A is optimal",
                "lean_expression": "IsOptimal A",
                "description": "Algorithm A is optimal",
                "promoted_atom": "ZWIND",
            },
        }
