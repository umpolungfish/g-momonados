"""
CodingTheory Discipline Register
Maps CLINK primitives to concepts in CodingTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class CodingTheoryRegister(TemplateDisciplineRegister):
    """CodingTheory - Error-correcting codes and coding theory"""
    
    @classmethod
    def get_name(cls):
        return "coding_theory"
    
    @classmethod
    def get_description(cls):
        return "Error-correcting codes and coding theory"
    
    def to_lean_imports(self):
        return ["Mathlib.Data.Fintype.Basic", "Mathlib.Algebra.Module.LinearMap.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {F : Type*} [Field F]
variable {n k : ℕ}

def LinearCode (F : Type*) [Field F] (n : ℕ) : Type* := Submodule F (Fin n -> F)
def distance (C : LinearCode F n) : ℕ := sorry
def weight (c : LinearCode F n) : ℕ := sorry
def IsLinear (C : LinearCode F n) : Prop := sorry
def IsPerfect (C : LinearCode F n) : Prop := sorry
def IsSelfDual (C : LinearCode F n) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|C| = q^n",
                "lean_expression": "Fintype.card C = q ^ n",
                "description": "Code C has q^n codewords",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"C \subseteq F^n",
                "lean_expression": "C ⊆ F^n",
                "description": "C is a subset of F^n",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"C \cong D",
                "lean_expression": "C ∼ D",
                "description": "C and D are equivalent codes",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(C = D)",
                "lean_expression": "C != D",
                "description": "C and D are distinct codes",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"C is linear",
                "lean_expression": "IsLinear C",
                "description": "C is a linear code",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"d(C) = k",
                "lean_expression": "distance C = k",
                "description": "Minimum distance of C is k",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall c \in C. |c| < \infty",
                "lean_expression": "forall c : C, weight c < infinity",
                "description": "All codewords have finite weight",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"C ⊕ D",
                "lean_expression": "C ⊕ D",
                "description": "Direct sum of codes",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"C is perfect \land \mu\circ\δ = id",
                "lean_expression": "IsPerfect C and mu >>= delta = id",
                "description": "C is a perfect code with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: C→C. f^2 = id",
                "lean_expression": "Exists f : C -> C, f >> f = id",
                "description": "C has an involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall c,d \in C. type(c) = type(d)",
                "lean_expression": "forall c d : C, type c = type d",
                "description": "All codewords have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"C is self-dual",
                "lean_expression": "IsSelfDual C",
                "description": "C is a self-dual code",
                "promoted_atom": "ZWIND",
            },
        }
