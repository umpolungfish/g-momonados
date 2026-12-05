"""
AlgebraicGeometry Discipline Register
Maps CLINK primitives to concepts in AlgebraicGeometry
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class AlgebraicGeometryRegister(TemplateDisciplineRegister):
    """AlgebraicGeometry - Algebraic varieties, schemes, and polynomial equations"""
    
    @classmethod
    def get_name(cls):
        return "algebraic_geometry"
    
    @classmethod
    def get_description(cls):
        return "Algebraic varieties, schemes, and polynomial equations"
    
    def to_lean_imports(self):
        return ["Mathlib.AlgebraicGeometry.Basic", "Mathlib.RingTheory.Polynomial.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {X Y : Type*}

def KrullDimension (X : Type*) : ℕ := sorry
def CoordinateRing (X : Type*) : Type* := sorry
def IsAffine (X : Type*) : Prop := sorry
def IsMorphism (f : X → Y) : Prop := sorry
def IsProjective (X : Type*) : Prop := sorry
def IsNonSingular (X : Type*) : Prop := sorry
def ComplexProduct (X Y : Type*) : Type* := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(X) = n",
                "lean_expression": "KrullDimension X = n",
                "description": "Algebraic variety X has dimension n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"X ⊆ Y",
                "lean_expression": "X ⊆ Y",
                "description": "X is a subvariety of Y",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"X ≅ Y",
                "lean_expression": "X ≅ Y",
                "description": "X and Y are isomorphic algebraic varieties",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(X = Y)",
                "lean_expression": "X != Y",
                "description": "X and Y are distinct varieties",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"X is affine",
                "lean_expression": "IsAffine X",
                "description": "X is an affine variety",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"f: X→Y is morphism",
                "lean_expression": "IsMorphism f",
                "description": "f is a morphism of algebraic varieties",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀X. |k[X]| < ∞",
                "lean_expression": "forall X, Fintype.card (CoordinateRing X) < ∞",
                "description": "Coordinate ring is finitely generated",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"X × Y",
                "lean_expression": "X × Y",
                "description": "Product of algebraic varieties",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"X is projective \land μ∘δ = id",
                "lean_expression": "IsProjective X and mu >>= delta = id",
                "description": "X is a projective variety with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃φ: X→X. φ^2 = id",
                "lean_expression": "Exists φ : X → X, φ >> φ = id",
                "description": "X has an involution automorphism",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀X,Y. type(X) = type(Y)",
                "lean_expression": "forall X Y, type X = type Y",
                "description": "All algebraic varieties have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"X is non-singular",
                "lean_expression": "IsNonSingular X",
                "description": "X is a smooth algebraic variety",
                "promoted_atom": "ZWIND",
            },
        }
