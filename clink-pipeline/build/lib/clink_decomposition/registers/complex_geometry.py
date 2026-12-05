"""
ComplexGeometry Discipline Register
Maps CLINK primitives to concepts in ComplexGeometry
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class ComplexGeometryRegister(TemplateDisciplineRegister):
    """ComplexGeometry - Complex manifolds, holomorphic functions, and Kähler geometry"""
    
    @classmethod
    def get_name(cls):
        return "complex_geometry"
    
    @classmethod
    def get_description(cls):
        return "Complex manifolds, holomorphic functions, and Kähler geometry"
    
    def to_lean_imports(self):
        return ["Mathlib.Geometry.Manifold.Complex", "Mathlib.Analysis.Complex.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y]

def ComplexDimension (X : Type*) : ℕ := sorry
def ComplexEuclideanSpace (n : ℕ) : Type* := sorry
def IsKaehler (X : Type*) : Prop := sorry
def IsStein (X : Type*) : Prop := sorry
def IsHolomorphic (f : X → ℂ) : Prop := sorry
def IsAntiholomorphic (f : X → X) : Prop := sorry
def Cohomology (X : Type*) (R : Type*) [CommRing R] : Type* := sorry
def FirstChernClass (X : Type*) : Type* := sorry
def IsCalabiYau (X : Type*) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(X) = n",
                "lean_expression": "ComplexDimension X = n",
                "description": "Complex manifold X has complex dimension n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"X ⊆ ℂ^N",
                "lean_expression": "X ⊆ ComplexEuclideanSpace N",
                "description": "X is embedded in complex Euclidean space",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"X ≃ Y",
                "lean_expression": "X ≃ Y",
                "description": "X and Y are biholomorphic",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(X is Kähler)",
                "lean_expression": "¬ IsKaehler X",
                "description": "X is not a Kähler manifold",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"X is Stein",
                "lean_expression": "IsStein X",
                "description": "X is a Stein manifold",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"Holomorphic(f)",
                "lean_expression": "IsHolomorphic f",
                "description": "f is a holomorphic function",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀X. |H^*(X,ℤ)| < ∞",
                "lean_expression": "forall X, Fintype.card (Cohomology X ℤ) < ∞",
                "description": "Cohomology groups are finite-dimensional",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"X ×_ℂ Y",
                "lean_expression": "ComplexProduct X Y",
                "description": "Complex product of manifolds",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"X is Calabi-Yau \land μ∘δ = id",
                "lean_expression": "IsCalabiYau X and mu >>= delta = id",
                "description": "X is a Calabi-Yau manifold with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃f: X→X. f is antiholomorphic",
                "lean_expression": "Exists f : X → X, IsAntiholomorphic f",
                "description": "X has an antiholomorphic involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀X,Y. type(X) = type(Y)",
                "lean_expression": "forall X Y, type X = type Y",
                "description": "All complex manifolds have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"c_1(X) = 0",
                "lean_expression": "FirstChernClass X = 0",
                "description": "First Chern class vanishes (Calabi-Yau condition)",
                "promoted_atom": "ZWIND",
            },
        }
