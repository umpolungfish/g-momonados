"""
GeometricTopology Discipline Register
Maps CLINK primitives to concepts in GeometricTopology
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class GeometricTopologyRegister(TemplateDisciplineRegister):
    """GeometricTopology - Manifolds, knots, links, and their embeddings"""
    
    @classmethod
    def get_name(cls):
        return "geometric_topology"
    
    @classmethod
    def get_description(cls):
        return "Manifolds, knots, links, and their embeddings"
    
    def to_lean_imports(self):
        return ["Mathlib.Topology.Manifold.Basic", "Mathlib.Topology.Instances.Real"]
    
    def to_lean_definitions(self):
        return """
variable {M N : Type*} [TopologicalSpace M] [TopologicalSpace N]

def EulerCharacteristic (M : Type*) [TopologicalSpace M] : ℤ := sorry
def Link (k : M) (M : Type*) [TopologicalSpace M] : Type* := sorry
def IsTriangulable (M : Type*) [TopologicalSpace M] : Prop := sorry
def ConnectedSum (M N : Type*) [TopologicalSpace M] [TopologicalSpace N] : Type* := sorry
def HomotopyGroup (n : ℕ) (M : Type*) [TopologicalSpace M] : Type* := sorry
def HomologyGroup (n : ℕ) (M : Type*) [TopologicalSpace M] : Type* := sorry
def PoincareConjecture (M : Type*) [TopologicalSpace M] : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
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
