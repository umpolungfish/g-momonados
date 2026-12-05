"""
DifferentialTopology Discipline Register
Maps CLINK primitives to concepts in DifferentialTopology
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class DifferentialTopologyRegister(TemplateDisciplineRegister):
    """DifferentialTopology - Smooth manifolds, differential forms, and smooth maps"""
    
    @classmethod
    def get_name(cls):
        return "differential_topology"
    
    @classmethod
    def get_description(cls):
        return "Smooth manifolds, differential forms, and smooth maps"
    
    def to_lean_imports(self):
        return ["Mathlib.Geometry.Manifold.Basic", "Mathlib.Geometry.Manifold.SmoothManifold"]
    
    def to_lean_definitions(self):
        return """
variable {𝕜 : Type*} [NontriviallyNormedField 𝕜]
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace 𝕜 E]
variable {H : Type*} [TopologicalSpace H] (I : ModelWithCorners 𝕜 E H)
variable {M N : Type*} [TopologicalSpace M] [TopologicalSpace N]
variable [ChartedSpace H I M] [ChartedSpace H I N]
variable [SmoothManifoldWithCorners H I M] [SmoothManifoldWithCorners H I N]

def IsCompact (M : Type*) [TopologicalSpace M] : Prop := sorry
def IsWithoutBoundary (M : Type*) [TopologicalSpace M] : Prop := sorry
def Orientable (M : Type*) [TopologicalSpace M] : Prop := sorry
def IsParallelizable (M : Type*) [TopologicalSpace M] : Prop := sorry
def Differential (f : M → N) : ModelWithCorners.TangentSpace I M → ModelWithCorners.TangentSpace I N := sorry
def DeRhamCohomology (M : Type*) [TopologicalSpace M] : Type* := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(M) = n",
                "lean_expression": "FiniteDimensional.finrank (ModelWithCorners.TangentSpace I M) = n",
                "description": "Manifold M has dimension n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"M ⊆ N",
                "lean_expression": "M ⊆ N",
                "description": "M is a submanifold of N",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"M ≃ N",
                "lean_expression": "M ≃ₜ N",
                "description": "M and N are diffeomorphic",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(M = N)",
                "lean_expression": "M != N",
                "description": "M and N are distinct manifolds",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"M is orientable",
                "lean_expression": "Orientable M",
                "description": "M is an orientable manifold",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"df: TM → T*N",
                "lean_expression": "Differential f : ModelWithCorners.TangentSpace I M → ModelWithCorners.TangentSpace I N",
                "description": "Differential of f",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀M. |H^*(M)| < ∞",
                "lean_expression": "forall M, Fintype.card (DeRhamCohomology M) < ∞",
                "description": "De Rham cohomology is finite-dimensional",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"M × N",
                "lean_expression": "M × N",
                "description": "Product manifold",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"M is closed \land μ∘δ = id",
                "lean_expression": "IsCompact M ∧ IsWithoutBoundary M and mu >>= delta = id",
                "description": "M is a closed manifold with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃f: M→M. f^2 = id",
                "lean_expression": "Exists f : M → M, f >> f = id",
                "description": "M has an involution diffeomorphism",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀M,N. type(M) = type(N)",
                "lean_expression": "forall M N, type M = type N",
                "description": "All manifolds have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"M is parallelizable",
                "lean_expression": "IsParallelizable M",
                "description": "M is a parallelizable manifold",
                "promoted_atom": "ZWIND",
            },
        }
