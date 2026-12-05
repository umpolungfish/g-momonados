"""
FunctionalAnalysis Discipline Register
Maps CLINK primitives to concepts in FunctionalAnalysis
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class FunctionalAnalysisRegister(TemplateDisciplineRegister):
    """FunctionalAnalysis - Banach and Hilbert spaces, operators, and functional analysis"""
    
    @classmethod
    def get_name(cls):
        return "functional_analysis"
    
    @classmethod
    def get_description(cls):
        return "Banach and Hilbert spaces, operators, and functional analysis"
    
    def to_lean_imports(self):
        return ["Mathlib.Analysis.NormedSpace.Basic", "Mathlib.Analysis.NormedSpace.OperatorNorm"]
    
    def to_lean_definitions(self):
        return """
variable {K : Type*} [NormedField K]
variable {X Y : Type*} [NormedAddCommGroup X] [NormedSpace K X] [NormedAddCommGroup Y] [NormedSpace K Y]

def IsBounded (T : X →L[K] Y) : Prop := sorry
def IsCompactOperator (T : X →L[K] Y) : Prop := sorry
def IsReflexive (X : Type*) [NormedAddCommGroup X] [NormedSpace K X] : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(X) = \infty",
                "lean_expression": "InfiniteDimensional X",
                "description": "X is infinite-dimensional Banach space",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"M \subseteq X",
                "lean_expression": "M ⊆ X",
                "description": "M is a closed subspace of X",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"X \cong Y",
                "lean_expression": "X ∼ Y",
                "description": "X and Y are isometrically isomorphic",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(X = Y)",
                "lean_expression": "X != Y",
                "description": "X and Y are not isometrically isomorphic",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"T is bounded",
                "lean_expression": "IsBounded T",
                "description": "T is a bounded linear operator",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"||T|| = M",
                "lean_expression": "norm T = M",
                "description": "Operator norm of T is M",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall x \in X. ||x|| < \infty",
                "lean_expression": "forall x : X, norm x < infinity",
                "description": "All vectors in X have finite norm",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"X \oplus Y",
                "lean_expression": "X ⊕ Y",
                "description": "Direct sum of Banach spaces",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"T is compact \land \mu\circ\delta = id",
                "lean_expression": "IsCompactOperator T and mu >>= delta = id",
                "description": "T is a compact operator with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists T: X\to X. T^2 = I",
                "lean_expression": "Exists T : X -> X, T * T = LinearMap.id",
                "description": "X admits an involution operator",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall T,S \in B(X). type(T) = type(S)",
                "lean_expression": "forall T S : X ->L[K] X, type T = type S",
                "description": "All bounded operators have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"X is reflexive",
                "lean_expression": "IsReflexive X",
                "description": "X is a reflexive Banach space",
                "promoted_atom": "ZWIND",
            },
        }
