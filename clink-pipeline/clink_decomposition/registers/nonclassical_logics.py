"""
Nonclassical Logics Discipline Register
Maps CLINK primitives to concepts in various nonclassical logic systems
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class NonclassicalLogicsRegister(TemplateDisciplineRegister):
    """Nonclassical Logics - Logics that deviate from classical logic"""
    
    @classmethod
    def get_name(cls):
        return "nonclassical_logics"
    
    @classmethod
    def get_description(cls):
        return "Nonclassical Logics - Includes intuitionistic, modal, fuzzy, paraconsistent, and other non-classical systems"
    
    def to_lean_imports(self):
        return [
            "Mathlib.Logic.Basic",
            "Mathlib.Logic.Modal",
        ]
    
    def to_lean_definitions(self):
        return """
-- Nonclassical Logics definitions for CLINK decomposition

-- Modal operators
def Necessarily (p : Prop) : Prop := □ p
def Possibly (p : Prop) : Prop := ◇ p

-- Intuitionistic negation
def IntuitionisticNot (p : Prop) : Prop := p → False

-- Fuzzy logic (multi-valued)
def FuzzyAnd (a b : Float) : Float := min a b
def FuzzyOr (a b : Float) : Float := max a b
def FuzzyNot (a : Float) : Float := 1 - a

-- Paraconsistent logic
def ParaconsistentAnd (p q : Prop) : Prop := (p ∧ q) ∨ ((p ∧ ¬p) ∧ q)
def ParaconsistentOr (p q : Prop) : Prop := (p ∨ q) ∨ ((p ∧ ¬p) ∧ q)

-- Relevance logic
def RelevantImplies (p q : Prop) : Prop := (p → q) ∧ (p ∨ q)
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"□φ",
                "lean_expression": "□ φ",
                "description": "Necessarily φ (modal logic)",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"◇φ",
                "lean_expression": "◇ φ",
                "description": "Possibly φ (modal logic)",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"φ →⊳ ψ",
                "lean_expression": "φ →⊳ ψ",
                "description": "Relevant implication (relevance logic)",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(φ ∧ ¬φ)",
                "lean_expression": "¬(φ ∧ ¬φ)",
                "description": "Consistency in paraconsistent logic",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"μ(φ) ∈ [0,1]",
                "lean_expression": "μ φ ∈ Set.Icc 0 1",
                "description": "φ has fuzzy truth value between 0 and 1",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"□(φ → ψ) → (□φ → □ψ)",
                "lean_expression": "□(φ → ψ) → (□φ → □ψ)",
                "description": "Modal distribution axiom (K axiom)",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀x. □φ(x) → φ(x)",
                "lean_expression": "∀ x, □ φ x → φ x",
                "description": "Necessity implies truth for all x",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"◇(φ ∧ ψ) → (◇φ ∧ ◇ψ)",
                "lean_expression": "◇(φ ∧ ψ) → (◇ φ ∧ ◇ ψ)",
                "description": "Possibility distributes over conjunction (M axiom)",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"□φ ↔ φ ∧ μ∘δ = id",
                "lean_expression": "□ φ ↔ φ ∧ μ ∘ δ = id",
                "description": "Necessity is identity with Frobenius property (T axiom)",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃φ. φ ∧ ¬φ",
                "lean_expression": "∃ φ, φ ∧ ¬φ",
                "description": "There exists a contradiction (paraconsistent logic)",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀φ. type(φ) = Prop",
                "lean_expression": "∀ φ, type φ = Prop",
                "description": "All formulas are propositions",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"WellFounded(⊨)",
                "lean_expression": "WellFounded (· ⊨ ·)",
                "description": "Satisfaction is well-founded",
                "promoted_atom": "ZWIND",
            },
        }
