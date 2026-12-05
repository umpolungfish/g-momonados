"""
RiemannianGeometry Discipline Register
Maps CLINK primitives to concepts in RiemannianGeometry
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class RiemannianGeometryRegister(TemplateDisciplineRegister):
    """RiemannianGeometry - Metrics, curvature, geodesics, and Riemannian manifolds"""
    
    @classmethod
    def get_name(cls):
        return "riemannian_geometry"
    
    @classmethod
    def get_description(cls):
        return "Metrics, curvature, geodesics, and Riemannian manifolds"
    
    def to_lean_imports(self):
        return ["Mathlib.Geometry.Manifold.Basic", "Mathlib.Analysis.InnerProductSpace.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {M : Type*} [TopologicalSpace M] [ChartedSpace (ModelWithCorners Self ℝ) ℝ M]
variable (g h : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ)

def IsPositiveDefinite (g : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ) : Prop := sorry
def RicciTensor (g : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ) : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ := sorry
def SectionalCurvature (g : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ) (p : M) : ℝ := sorry
def IsComplete (M : Type*) [TopologicalSpace M] : Prop := sorry
def ProductMetric (M N : Type*) (g : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ) (h : TensorProduct (TangentSpace I N) (TangentSpace I N) →ₗ[ℝ] ℝ) : TensorProduct (TangentSpace I (M × N)) (TangentSpace I (M × N)) →ₗ[ℝ] ℝ := sorry
def HasConstantCurvature (M : Type*) (g : TensorProduct (TangentSpace I M) (TangentSpace I M) →ₗ[ℝ] ℝ) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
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
