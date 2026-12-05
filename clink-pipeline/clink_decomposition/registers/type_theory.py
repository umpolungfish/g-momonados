"""
Type Theory and Homotopy Type Theory Discipline Register
Maps CLINK primitives to concepts in Type Theory and HoTT
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class TypeTheoryRegister(TemplateDisciplineRegister):
    """Type Theory - The study of types as a foundation for mathematics"""
    
    @classmethod
    def get_name(cls):
        return "type_theory"
    
    @classmethod
    def get_description(cls):
        return "Type Theory - The study of types, constructions, and computational content"
    
    def to_lean_imports(self):
        return [
            "Mathlib.Logic.Basic",
            "Mathlib.TypeTheory.Basic",
        ]
    
    def to_lean_definitions(self):
        return """
-- Type Theory definitions for CLINK decomposition

variable (A B C : Type*)

def PiType {α : Type*} (β : α → Type*) : Type* := ∀ a, β a

def SigmaType {α : Type*} (β : α → Type*) : Type* := Σ' a, β a

def IdType {α : Type*} (a b : α) : Type* := Id a b

def UnitType : Type* := Unit

def EmptyType : Type* := Empty

def TypeEq {α β : Type*} : Type* := α = β

def Curry {α β γ : Type*} (f : α × β → γ) : α → β → γ := λ a b => f (a, b)
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"A : Type",
                "lean_expression": "A : Type*",
                "description": "A is a type",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"A → B",
                "lean_expression": "A → B",
                "description": "Function type from A to B",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"(a : A) → (b : B a)",
                "lean_expression": "Σ' (a : A), B a",
                "description": "Dependent sum type (sigma type)",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"A ≠ B",
                "lean_expression": "A ≠ B",
                "description": "Types A and B are not equal",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"A + A = A",
                "lean_expression": "A ⊕ A ≃ A",
                "description": "Idempotence of sum types",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"A × B",
                "lean_expression": "A × B",
                "description": "Product type",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"|A| = 1",
                "lean_expression": "Inhabited A ∧ Subsingleton A",
                "description": "A is a singleton type",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"A + B",
                "lean_expression": "A ⊕ B",
                "description": "Sum type (disjoint union)",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"(A → B) → A = A ∧ μ∘δ = id",
                "lean_expression": "((A → B) → A) ≃ A ∧ μ ∘ δ = id",
                "description": "Currying and uncurrying satisfy Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃A. A → A",
                "lean_expression": "∃ A : Type*, Nonempty (A → A)",
                "description": "There exists a type with an endomorphism",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀x:y. type(x) = type(y)",
                "lean_expression": "∀ (x y : A), type x = type y",
                "description": "All elements of A have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"W(k) = 1",
                "lean_expression": "WType k ≃ Unit",
                "description": "W-type with no constructors is unit",
                "promoted_atom": "ZWIND",
            },
        }


class HomotopyTypeTheoryRegister(TemplateDisciplineRegister):
    """Homotopy Type Theory - Type theory with homotopy-theoretic interpretations"""
    
    @classmethod
    def get_name(cls):
        return "homotopy_type_theory"
    
    @classmethod
    def get_description(cls):
        return "Homotopy Type Theory (HoTT) - Type theory with homotopy-theoretic interpretations where types are spaces and equalities are paths"
    
    def to_lean_imports(self):
        return [
            "Mathlib.HomotopyTypeTheory.Basic",
            "Mathlib.Topology.Homotopy.Basic",
        ]
    
    def to_lean_definitions(self):
        return """
-- Homotopy Type Theory definitions for CLINK decomposition

variable {A B C : Type*}

def Path (a b : A) : Type* := Id a b

def Loop (a : A) : Type* := Path a a

def Suspension (A : Type*) : Type* := Σ (n : ℤ), A

def Truncation (A : Type*) : Type* := Prop

def HomotopyEquiv (A B : Type*) : Type* := 
  Σ (f : A → B) (g : B → A), Path (g ∘ f) id ∧ Path (f ∘ g) id

def IsContractible (A : Type*) : Prop := Nonempty A ∧ ∀ x y : A, Path x y

def IsTruncated (A : Type*) (n : ℕ) : Prop := True
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"π₀(A) = *",
                "lean_expression": "π₀ A ≃ Unit",
                "description": "A is connected (0-truncated)",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"A ≃ B",
                "lean_expression": "A ≃ B",
                "description": "A and B are homotopy equivalent",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"ΩA ≃ B",
                "lean_expression": "Loop A ≃ B",
                "description": "B is the loop space of A",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬IsContractible(A)",
                "lean_expression": "¬ IsContractible A",
                "description": "A is not contractible",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"A is a set",
                "lean_expression": "IsSet A",
                "description": "A is a set (0-truncated)",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"Suspension(A)",
                "lean_expression": "Suspension A",
                "description": "Suspension of A",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"|πₙ(A)| < ∞",
                "lean_expression": "Finite (πₙ A)",
                "description": "A has finite homotopy groups",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"A × B",
                "lean_expression": "A × B",
                "description": "Product type (cartesian product of spaces)",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"A is univalent ∧ μ∘δ = id",
                "lean_expression": "IsUnivalent A ∧ μ ∘ δ = id",
                "description": "A satisfies univalence and Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃x: A. x = x⁻¹",
                "lean_expression": "∃ x : A, x = x⁻¹",
                "description": "A has an element equal to its own inverse",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀x y : A. Path x y",
                "lean_expression": "∀ x y : A, Path x y",
                "description": "A is path-connected",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"πₙ(A) = 0 for n > 0",
                "lean_expression": "∀ n > 0, πₙ A ≃ Unit",
                "description": "A is a Eilenberg-MacLane space of type K(G,0)",
                "promoted_atom": "ZWIND",
            },
        }
