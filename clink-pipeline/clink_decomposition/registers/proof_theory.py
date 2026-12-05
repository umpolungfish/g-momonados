"""
Proof Theory Discipline Register
Maps CLINK primitives to concepts in Proof Theory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class ProofTheoryRegister(TemplateDisciplineRegister):
    """Proof Theory - The study of formal proofs and proof systems"""
    
    @classmethod
    def get_name(cls):
        return "proof_theory"
    
    @classmethod
    def get_description(cls):
        return "Proof Theory - The study of formal proofs, derivations, and proof systems"
    
    def to_lean_imports(self):
        return [
            "Mathlib.Logic.Basic",
            "Mathlib.Tactic.Basic",
        ]
    
    def to_lean_definitions(self):
        return """
-- Proof Theory definitions for CLINK decomposition

structure ProofSystem where
  axioms : Set Prop
  rules : Set (Prop → Prop)

inductive Derivation : Prop → Type
  | axiom : (h : p ∈ axioms) → Derivation p
  | rule : (r : p → q) → (d : Derivation p) → Derivation q

def ProofLength {p : Prop} (d : Derivation p) : ℕ
  | Derivation.axiom _ => 1
  | Derivation.rule _ d' => 1 + ProofLength d'

def Provable (T : ProofSystem) (p : Prop) : Prop := ∃ d : Derivation p, True

def Consistent (T : ProofSystem) : Prop := ∀ p, ¬(Provable T p ∧ Provable T ¬p)

def Complete (T : ProofSystem) (Σ : Set Prop) : Prop := 
  ∀ p ∈ Σ, (⊨ p → Provable T p)
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|Γ| = ω",
                "lean_expression": "|Γ| = ℵ₀",
                "description": "Context Γ has countably infinite size",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"Γ ⊢ Δ",
                "lean_expression": "Γ ⊢ Δ",
                "description": "Sequent: from Γ derive Δ",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"Γ ⊢ A → Γ, A ⊢ B",
                "lean_expression": "Γ ⊢ A → (Γ ∪ {A}) ⊢ B",
                "description": "Implication introduction rule",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(Γ ⊢ ⊥)",
                "lean_expression": "¬(Γ ⊢ False)",
                "description": "Γ is consistent",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"Γ ⊢ A ∨ ¬A",
                "lean_expression": "Γ ⊢ A ∨ ¬A",
                "description": "Γ is classical",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"⊢ Γ",
                "lean_expression": "⊢ Γ",
                "description": "Γ is derivable",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀A ∈ Γ. |A| < |Γ|",
                "lean_expression": "∀ A ∈ Γ, |A| < |Γ|",
                "description": "Each formula in Γ is smaller than Γ itself",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"Γ ⊢ A ∧ Δ ⊢ B",
                "lean_expression": "Γ ⊢ A ∧ Δ ⊢ B",
                "description": "Multiple sequents hold simultaneously",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"(Γ ⊢ A) ⊢ (Γ ⊢ B) ∧ μ∘δ = id",
                "lean_expression": "(Γ ⊢ A) → (Γ ⊢ B) ∧ μ ∘ δ = id",
                "description": "Proof composition is Frobenius-closed",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃σ. σ: Γ→Γ is involution",
                "lean_expression": "∃ σ : Γ → Γ, σ ∘ σ = id",
                "description": "There exists a proof substitution that is its own inverse",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀A ∈ Γ. type(A) = Prop",
                "lean_expression": "∀ A ∈ Γ, type A = Prop",
                "description": "All formulas in Γ are propositions",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"Proof tree is well-founded",
                "lean_expression": "WellFounded (ProofTree Γ)",
                "description": "All proof derivations are finite and well-founded",
                "promoted_atom": "ZWIND",
            },
        }
