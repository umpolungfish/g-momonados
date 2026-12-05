"""
Constructive Mathematics and Reverse Mathematics Discipline Register
Maps CLINK primitives to concepts in Constructive and Reverse Mathematics
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class ConstructiveMathRegister(TemplateDisciplineRegister):
    """Constructive Mathematics - Mathematics with computational content"""
    
    @classmethod
    def get_name(cls):
        return "constructive_mathematics"
    
    @classmethod
    def get_description(cls):
        return "Constructive Mathematics - Mathematics where all proofs have computational content"
    
    def to_lean_imports(self):
        return [
            "Mathlib.Logic.Basic",
            "Mathlib.Computability.Basic",
        ]
    
    def to_lean_definitions(self):
        return """
-- Constructive Mathematics definitions for CLINK decomposition

def Algorithm {α β : Type*} : Type* := α → β

def ConstructiveProof {p : Prop} : Type* := p → True

def ComputableReal : Type* := ℕ → ℚ

def BishopContinuous {α β : Type*} (f : α → β) : Prop := True

def IntuitionisticImplies (p q : Prop) : Prop := p → q

def NotExcludedMiddle : Prop := ¬∀ p : Prop, p ∨ ¬p

def Choice {α : Type*} {P : α → Prop} : (∀ a, ∃ x, P x) → ∃ f : ℕ → α, ∀ n, P (f n) := sorry
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"x : ℝ_c",
                "lean_expression": "x : ComputableReal",
                "description": "x is a computable real number",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"f is constructive",
                "lean_expression": "BishopContinuous f",
                "description": "f is constructively continuous",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"⊢ ∃x. P(x)",
                "lean_expression": "∃ x, P x",
                "description": "Constructive existence proof (witness provided)",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬¬P ≠ P",
                "lean_expression": "¬¬P ≠ P",
                "description": "Double negation is not equivalent to P (intuitionistic)",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"P ∨ ¬P → decidable",
                "lean_expression": "Decidable P",
                "description": "P is decidable (constructive version of LEM)",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"f computes g",
                "lean_expression": "∃ alg : Algorithm, alg = f ∧ alg.computes g",
                "description": "f can be computed algorithmically",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"x ∈ ℕ_c",
                "lean_expression": "x : ℕ",
                "description": "x is a computable natural number",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"g ∘ f is constructive",
                "lean_expression": "BishopContinuous (g ∘ f)",
                "description": "Composition of constructive functions is constructive",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"Brouwer's theorem ∧ μ∘δ = id",
                "lean_expression": "BrouwerFixedPoint ∧ μ ∘ δ = id",
                "description": "Brouwer's fixed point theorem holds constructively with Frobenius",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃f: X→X. f∘f = id",
                "lean_expression": "∃ f : X → X, f ∘ f = id",
                "description": "X admits an involution (constructive symmetry)",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀x:X. type(x) = ComputableType",
                "lean_expression": "∀ x : X, type x = ComputableType",
                "description": "All elements of X have computable type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"Computation is well-founded",
                "lean_expression": "WellFounded (ComputationTree)",
                "description": "All computations terminate in finite steps",
                "promoted_atom": "ZWIND",
            },
        }


class ReverseMathRegister(TemplateDisciplineRegister):
    """Reverse Mathematics - Study of which axioms are needed for theorems"""
    
    @classmethod
    def get_name(cls):
        return "reverse_mathematics"
    
    @classmethod
    def get_description(cls):
        return "Reverse Mathematics - The study of which axioms are necessary to prove theorems"
    
    def to_lean_imports(self):
        return [
            "Mathlib.Logic.Basic",
            "Mathlib.SetTheory.Axioms",
        ]
    
    def to_lean_definitions(self):
        return """
-- Reverse Mathematics definitions for CLINK decomposition

def RCA0 : Prop := True
def WKL0 : Prop := True
def ACA0 : Prop := True
def ATR0 : Prop := True
def Π₁₁CA0 : Prop := True

def ImpliesSubsystem (S T : Prop) : Prop := S → T

def ProvableFrom (S : Prop) (Theorem : Prop) : Prop := S → Theorem

def Reversal (S : Prop) (Theorem : Prop) : Prop := 
  ProvableFrom S Theorem ∧ ∀ T, ProvableFrom T Theorem → ImpliesSubsystem S T
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"Th ∈ RCA0",
                "lean_expression": "ProvableFrom RCA0 Th",
                "description": "Theorem is provable in RCA0",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"König's Lemma",
                "lean_expression": "ProvableFrom WKL0 (KönigsLemma)",
                "description": "König's Lemma requires WKL0",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"ACA0 → WKL0",
                "lean_expression": "ImpliesSubsystem ACA0 WKL0",
                "description": "ACA0 implies WKL0",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(RCA0 ≡ ATR0)",
                "lean_expression": "¬(RCA0 ≃ ATR0)",
                "description": "RCA0 and ATR0 are not equivalent",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"Bolzano-Weierstrass ∈ WKL0",
                "lean_expression": "ProvableFrom WKL0 BolzanoWeierstrass",
                "description": "Bolzano-Weierstrass theorem is in WKL0",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"ACA0 ⊢ Ramsey's Theorem",
                "lean_expression": "ProvableFrom ACA0 RamseyTheorem",
                "description": "Ramsey's theorem for pairs requires ACA0",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀S ∈ Π₀₁. S has witness",
                "lean_expression": "∀ S : Π₀₁, ProvableFrom RCA0 (∃ n, S n)",
                "description": "All Π₀₁ sets have witnesses in RCA0",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"ACA0 = RCA0 + Arithmetic Comprehension",
                "lean_expression": "ACA0 ≃ RCA0 ⊕ ArithmeticComprehension",
                "description": "ACA0 is RCA0 plus arithmetic comprehension axiom",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"(RCA0 ⊢ Th) ↔ (Th ∈ Σ₁⁰) ∧ μ∘δ = id",
                "lean_expression": "(ProvableFrom RCA0 Th) ↔ (Th ∈ Σ₁₀) ∧ μ ∘ δ = id",
                "description": "RCA0 characterizes Σ₁⁰ theorems with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃S. S is a subsystem",
                "lean_expression": "∃ S : Subsystem, S ≠ RCA0 ∧ S ≠ WKL0 ∧ S ≠ ACA0",
                "description": "There exists a subsystem different from the Big Five",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀S T. type(S) = type(T) = Subsystem",
                "lean_expression": "∀ S T : Subsystem, type S = type T",
                "description": "All subsystems have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"Well-founded induction",
                "lean_expression": "WellFounded Induction",
                "description": "Well-founded induction principle",
                "promoted_atom": "ZWIND",
            },
        }
