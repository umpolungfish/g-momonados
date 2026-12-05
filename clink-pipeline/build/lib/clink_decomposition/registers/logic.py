"""
Mathematical Logic Discipline Register
Maps CLINK primitives to concepts in Mathematical Logic
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class LogicRegister(TemplateDisciplineRegister):
    """Mathematical Logic - The study of formal systems and their properties"""
    
    @classmethod
    def get_name(cls):
        return "mathematical_logic"
    
    @classmethod
    def get_description(cls):
        return "Mathematical Logic - The study of formal systems, logical connectives, and their properties"
    
    def to_lean_imports(self):
        return [
            "Mathlib.Logic.Basic",
            "Mathlib.Logic.Propositional",
        ]
    
    def to_lean_definitions(self):
        return """
-- Mathematical Logic definitions for CLINK decomposition

variable (p q r : Prop)

def And (p q : Prop) : Prop := p ∧ q
def Or (p q : Prop) : Prop := p ∨ q
def Not (p : Prop) : Prop := ¬ p
def Implies (p q : Prop) : Prop := p → q
def Iff (p q : Prop) : Prop := p ↔ q

def Forall {α : Sort*} (P : α → Prop) : Prop := ∀ x, P x
def Exists {α : Sort*} (P : α → Prop) : Prop := ∃ x, P x

def Satisfies {L : Type*} (M : Type*) (φ : L → Prop) (a : L) : Prop := φ a
def Valid {L : Type*} (φ : L → Prop) : Prop := ∀ a, φ a
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"φ ∈ L",
                "lean_expression": "φ ∈ L",
                "description": "Formula φ belongs to language L",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"⊨ φ",
                "lean_expression": "⊨ φ",
                "description": "φ is satisfiable",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"φ → ψ",
                "lean_expression": "φ → ψ",
                "description": "Implication: φ implies ψ",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(φ ↔ ψ)",
                "lean_expression": "¬(φ ↔ ψ)",
                "description": "φ and ψ are not equivalent",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"φ ∨ ¬φ",
                "lean_expression": "φ ∨ ¬φ",
                "description": "Law of excluded middle",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"⊢ φ",
                "lean_expression": "⊢ φ",
                "description": "φ is provable",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀x ∈ M. ⊨ φ[x]",
                "lean_expression": "∀ x ∈ M, ⊨ φ[x]",
                "description": "For all x in model M, φ holds",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"M ⊨ φ ∧ M ⊨ ψ",
                "lean_expression": "M ⊨ φ ∧ M ⊨ ψ",
                "description": "Model M satisfies both φ and ψ",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"(φ → ψ) → ((ψ → φ) → (φ ↔ ψ)) ∧ μ∘δ = id",
                "lean_expression": "(φ → ψ) → ((ψ → φ) → (φ ↔ ψ)) and mu >>= delta = id",
                "description": "Implication introduces equivalence with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃φ. ¬⊨ φ ∧ ¬⊨ ¬φ",
                "lean_expression": "∃ φ, ¬⊨ φ ∧ ¬⊨ ¬φ",
                "description": "There exists an independent formula",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀φ ∀ψ. type(φ) = type(ψ)",
                "lean_expression": "∀ φ ψ, type φ = type ψ",
                "description": "All formulas have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"WellFounded(⊨)",
                "lean_expression": "WellFounded (· ⊨ ·)",
                "description": "Satisfaction relation is well-founded",
                "promoted_atom": "ZWIND",
            },
        }
