"""
CommutativeAlgebra Discipline Register
Maps CLINK primitives to concepts in CommutativeAlgebra
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class CommutativeAlgebraRegister(TemplateDisciplineRegister):
    """CommutativeAlgebra - Commutative rings, ideals, and modules"""
    
    @classmethod
    def get_name(cls):
        return "commutative_algebra"
    
    @classmethod
    def get_description(cls):
        return "Commutative rings, ideals, and modules"
    
    def to_lean_imports(self):
        return ["Mathlib.RingTheory.Basic", "Mathlib.RingTheory.Ideal.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {R : Type*} [CommRing R]

def KrullDim (R : Type*) [CommRing R] : WithTop ℕ := sorry
def IsNoetherian (R : Type*) [CommRing R] : Prop := sorry
def IsIntegralDomain (R : Type*) [Ring R] : Prop := sorry
def IsLocalRing (R : Type*) [CommRing R] : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(R) = n",
                "lean_expression": "KrullDim R = n",
                "description": "Ring R has Krull dimension n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"I \subseteq J",
                "lean_expression": "I \subseteq J",
                "description": "I is a subideal of J",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"R/I \cong S",
                "lean_expression": "R / I \equiv S",
                "description": "R modulo I is isomorphic to S",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(I = J)",
                "lean_expression": "I != J",
                "description": "Ideals I and J are distinct",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"R is Noetherian",
                "lean_expression": "IsNoetherian R",
                "description": "R is a Noetherian ring",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"I + J",
                "lean_expression": "I + J",
                "description": "Sum of ideals I and J",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall I \subseteq R. I is finitely generated",
                "lean_expression": "forall I : Ideal R, Finite I",
                "description": "All ideals of R are finitely generated",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"I ∩ J",
                "lean_expression": "I ∩ J",
                "description": "Intersection of ideals I and J",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"R is integral domain \land \mu\circ\delta = id",
                "lean_expression": "IsIntegralDomain R and mu >>= delta = id",
                "description": "R is an integral domain with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: R→R. f^2 = id",
                "lean_expression": "Exists f : R -> R, f >> f = id",
                "description": "R has an involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall a,b \in R. type(a) = type(b)",
                "lean_expression": "forall a b : R, type a = type b",
                "description": "All elements of R have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"R is local ring",
                "lean_expression": "IsLocalRing R",
                "description": "R is a local ring",
                "promoted_atom": "ZWIND",
            },
        }
