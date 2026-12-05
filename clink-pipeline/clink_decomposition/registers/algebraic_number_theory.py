"""
AlgebraicNumberTheory Discipline Register
Maps CLINK primitives to concepts in AlgebraicNumberTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class AlgebraicNumberTheoryRegister(TemplateDisciplineRegister):
    """AlgebraicNumberTheory - Number fields, rings of integers, and algebraic number theory"""
    
    @classmethod
    def get_name(cls):
        return "algebraic_number_theory"
    
    @classmethod
    def get_description(cls):
        return "Number fields, rings of integers, and algebraic number theory"
    
    def to_lean_imports(self):
        return ["Mathlib.NumberTheory.NumberField.Basic", "Mathlib.RingTheory.DedekindDomain.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {K : Type*} [Field K] [NumberField K]

def IsAlgebraic (F : Type*) [Field F] (α : K) : Prop := sorry
def Norm (K L : Type*) [Field K] [Field L] [Algebra K L] (α : L) : K := sorry
def Trace (K L : Type*) [Field K] [Field L] [Algebra K L] (α : L) : K := sorry
def IsDedekindDomain (R : Type*) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"[K:ℚ] = n",
                "lean_expression": "FiniteDimensional.finrank K ℚ = n",
                "description": "Number field K has degree n over ℚ",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"𝔒_K ⊆ K",
                "lean_expression": "IntegralClosure ℤ K ⊆ K",
                "description": "Ring of integers is a subring of K",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"K ≅ L",
                "lean_expression": "K ≃ L",
                "description": "K and L are isomorphic number fields",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(α = β)",
                "lean_expression": "α != β",
                "description": "α and β are distinct algebraic numbers",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"α is algebraic",
                "lean_expression": "IsAlgebraic ℚ α",
                "description": "α is algebraic over ℚ",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"N_{K/ℚ}(α) = n",
                "lean_expression": "Norm.norm K ℚ α = n",
                "description": "Norm of α from K to ℚ is n",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀α ∈ 𝔒_K. Tr_{K/ℚ}(α) ∈ ℤ",
                "lean_expression": "forall α : IntegralClosure ℤ K, Trace.trace K ℚ α ∈ ℤ",
                "description": "Trace of all algebraic integers is in ℤ",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"K ⊗_ℚ L",
                "lean_expression": "K ⊗[ℚ] L",
                "description": "Tensor product of number fields",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"𝔒_K is Dedekind \land μ∘δ = id",
                "lean_expression": "IsDedekindDomain (IntegralClosure ℤ K) and mu >>= delta = id",
                "description": "Ring of integers is Dedekind domain with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃σ: K→K. σ² = id",
                "lean_expression": "Exists σ : K → K, σ >> σ = id",
                "description": "K has an involution automorphism",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀α,β ∈ 𝔒_K. type(α) = type(β)",
                "lean_expression": "forall α β : IntegralClosure ℤ K, type α = type β",
                "description": "All algebraic integers have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"Gal(K/ℚ) is Abelian",
                "lean_expression": "IsAbelian (Gal K ℚ)",
                "description": "Galois group is Abelian (K is class field)",
                "promoted_atom": "ZWIND",
            },
        }
