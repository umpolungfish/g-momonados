"""
ComplexityTheory Discipline Register
Maps CLINK primitives to concepts in ComplexityTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class ComplexityTheoryRegister(TemplateDisciplineRegister):
    """ComplexityTheory - Computational complexity, P vs NP, and complexity classes"""
    
    @classmethod
    def get_name(cls):
        return "complexity_theory"
    
    @classmethod
    def get_description(cls):
        return "Computational complexity, P vs NP, and complexity classes"
    
    def to_lean_imports(self):
        return ["Mathlib.Computability.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {L M : Set {x : ℕ // x < 2}}
variable (T : ℕ → ℕ)

def P : Set (Set {x : ℕ // x < 2}) := sorry
def NP : Set (Set {x : ℕ // x < 2}) := sorry
def TimeComplexity (T : ℕ → ℕ) (x : ℕ) : ℕ := sorry
def BitLength (x : ℕ) : ℕ := sorry
def IsNPComplete (L : Set {x : ℕ // x < 2}) : Prop := sorry
def IsUndecidable (L : Set {x : ℕ // x < 2}) : Prop := sorry
def PolynomialReduction (L M : Set {x : ℕ // x < 2}) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"L = P",
                "lean_expression": "P = NP",
                "description": "P equals NP (the million dollar question)",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"P ⊆ NP",
                "lean_expression": "P ⊆ NP",
                "description": "P is a subset of NP",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"L ≡ L'",
                "lean_expression": "L ≤ᵖ L' ∧ L' ≤ᵖ L",
                "description": "L and L' are polynomial-time equivalent",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(L = L')",
                "lean_expression": "L != L'",
                "description": "L and L' are distinct languages",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"L ∈ P",
                "lean_expression": "L ∈ P",
                "description": "L is in P",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"T(x) = O(p(|x|))",
                "lean_expression": "TimeComplexity T x = O (p (BitLength x))",
                "description": "T runs in time O(p(|x|))",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀L ∈ P. |x| < ∞",
                "lean_expression": "forall L ∈ P, forall x ∈ L, BitLength x < ∞",
                "description": "All strings in polynomial-time languages are finite",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"L ⊕ M",
                "lean_expression": "L ⊕ M",
                "description": "Disjoint union of languages",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"L is NP-complete \land μ∘δ = id",
                "lean_expression": "IsNPComplete L and mu >>= delta = id",
                "description": "L is NP-complete with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃L: L ≤ᵖ L̅",
                "lean_expression": "Exists L, L ≤ᵖ Complement L",
                "description": "There exists a language reducible to its complement",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀L,M. type(L) = type(M)",
                "lean_expression": "forall L M, type L = type M",
                "description": "All languages have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"L is undecidable",
                "lean_expression": "IsUndecidable L",
                "description": "L is an undecidable language",
                "promoted_atom": "ZWIND",
            },
        }
