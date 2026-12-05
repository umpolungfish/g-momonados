"""
HomologicalAlgebra Discipline Register
Maps CLINK primitives to concepts in HomologicalAlgebra
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class HomologicalAlgebraRegister(TemplateDisciplineRegister):
    """HomologicalAlgebra - Homology, cohomology, and derived functors"""
    
    @classmethod
    def get_name(cls):
        return "homological_algebra"
    
    @classmethod
    def get_description(cls):
        return "Homology, cohomology, and derived functors"
    
    def to_lean_imports(self):
        return ["Mathlib.Homology.Basic", "Mathlib.CategoryTheory.Homology"]
    
    def to_lean_definitions(self):
        return """
variable {C : Type*} [Category C]

def Homology (C : Type*) [Category C] (n : ℕ) : C := sorry
def IsChainMap (f : C → C) : Prop := sorry
def IsExact (C : Type*) [Category C] : Prop := sorry
def IsProjectiveResolution (C : Type*) [Category C] : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"H_n(C) = 0",
                "lean_expression": "Homology C n = 0",
                "description": "The n-th homology of complex C is trivial",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"C' \subseteq C",
                "lean_expression": "C' \subseteq C",
                "description": "C' is a subcomplex of C",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"C ≅ D",
                "lean_expression": "C \equiv D",
                "description": "C and D are chain homotopic",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(C = D)",
                "lean_expression": "C != D",
                "description": "Complexes C and D are distinct",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"f is chain map",
                "lean_expression": "IsChainMap f",
                "description": "f is a chain map",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"H_n(f): H_n(C)→H_n(D)",
                "lean_expression": "Homology.map f n",
                "description": "Induced map on homology",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall n. dim(H_n(C)) < \infty",
                "lean_expression": "forall n, FiniteDimensional (Homology C n)",
                "description": "All homology groups have finite dimension",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"C ⊕ D",
                "lean_expression": "C ⊕ D",
                "description": "Direct sum of chain complexes",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"C is exact \land \mu\circ\delta = id",
                "lean_expression": "IsExact C and mu >>= delta = id",
                "description": "C is an exact complex with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: C→C. f^2 = id",
                "lean_expression": "Exists f : C -> C, f >> f = id",
                "description": "C has an involution chain map",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall C,D. type(H_n(C)) = type(H_n(D))",
                "lean_expression": "forall C D, type (Homology C n) = type (Homology D n)",
                "description": "All homology groups have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"C is projective resolution",
                "lean_expression": "IsProjectiveResolution C",
                "description": "C is a projective resolution",
                "promoted_atom": "ZWIND",
            },
        }
