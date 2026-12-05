"""
SymplecticGeometry Discipline Register
Maps CLINK primitives to concepts in SymplecticGeometry
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class SymplecticGeometryRegister(TemplateDisciplineRegister):
    """SymplecticGeometry - Symplectic manifolds, Hamiltonian systems, and Poisson geometry"""
    
    @classmethod
    def get_name(cls):
        return "symplectic_geometry"
    
    @classmethod
    def get_description(cls):
        return "Symplectic manifolds, Hamiltonian systems, and Poisson geometry"
    
    def to_lean_imports(self):
        return ["Mathlib.Geometry.Manifold.Basic", "Mathlib.LinearAlgebra.ExteriorTensor"]
    
    def to_lean_definitions(self):
        return """
variable {M : Type*} [TopologicalSpace M]
variable (ω η : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ)

def IsClosed (ω : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ) : Prop := sorry
def ExteriorDeriv (ω : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ) : AlternatingTensor (Fin 3) (TangentSpace I M) →ₗ[ℝ] ℝ := sorry
def IsExact (ω : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ) : Prop := sorry
def ProductSymplecticForm (M N : Type*) (ω : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ) (η : AlternatingTensor (Fin 2) (TangentSpace I N) →ₗ[ℝ] ℝ) : AlternatingTensor (Fin 2) (TangentSpace I (M × N)) →ₗ[ℝ] ℝ := sorry
def IsHamiltonian (M : Type*) (ω : AlternatingTensor (Fin 2) (TangentSpace I M) →ₗ[ℝ] ℝ) : Prop := sorry
def DeRhamCohomology (n : ℕ) (M : Type*) (R : Type*) [CommRing R] : Type* := sorry

"""
    
    def get_primitive_mappings(self):
        return {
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
