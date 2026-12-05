"""
DiscreteGeometry Discipline Register
Maps CLINK primitives to concepts in DiscreteGeometry
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class DiscreteGeometryRegister(TemplateDisciplineRegister):
    """DiscreteGeometry - Polytopes, polyhedra, and discrete geometric structures"""
    
    @classmethod
    def get_name(cls):
        return "discrete_geometry"
    
    @classmethod
    def get_description(cls):
        return "Polytopes, polyhedra, and discrete geometric structures"
    
    def to_lean_imports(self):
        return ["Mathlib.Combinatorics.Polytope.Basic", "Mathlib.LinearAlgebra.Euclidean"]
    
    def to_lean_definitions(self):
        return """
variable {V : Type*} [Fintype V]
variable (P Q : Set (EuclideanSpace ℝ (Fin V)))

def Volume (P : Set (EuclideanSpace ℝ (Fin V))) : ℝ := sorry
def Faces (P : Set (EuclideanSpace ℝ (Fin V))) : Set (Set (EuclideanSpace ℝ (Fin V))) := sorry
def IsConvex (P : Set (EuclideanSpace ℝ (Fin V))) : Prop := sorry
def IsSimplex (P : Set (EuclideanSpace ℝ (Fin V))) : Prop := sorry
def PolytopeConnectedSum (P Q : Set (EuclideanSpace ℝ (Fin V))) : Set (EuclideanSpace ℝ (Fin V)) := sorry
def IsLatticePolytope (P : Set (EuclideanSpace ℝ (Fin V))) : Prop := sorry
def IsRegularPolytope (P : Set (EuclideanSpace ℝ (Fin V))) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|V| = n",
                "lean_expression": "Fintype.card V = n",
                "description": "Vertex set V has cardinality n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"P ⊆ ℝ^d",
                "lean_expression": "P ⊆ EuclideanSpace ℝ d",
                "description": "Polytope P is embedded in d-dimensional Euclidean space",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"P ≅ Q",
                "lean_expression": "P ≅ Q",
                "description": "P and Q are combinatorially equivalent",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(P is convex)",
                "lean_expression": "¬ IsConvex P",
                "description": "P is non-convex",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"P is a simplex",
                "lean_expression": "IsSimplex P",
                "description": "P is a simplex",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"vol(P) = k",
                "lean_expression": "Volume P = k",
                "description": "Volume of P is k",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀P. |F(P)| < ∞",
                "lean_expression": "forall P, Fintype.card (Faces P) < ∞",
                "description": "All polytopes have finitely many faces",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"P # Q",
                "lean_expression": "PolytopeConnectedSum P Q",
                "description": "Connected sum of polytopes",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"P is a lattice polytope \land μ∘δ = id",
                "lean_expression": "IsLatticePolytope P and mu >>= delta = id",
                "description": "P is a lattice polytope with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃σ: P→P. σ^2 = id",
                "lean_expression": "Exists σ : P → P, σ >> σ = id",
                "description": "P has a symmetry involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀P,Q. type(P) = type(Q)",
                "lean_expression": "forall P Q, type P = type Q",
                "description": "All polytopes have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"P is regular",
                "lean_expression": "IsRegularPolytope P",
                "description": "P is a regular polytope",
                "promoted_atom": "ZWIND",
            },
        }
