"""
Computability Theory Discipline Register
Maps CLINK primitives to concepts in Computability Theory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class ComputabilityTheoryRegister(TemplateDisciplineRegister):
    """Computability Theory - The study of what can be computed and the resources required"""
    
    @classmethod
    def get_name(cls):
        return "computability_theory"
    
    @classmethod
    def get_description(cls):
        return "Computability Theory - The study of computation, algorithms, and computable functions"
    
    def to_lean_imports(self):
        return [
            "Mathlib.Computability.TuringMachine",
            "Mathlib.SetTheory.Cardinal.Basic",
        ]
    
    def to_lean_definitions(self):
        return """
-- Computability Theory definitions for CLINK decomposition

def Computable {α β : Type*} (f : α → β) : Prop := 
  ∃ (M : TuringMachine), ∀ x, M x = f x

def Decidable (S : Set ℕ) : Prop := ∃ (M : TuringMachine), M.computesCharacteristic S

def SemiDecidable (S : Set ℕ) : Prop := ∃ (M : TuringMachine), M.semidecides S

def RecursivelyEnumerable (S : Set ℕ) : Prop := SemiDecidable S

def Universal (U : TuringMachine) : Prop := 
  ∀ (M : TuringMachine) (x : ℕ), ∃ y, U ⟨M, x⟩ = M x

def Halts (M : TuringMachine) (x : ℕ) : Prop := ∃ n, M haltsOn x in n steps

def TuringReducible (A B : Set ℕ) : Prop := 
  ∃ (f : ℕ → ℕ) (Computable f) (∀ x, x ∈ A ↔ f x ∈ B)
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|A| = ℵ₀",
                "lean_expression": "|A| = ℵ₀",
                "description": "Set A is countably infinite",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"A ≤ₜ B",
                "lean_expression": "A ≤ₜ B",
                "description": "A is Turing-reducible to B",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"A ≡ₜ B",
                "lean_expression": "A ≡ₜ B",
                "description": "A and B are Turing-equivalent",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"A ≰ₜ A̅",
                "lean_expression": "¬(A ≡ₜ complement A)",
                "description": "A is not Turing-equivalent to its complement",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"A is decidable",
                "lean_expression": "Decidable A",
                "description": "Set A is decidable",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"U is universal",
                "lean_expression": "Universal U",
                "description": "U is a universal Turing machine",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"|Wₙ| = ℵ₀",
                "lean_expression": "|W n| = ℵ₀",
                "description": "The nth RE set has infinite cardinality",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"A × B is computable",
                "lean_expression": "Computable (λ x => (f x, g x))",
                "description": "Pair of computable functions is computable",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"K = RE ∧ μ∘δ = id",
                "lean_expression": "K = RecursivelyEnumerable ∧ μ ∘ δ = id",
                "description": "Class K is RE and satisfies Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃x. M(x) halts ↔ M̅(x) halts",
                "lean_expression": "∃ x, Halts M x ↔ Halts M̅ x",
                "description": "There exists an input where M and its complement both halt",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀M. type(M) = TuringMachine",
                "lean_expression": "∀ M, type M = TuringMachine",
                "description": "All objects are Turing machines",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"Computation tree is well-founded",
                "lean_expression": "WellFounded (ComputationTree M)",
                "description": "All computations halt (M always halts)",
                "promoted_atom": "ZWIND",
            },
        }
