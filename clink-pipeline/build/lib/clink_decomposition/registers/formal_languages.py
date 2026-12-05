"""
FormalLanguages Discipline Register
Maps CLINK primitives to concepts in FormalLanguages
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class FormalLanguagesRegister(TemplateDisciplineRegister):
    """FormalLanguages - Formal language hierarchy, grammars, and decidability of word problems"""

    @classmethod
    def get_name(cls):
        return "formal_languages"

    @classmethod
    def get_description(cls):
        return "Formal language hierarchy, grammars, and decidability of word problems"

    def to_lean_imports(self):
        return ["Mathlib.Computability.Language", "Mathlib.Data.Set.Basic"]

    def to_lean_definitions(self):
        return """
-- Formal language definitions for CLINK decomposition

variable {α : Type*} (G : Grammar α)

def RegularLanguage (L : Language α) : Prop := sorry
def ContextFree (L : Language α) : Prop := sorry
def PumpingLemma (L : Language α) (p : ℕ) : Prop := sorry
def Derivation (G : Grammar α) (w : List α) : Prop := sorry
def Ambiguous (G : Grammar α) : Prop := sorry

"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"w ∈ L(G)",
                "lean_expression": "w ∈ Language α",
                "description": "Word w is in the language of G",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            1: {
                "conventional_math": r"S ⇒* w derivation step",
                "lean_expression": "Derivation G w",
                "description": "Derivation from start symbol",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"regular ⊂ CF ⊂ CSL",
                "lean_expression": "Regular → ContextFree",
                "description": "Language hierarchy inclusion direction",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"L₁ ≠ L₂",
                "lean_expression": "L₁ ≠ L₂",
                "description": "Distinct languages",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"L₁ ∩ L₂ closed for regular",
                "lean_expression": "Regular closure of intersection",
                "description": "Closure under intersection",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"language over maximal Σ*",
                "lean_expression": "Language α = Set (List α)",
                "description": "Universal language Σ*",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            6: {
                "conventional_math": r"ε ∈ L epsilon membership",
                "lean_expression": "[] ∈ L",
                "description": "Empty word membership",
                "promoted_atom": "HOLOBOUND",
            },
            7: {
                "conventional_math": r"{w_i} sample family",
                "lean_expression": "Finite family of words",
                "description": "Witness word family",
                "promoted_atom": "ZWIND",
            },
            8: {
                "conventional_math": r"\\xi → ∞ ∧ μ∘δ = id",
                "lean_expression": "IsFrobeniusCarrier ∧ mu >>= delta = id",
                "description": "Grammar self-consistency: Frobenius identity on the derivation closure",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"L nonregular by pumping",
                "lean_expression": "¬ RegularLanguage L",
                "description": "Non-regularity via pumping",
                "promoted_atom": "PM_Z2",
            },
            10: {
                "conventional_math": r"|Σ| = 1 unary alphabet",
                "lean_expression": "Card α = 1",
                "description": "Unary alphabet",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            11: {
                "conventional_math": r"Σ* = ∪ Σⁿ",
                "lean_expression": "⋃ n, (Σ ^ n) = univ",
                "description": "Word count by length / union of powers",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
        }
