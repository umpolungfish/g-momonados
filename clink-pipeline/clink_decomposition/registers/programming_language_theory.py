"""
ProgrammingLanguageTheory Discipline Register
Maps CLINK primitives to concepts in ProgrammingLanguageTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class ProgrammingLanguageTheoryRegister(TemplateDisciplineRegister):
    """ProgrammingLanguageTheory - Type systems, operational semantics, and program logics"""

    @classmethod
    def get_name(cls):
        return "programming_language_theory"

    @classmethod
    def get_description(cls):
        return "Type systems, operational semantics, and program logics"

    def to_lean_imports(self):
        return ["Mathlib.Data.Set.Basic", "Mathlib.Logic.Basic"]

    def to_lean_definitions(self):
        return """
-- Programming language theory definitions for CLINK decomposition

variable {Γ : Type} {A B : Type}

def TypeConstructor (A : Type) : Type := sorry
def TypingJudgment (Γ : Type) (A : Type) : Prop := sorry
def Progress (t : Term) : Prop := sorry
def Preservation (Γ : Context) (t : Term) (A : Type) : Prop := sorry
def SmallStep (t u : Term) : Prop := sorry
def Denotation (t : Term) : Type := sorry

"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"Γ ⊢ t : A",
                "lean_expression": "TypingJudgment Γ A",
                "description": "Typing judgment",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            1: {
                "conventional_math": r"λ x : A. t introduction",
                "lean_expression": "Lambda introductions",
                "description": "Intro rule binds variable of type A",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"t → u small-step",
                "lean_expression": "SmallStep t u",
                "description": "Operational step direction",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"t ≄ u non-equivalent terms",
                "lean_expression": "Denotation t ≠ Denotation u",
                "description": "Terms with different denotations",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"A × B / A + B constructors",
                "lean_expression": "Prod A B / Sum A B",
                "description": "Product / sum type constructors",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"unit type termination",
                "lean_expression": "Unit termination bound",
                "description": "Termination bound at the unit type",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            6: {
                "conventional_math": r"x ∈ Γ variable membership",
                "lean_expression": "x ∈ Γ",
                "description": "Variable in context",
                "promoted_atom": "HOLOBOUND",
            },
            7: {
                "conventional_math": r"{t_i} well-typed family",
                "lean_expression": "WellTypedFamily Γ",
                "description": "Well-typed term family",
                "promoted_atom": "ZWIND",
            },
            8: {
                "conventional_math": r"\\xi → ∞ ∧ μ∘δ = id",
                "lean_expression": "IsFrobeniusCarrier ∧ mu >>= delta = id",
                "description": "Type-system self-consistency: Frobenius identity on the typing judgment closure",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"t stuck (no rule applies)",
                "lean_expression": "¬∃ u, SmallStep t u ∧ ¬IsValue t",
                "description": "Stuck term / no reduction",
                "promoted_atom": "PM_Z2",
            },
            10: {
                "conventional_math": r"|Γ| = 1 empty context plus one",
                "lean_expression": "Card Γ = 1",
                "description": "Singleton context",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            11: {
                "conventional_math": r"⟦t⟧ semantic sum-colimit",
                "lean_expression": "Denotation as colimit",
                "description": "Denotational colimit semantics",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
        }
