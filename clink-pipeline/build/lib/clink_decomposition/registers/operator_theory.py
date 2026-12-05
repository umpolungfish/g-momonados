"""
OperatorTheory Discipline Register
Maps CLINK primitives to concepts in OperatorTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class OperatorTheoryRegister(TemplateDisciplineRegister):
    """OperatorTheory - Continuous linear operators on Hilbert spaces and Banach spaces"""
    
    @classmethod
    def get_name(cls):
        return "operator_theory"
    
    @classmethod
    def get_description(cls):
        return "Continuous linear operators on Hilbert spaces and Banach spaces"
    
    def to_lean_imports(self):
        return ["Mathlib.Analysis.NormedSpace.OperatorNorm", "Mathlib.Analysis.InnerProductSpace.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {𝕜 : Type*} [NontriviallyNormedField 𝕜]
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace 𝕜 H] [CompleteSpace H]
variable (T S : H →L[𝕜] H)

def IsSelfAdjoint (T : H →L[𝕜] H) : Prop := sorry
def IsBounded (T : H →L[𝕜] H) : Prop := sorry
def IsCompactOperator (T : H →L[𝕜] H) : Prop := sorry
def IsNormal (T : H →L[𝕜] H) : Prop := sorry
def Adjoint (T : H →L[𝕜] H) : H →L[𝕜] H := sorry
def DirectSum (T S : H →L[𝕜] H) : (H ⊕ H) →L[𝕜] (H ⊕ H) := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"T: H → H",
                "lean_expression": "T : H →L[ℂ] H",
                "description": "T is a continuous linear operator on Hilbert space H",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"ker(T) ⊆ H",
                "lean_expression": "ContinuousLinearMap.ker T ⊆ H",
                "description": "Kernel of T is a subspace of H",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"T ≃ S",
                "lean_expression": "T ≈ S",
                "description": "T and S are unitarily equivalent",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(T is self-adjoint)",
                "lean_expression": "¬ IsSelfAdjoint T",
                "description": "T is not self-adjoint",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"T is bounded",
                "lean_expression": "IsBounded T",
                "description": "T is a bounded operator",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"T*x = y",
                "lean_expression": "T x = y",
                "description": "T applied to x equals y",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀T ∈ B(H). ||T|| < ∞",
                "lean_expression": "forall T : H →L[ℂ] H, norm T < ∞",
                "description": "All bounded operators have finite norm",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"T ⊕ S",
                "lean_expression": "T ⊕ S",
                "description": "Direct sum of operators",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"T is compact \land μ∘δ = id",
                "lean_expression": "IsCompactOperator T and mu >>= delta = id",
                "description": "T is a compact operator with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃T: H→H. T^2 = I",
                "lean_expression": "Exists T : H →L[ℂ] H, T >> T = 1",
                "description": "There exists an involution operator",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀T,S. type(T) = type(S)",
                "lean_expression": "forall T S, type T = type S",
                "description": "All operators have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"T is normal",
                "lean_expression": "IsNormal T",
                "description": "T is a normal operator",
                "promoted_atom": "ZWIND",
            },
        }
