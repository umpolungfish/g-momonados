#!/usr/bin/env python3
"""
Batch 6 Discipline Generator

Generates 6 more discipline register files to reach 48/60+ (80% complete).
Focus: Geometry & Topology continuation
"""

import os


def format_promoted_atom(pa):
    """Format promoted atom value for Python code"""
    if pa is None:
        return "None"
    return f'"{pa}"'


def generate_discipline_file(discipline_name, display_name, description, lean_imports, lean_definitions, primitive_mappings):
    """
    Generate a discipline register file.
    """
    
    # Build the primitive mappings string
    mappings_str = ""
    for idx, mapping in primitive_mappings.items():
        cm = mapping['conventional_math']
        le = mapping['lean_expression']
        desc = mapping['description']
        pa = mapping.get('promoted_atom', None)
        
        mappings_str += f'''            {idx}: {{
                "conventional_math": r"{cm}",
                "lean_expression": "{le}",
                "description": "{desc}",
                "promoted_atom": {format_promoted_atom(pa)},
            }},
'''
    
    content = f'''"""
{display_name} Discipline Register
Maps CLINK primitives to concepts in {display_name}
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class {display_name.replace(" ", "").replace("-", "_")}Register(TemplateDisciplineRegister):
    """{display_name} - {description}"""
    
    @classmethod
    def get_name(cls):
        return "{discipline_name}"
    
    @classmethod
    def get_description(cls):
        return "{description}"
    
    def to_lean_imports(self):
        return {lean_imports}
    
    def to_lean_definitions(self):
        return """
{lean_definitions}
"""
    
    def get_primitive_mappings(self):
        return {{
{mappings_str}        }}
'''
    
    return content


# Mappings for Batch 6 disciplines
GEOMETRIC_TOPOLOGY_MAPPINGS = {
    0: {
        "conventional_math": r"χ(M) = k",
        "lean_expression": "EulerCharacteristic M = k",
        "description": "Euler characteristic of manifold M is k",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"S^1 ⊆ M",
        "lean_expression": "Circle ⊆ M",
        "description": "M contains an embedded circle",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"M ≃ N",
        "lean_expression": "M ≃ₜ N",
        "description": "M and N are homeomorphic",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"¬(M is orientable)",
        "lean_expression": "¬ Orientable M",
        "description": "M is non-orientable",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"M is triangulable",
        "lean_expression": "IsTriangulable M",
        "description": "M admits a triangulation",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"link(k) = L",
        "lean_expression": "Link k M = L",
        "description": "Link of knot k in M is L",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"∀M. |H_*(M)| < ∞",
        "lean_expression": "forall M, Fintype.card (HomologyGroup * M) < ∞",
        "description": "All homology groups are finite",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"M # N",
        "lean_expression": "ConnectedSum M N",
        "description": "Connected sum of M and N",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"M is a manifold \land μ∘δ = id",
        "lean_expression": "IsManifold M and mu >>= delta = id",
        "description": "M is a topological manifold with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"∃f: M→M. f is involution",
        "lean_expression": "Exists f : M → M, f >> f = id",
        "description": "M has an involution homeomorphism",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"∀M,N. type(M) = type(N)",
        "lean_expression": "forall M N, type M = type N",
        "description": "All manifolds have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"Poincaré conjecture holds for M",
        "lean_expression": "PoincareConjecture M",
        "description": "Every simply connected closed 3-manifold is homeomorphic to S^3",
        "promoted_atom": "ZWIND",
    },
}


RIEMANNIAN_GEOMETRY_MAPPINGS = {
    0: {
        "conventional_math": r"dim(M) = n",
        "lean_expression": "FiniteDimensional.finrank (ModelWithCorners.TangentSpace I M) = n",
        "description": "Riemannian manifold M has dimension n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"g ∈ Sym^2(T*M)",
        "lean_expression": "g ∈ SymmetricTensor 2 (TangentSpace I M)",
        "description": "g is a symmetric 2-tensor (metric)",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"(M,g) ≃ (N,h)",
        "lean_expression": "(M,g) ≃ᵢ (N,h)",
        "description": "M with metric g is isometric to N with metric h",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"¬(g = h)",
        "lean_expression": "g != h",
        "description": "Metrics g and h are distinct",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"g is positive definite",
        "lean_expression": "IsPositiveDefinite g",
        "description": "Metric g is positive definite",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"Ric(g) = 0",
        "lean_expression": "RicciTensor g = 0",
        "description": "Ricci tensor is zero (Ricci-flat)",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"∀p ∈ M. |Sec(p)| < ∞",
        "lean_expression": "forall p : M, |SectionalCurvature g p| < ∞",
        "description": "Sectional curvature is bounded",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"M × N with product metric",
        "lean_expression": "ProductMetric M N g h",
        "description": "Product manifold with product metric",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"(M,g) is complete \land μ∘δ = id",
        "lean_expression": "IsComplete (M,g) and mu >>= delta = id",
        "description": "Riemannian manifold is geodesically complete with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"∃φ: M→M. φ*g = g",
        "lean_expression": "Exists φ : M → M, φ › g = g",
        "description": "M has an isometry that preserves the metric",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"∀M,N. type(M) = type(N)",
        "lean_expression": "forall M N, type M = type N",
        "description": "All Riemannian manifolds have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"(M,g) has constant curvature",
        "lean_expression": "HasConstantCurvature (M,g)",
        "description": "M is a space form (constant sectional curvature)",
        "promoted_atom": "ZWIND",
    },
}


ALGEBRAIC_GEOMETRY_MAPPINGS = {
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


COMPLEX_GEOMETRY_MAPPINGS = {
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


SYMPLECTIC_GEOMETRY_MAPPINGS = {
    0: {
        "conventional_math": r"dim(M) = 2n",
        "lean_expression": "FiniteDimensional.finrank (ModelWithCorners.TangentSpace I M) = 2 * n",
        "description": "Symplectic manifold M has dimension 2n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"ω ∈ Λ^2(T*M)",
        "lean_expression": "ω ∈ AlternatingTensor 2 (TangentSpace I M)",
        "description": "ω is a 2-form",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"(M,ω) ≃ (N,η)",
        "lean_expression": "(M,ω) ≃ₛ (N,η)",
        "description": "M with symplectic form ω is symplectomorphic to N with form η",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"¬(ω is exact)",
        "lean_expression": "¬ IsExact ω",
        "description": "Symplectic form is not exact",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"ω is closed",
        "lean_expression": "IsClosed ω",
        "description": "ω is a closed 2-form",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"dω = 0",
        "lean_expression": "ExteriorDeriv ω = 0",
        "description": "Exterior derivative of ω is zero",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"∀p ∈ M. ω_p ≠ 0",
        "lean_expression": "forall p : M, ω p != 0",
        "description": "Symplectic form is non-degenerate",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"M × N with product symplectic form",
        "lean_expression": "ProductSymplecticForm M N ω η",
        "description": "Product of symplectic manifolds",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"(M,ω) is Hamiltonian \land μ∘δ = id",
        "lean_expression": "IsHamiltonian (M,ω) and mu >>= delta = id",
        "description": "Symplectic manifold is Hamiltonian with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"∃φ: M→M. φ*ω = ω",
        "lean_expression": "Exists φ : M → M, φ › ω = ω",
        "description": "M has a symplectomorphism",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"∀M,N. type(M) = type(N)",
        "lean_expression": "forall M N, type M = type N",
        "description": "All symplectic manifolds have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"[ω] ∈ H^2(M,ℝ)",
        "lean_expression": "[ω] ∈ DeRhamCohomology 2 M ℝ",
        "description": "Symplectic form defines a cohomology class",
        "promoted_atom": "ZWIND",
    },
}


DISCRETE_GEOMETRY_MAPPINGS = {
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



def main():
    """Generate batch 6 of discipline register files"""
    
    output_dir = "/home/mrnob0dy666/imsgct/G-mOMonadOS/clink-pipeline/clink_decomposition/registers"
    
    disciplines = [
        {
            "file": "geometric_topology.py",
            "name": "geometric_topology",
            "display": "GeometricTopology",
            "description": "Manifolds, knots, links, and their embeddings",
            "imports": '["Mathlib.Topology.Manifold.Basic", "Mathlib.Topology.Instances.Real"]',
            "definitions": """variable {M N : Type*} [TopologicalSpace M] [TopologicalSpace N]

def EulerCharacteristic (M : Type*) [TopologicalSpace M] : ℤ := sorry
def Link (k : M) (M : Type*) [TopologicalSpace M] : Type* := sorry
def IsTriangulable (M : Type*) [TopologicalSpace M] : Prop := sorry
def ConnectedSum (M N : Type*) [TopologicalSpace M] [TopologicalSpace N] : Type* := sorry
def HomotopyGroup (n : ℕ) (M : Type*) [TopologicalSpace M] : Type* := sorry
def HomologyGroup (n : ℕ) (M : Type*) [TopologicalSpace M] : Type* := sorry
def PoincareConjecture (M : Type*) [TopologicalSpace M] : Prop := sorry
""",
            "mappings": GEOMETRIC_TOPOLOGY_MAPPINGS,
        },
        {
            "file": "riemannian_geometry.py",
            "name": "riemannian_geometry",
            "display": "RiemannianGeometry",
            "description": "Metrics, curvature, geodesics, and Riemannian manifolds",
            "imports": '["Mathlib.Geometry.Manifold.Basic", "Mathlib.Analysis.InnerProductSpace.Basic"]',
            "definitions": """variable {M : Type*} [TopologicalSpace M] [ChartedSpace (ModelWithCorners Self ℝ) ℝ M]
variable (g h : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ)

def IsPositiveDefinite (g : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ) : Prop := sorry
def RicciTensor (g : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ) : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ := sorry
def SectionalCurvature (g : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ) (p : M) : ℝ := sorry
def IsComplete (M : Type*) [TopologicalSpace M] : Prop := sorry
def ProductMetric (M N : Type*) (g : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ) (h : TensorProduct (TangentSpace I N) (TangentSpace I N) →ₗ[ℝ] ℝ) : TensorProduct (TangentSpace I (M × N)) (TangentSpace I (M × N)) →ₗ[ℝ] ℝ := sorry
def HasConstantCurvature (M : Type*) (g : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ) : Prop := sorry
""",
            "mappings": RIEMANNIAN_GEOMETRY_MAPPINGS,
        },
        {
            "file": "algebraic_geometry.py",
            "name": "algebraic_geometry",
            "display": "AlgebraicGeometry",
            "description": "Algebraic varieties, schemes, and polynomial equations",
            "imports": '["Mathlib.AlgebraicGeometry.Basic", "Mathlib.RingTheory.Polynomial.Basic"]',
            "definitions": """variable {X Y : Type*}

def KrullDimension (X : Type*) : ℕ := sorry
def CoordinateRing (X : Type*) : Type* := sorry
def IsAffine (X : Type*) : Prop := sorry
def IsMorphism (f : X → Y) : Prop := sorry
def IsProjective (X : Type*) : Prop := sorry
def IsNonSingular (X : Type*) : Prop := sorry
def ComplexProduct (X Y : Type*) : Type* := sorry
""",
            "mappings": ALGEBRAIC_GEOMETRY_MAPPINGS,
        },
        {
            "file": "complex_geometry.py",
            "name": "complex_geometry",
            "display": "ComplexGeometry",
            "description": "Complex manifolds, holomorphic functions, and Kähler geometry",
            "imports": '["Mathlib.Geometry.Manifold.Complex", "Mathlib.Analysis.Complex.Basic"]',
            "definitions": """variable {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y]

def ComplexDimension (X : Type*) : ℕ := sorry
def ComplexEuclideanSpace (n : ℕ) : Type* := sorry
def IsKaehler (X : Type*) : Prop := sorry
def IsStein (X : Type*) : Prop := sorry
def IsHolomorphic (f : X → ℂ) : Prop := sorry
def IsAntiholomorphic (f : X → X) : Prop := sorry
def Cohomology (X : Type*) (R : Type*) [CommRing R] : Type* := sorry
def FirstChernClass (X : Type*) : Type* := sorry
def IsCalabiYau (X : Type*) : Prop := sorry
""",
            "mappings": COMPLEX_GEOMETRY_MAPPINGS,
        },
        {
            "file": "symplectic_geometry.py",
            "name": "symplectic_geometry",
            "display": "SymplecticGeometry",
            "description": "Symplectic manifolds, Hamiltonian systems, and Poisson geometry",
            "imports": '["Mathlib.Geometry.Manifold.Basic", "Mathlib.LinearAlgebra.ExteriorTensor"]',
            "definitions": """variable {M : Type*} [TopologicalSpace M]
variable (ω η : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ)

def IsClosed (ω : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ) : Prop := sorry
def ExteriorDeriv (ω : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ) : AlternatingTensor (Fin 3) (TangentSpace I M) →ₗ[ℝ] ℝ := sorry
def IsExact (ω : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ) : Prop := sorry
def ProductSymplecticForm (M N : Type*) (ω : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ) (η : AlternatingTensor (Fin 2) (TangentSpace I N) →ₗ[ℝ] ℝ) : AlternatingTensor (Fin 2) (TangentSpace I (M × N)) →ₗ[ℝ] ℝ := sorry
def IsHamiltonian (M : Type*) (ω : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ) : Prop := sorry
def DeRhamCohomology (n : ℕ) (M : Type*) (R : Type*) [CommRing R] : Type* := sorry
""",
            "mappings": SYMPLECTIC_GEOMETRY_MAPPINGS,
        },
        {
            "file": "discrete_geometry.py",
            "name": "discrete_geometry",
            "display": "DiscreteGeometry",
            "description": "Polytopes, polyhedra, and discrete geometric structures",
            "imports": '["Mathlib.Combinatorics.Polytope.Basic", "Mathlib.LinearAlgebra.Euclidean"]',
            "definitions": """variable {V : Type*} [Fintype V]
variable (P Q : Set (EuclideanSpace ℝ (Fin V)))

def Volume (P : Set (EuclideanSpace ℝ (Fin V))) : ℝ := sorry
def Faces (P : Set (EuclideanSpace ℝ (Fin V))) : Set (Set (EuclideanSpace ℝ (Fin V))) := sorry
def IsConvex (P : Set (EuclideanSpace ℝ (Fin V))) : Prop := sorry
def IsSimplex (P : Set (EuclideanSpace ℝ (Fin V))) : Prop := sorry
def PolytopeConnectedSum (P Q : Set (EuclideanSpace ℝ (Fin V))) : Set (EuclideanSpace ℝ (Fin V)) := sorry
def IsLatticePolytope (P : Set (EuclideanSpace ℝ (Fin V))) : Prop := sorry
def IsRegularPolytope (P : Set (EuclideanSpace ℝ (Fin V))) : Prop := sorry
""",
            "mappings": DISCRETE_GEOMETRY_MAPPINGS,
        },
    ]
    
    for disc in disciplines:
        content = generate_discipline_file(
            disc["name"],
            disc["display"],
            disc["description"],
            disc["imports"],
            disc["definitions"],
            disc["mappings"]
        )
        
        filepath = os.path.join(output_dir, disc["file"])
        with open(filepath, 'w') as f:
            f.write(content)
        
        print(f"✅ Generated: {filepath}")
    
    print(f"\n✅ Generated {len(disciplines)} new discipline files")
    print(f"📊 Total disciplines now: 48")


if __name__ == "__main__":
    main()
