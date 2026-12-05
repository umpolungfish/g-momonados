"""
DifferentialGeometry Discipline Register
Maps CLINK primitives to concepts in DifferentialGeometry
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class DifferentialGeometryRegister(TemplateDisciplineRegister):
    """DifferentialGeometry - Smooth manifolds, tangent spaces, and differential forms"""
    
    @classmethod
    def get_name(cls):
        return "differential_geometry"
    
    @classmethod
    def get_description(cls):
        return "Smooth manifolds, tangent spaces, and differential forms"
    
    def to_lean_imports(self):
        return ["Mathlib.Geometry.Manifold.Basic", "Mathlib.Geometry.Manifold.Tangent"]
    
    def to_lean_definitions(self):
        return """
variable {𝕜 : Type*} [NontriviallyNormedField 𝕜]
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace 𝕜 E]
variable {H : Type*} [TopologicalSpace H]
variable {M : Type*} [TopologicalSpace M] [ChartedSpace H 𝕜 M]

def dim (M : Type*) [TopologicalSpace M] [ChartedSpace H 𝕜 M] : ℕ := sorry
def IsSmoothVectorField (X : M → E) : Prop := sorry
def IsOrientable (M : Type*) [TopologicalSpace M] [ChartedSpace H 𝕜 M] : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(M) = n",
                "lean_expression": "dim M = n",
                "description": "Manifold M has dimension n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"U \subseteq M",
                "lean_expression": "U ⊆ M",
                "description": "U is a coordinate chart on M",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"M \cong N",
                "lean_expression": "M ∼ N",
                "description": "M and N are diffeomorphic",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(M = N)",
                "lean_expression": "M != N",
                "description": "M and N are not diffeomorphic",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"X is smooth vector field",
                "lean_expression": "IsSmoothVectorField X",
                "description": "X is a smooth vector field",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"∫_γ ω = W",
                "lean_expression": "integral γ, ω = W",
                "description": "Integral of ω over curve γ is W",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall p \in M. |T_p M| = dim(M)",
                "lean_expression": "forall p : M, FiniteDimensional.finrank (Tangent p) = dim M",
                "description": "All tangent spaces have dimension equal to manifold dimension",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"M × N",
                "lean_expression": "M × N",
                "description": "Product manifold",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"M is orientable \land \mu\circ\δ = id",
                "lean_expression": "IsOrientable M and mu >>= delta = id",
                "description": "M is orientable with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: M→M. f^2 = id",
                "lean_expression": "Exists f : M -> M, f >> f = id",
                "description": "M admits an involution diffeomorphism",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall p,q \in M. type(p) = type(q)",
                "lean_expression": "forall p q : M, type p = type q",
                "description": "All points have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"M is compact",
                "lean_expression": "CompactSpace M",
                "description": "M is a compact manifold",
                "promoted_atom": "ZWIND",
            },
        }
