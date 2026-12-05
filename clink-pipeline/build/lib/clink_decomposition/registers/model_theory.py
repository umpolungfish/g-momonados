"""
Model Theory Discipline Register
Maps CLINK primitives to concepts in Model Theory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class ModelTheoryRegister(TemplateDisciplineRegister):
    """Model Theory - The study of mathematical structures and their relationship to formal languages"""
    
    @classmethod
    def get_name(cls):
        return "model_theory"
    
    @classmethod
    def get_description(cls):
        return "Model Theory - The study of mathematical structures (models) and their relationship to formal languages"
    
    def to_lean_imports(self):
        return [
            "Mathlib.ModelTheory.Basic",
            "Mathlib.Logic.Basic",
        ]
    
    def to_lean_definitions(self):
        return """
-- Model Theory definitions for CLINK decomposition

structure Language where
  symbols : Set String
  arities : String → ℕ

structure Structure (L : Language) where
  domain : Type*
  interpretation : String → (domain → ... → domain)

variable {L : Language} {M : Structure L}
variable (φ : Formula L) (a : Assignment M)

def Assignment (M : Structure L) : Type* := M.domain → Prop

def Satisfies (M : Structure L) (φ : Formula L) : Prop := True

def ElementaryEmbedding {M N : Structure L} (f : M.domain → N.domain) : Prop := True

def ModelComplete (T : Theory L) : Prop := True
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|M| = κ",
                "lean_expression": "|M.domain| = κ",
                "description": "Model M has cardinality κ",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"M ≺ N",
                "lean_expression": "M ≺ N",
                "description": "M is an elementary substructure of N",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"M ≡ N",
                "lean_expression": "M ≡ N",
                "description": "M and N are elementarily equivalent",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(M ≅ N)",
                "lean_expression": "¬(M ≅ N)",
                "description": "M and N are not isomorphic",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"M ⊨ φ ∨ M ⊨ ¬φ",
                "lean_expression": "M ⊨ φ ∨ M ⊨ ¬φ",
                "description": "Model M decides φ",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"Th(M) ≫ T",
                "lean_expression": "Th M ⊇ T",
                "description": "Theory of M extends T",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀a ∈ M. φ(a)",
                "lean_expression": "∀ a ∈ M.domain, φ a",
                "description": "φ holds for all elements of M",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"∪ᵢ Mᵢ = M",
                "lean_expression": "⋃ i, Mᵢ = M",
                "description": "M is the union of elementary chain",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"Th(M) = Th(M) ∧ μ∘δ = id",
                "lean_expression": "Th M = Th M ∧ μ ∘ δ = id",
                "description": "Theory of M is Frobenius-closed",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃f: M→M. f is automorphism",
                "lean_expression": "∃ f : M.domain → M.domain, IsAutomorphism f",
                "description": "M has a nontrivial automorphism",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀M ∈ K. L(M) = L",
                "lean_expression": "∀ M ∈ K, L M = L",
                "description": "All models in class K have the same language",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"K is stable",
                "lean_expression": "IsStable K",
                "description": "Class K is stable (no order property)",
                "promoted_atom": "ZWIND",
            },
        }
