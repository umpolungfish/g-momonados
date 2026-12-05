"""
MatroidTheory Discipline Register
Maps CLINK primitives to concepts in MatroidTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class MatroidTheoryRegister(TemplateDisciplineRegister):
    """MatroidTheory - Matroids, independence, circuits, and combinatorial structures"""
    
    @classmethod
    def get_name(cls):
        return "matroid_theory"
    
    @classmethod
    def get_description(cls):
        return "Matroids, independence, circuits, and combinatorial structures"
    
    def to_lean_imports(self):
        return ["Mathlib.Combinatorics.Matroid.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {E : Type*} [Fintype E] (M N : Matroid E)
variable (I J : Set E)

def IsUniform (M : Matroid E) : Prop := sorry
def Dual (M : Matroid E) : Matroid E := sorry
def DirectSum (M N : Matroid E) : Matroid (E ⊕ E) := sorry
def IsRepresentable (M : Matroid E) : Prop := sorry
def IsGraphic (M : Matroid E) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"r(M) = n",
                "lean_expression": "Matroid.rank M = n",
                "description": "Matroid M has rank n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"I ⊆ E",
                "lean_expression": "I ⊆ Matroid.groundSet M",
                "description": "I is a subset of the ground set",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"M ≅ N",
                "lean_expression": "M ≃ N",
                "description": "M and N are isomorphic matroids",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(I is independent)",
                "lean_expression": "¬ Matroid.Independent M I",
                "description": "I is not an independent set",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"M is uniform",
                "lean_expression": "Matroid.IsUniform M",
                "description": "M is a uniform matroid",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"M* is dual",
                "lean_expression": "Matroid.Dual M",
                "description": "Dual matroid of M",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀I ∈ 𝒜(M). |I| ≤ r(M)",
                "lean_expression": "forall I ∈ Matroid.independentSets M, Fintype.card I ≤ Matroid.rank M",
                "description": "All independent sets have size at most rank",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"M ⊕ N",
                "lean_expression": "Matroid.DirectSum M N",
                "description": "Direct sum of matroids",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"M is representable \land μ∘δ = id",
                "lean_expression": "Matroid.IsRepresentable M and mu >>= delta = id",
                "description": "M is representable over a field with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃f: M→M. f^2 = id",
                "lean_expression": "Exists f : M → M, f >> f = id",
                "description": "M has a matroid involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀M,N. type(M) = type(N)",
                "lean_expression": "forall M N, type M = type N",
                "description": "All matroids have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"M is graphic",
                "lean_expression": "Matroid.IsGraphic M",
                "description": "M is a graphic matroid",
                "promoted_atom": "ZWIND",
            },
        }
