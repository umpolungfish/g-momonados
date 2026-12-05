"""
ArithmeticGeometry Discipline Register
Maps CLINK primitives to concepts in ArithmeticGeometry
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class ArithmeticGeometryRegister(TemplateDisciplineRegister):
    """ArithmeticGeometry - Arithmetic schemes, Diophantine geometry, and the arithmetic of varieties"""

    @classmethod
    def get_name(cls):
        return "arithmetic_geometry"

    @classmethod
    def get_description(cls):
        return "Arithmetic schemes, Diophantine geometry, and the arithmetic of varieties"

    def to_lean_imports(self):
        return ["Mathlib.AlgebraicGeometry.Scheme", "Mathlib.NumberTheory.NumberField.Basic"]

    def to_lean_definitions(self):
        return """
-- Arithmetic Geometry definitions for CLINK decomposition

open Scheme

variable {K : Type*} [Field K]

def ArithmeticScheme (S : Scheme) : Prop := sorry
def HasRationalPoints (X : Scheme) (K : Type) [Field K] : Prop := sorry
def HeightBound (P : Type) (B : ℝ) : Prop := sorry
def IsIntegralModel (X : Scheme) : Prop := sorry
def NeronModel (K A : Type) : Prop := sorry
def GaloisCohomology (G : Type) (M : Type) : Prop := sorry
def IsDiophantineSet (S : Type) : Prop := sorry

"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"X/K arithmetic scheme",
                "lean_expression": "X : Scheme over Spec K",
                "description": "Arithmetic scheme X over Spec K",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            1: {
                "conventional_math": r"X(ℚ_p) ≠ ∅",
                "lean_expression": "Nonempty (X × Spec ℚ_p)",
                "description": "X has p-adic points",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"X → Y dominant",
                "lean_expression": "IsDominant f",
                "description": "Dominant morphism of arithmetic schemes",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬∃ rational point",
                "lean_expression": "IsEmpty (X × Spec ℚ)",
                "description": "X has no rational points",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"X(K) ∩ Y(K)",
                "lean_expression": "X(K) ∩ Y(K)",
                "description": "Intersection of rational point sets",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"H(X, L) ≤ B",
                "lean_expression": "HeightBound P B",
                "description": "Bounded height of rational points",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            6: {
                "conventional_math": r"P ∈ X(K)",
                "lean_expression": "P ∈ X(K)",
                "description": "P is a K-rational point of X",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"{P_i} ⊢= X(K) finite",
                "lean_expression": "Set.Finite X(K)",
                "description": "Finiteness family of rational points",
                "promoted_atom": "ZWIND",
            },
            8: {
                "conventional_math": r"\\xi → ∞ ∧ μ∘δ = id",
                "lean_expression": "IsFrobeniusCarrier ∧ mu >>= delta = id",
                "description": "Arithmetic self-closure: Frobenius identity on the arithmetic scheme",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"X(𝔽_p) reduction",
                "lean_expression": "X(PullbackSpec F_p)",
                "description": "Reduction of X modulo p",
                "promoted_atom": "PM_Z2",
            },
            10: {
                "conventional_math": r"|X(𝔽_p)| = 1",
                "lean_expression": "Nat.card X(𝔽_p) = 1",
                "description": "Singleton reduction mod p",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            11: {
                "conventional_math": r"#X(𝔽_q) = q + 1 - a_p",
                "lean_expression": "Nat.card X(𝔽_q) = q + 1 - a_p",
                "description": "Point-counting / Hasse-Weil bound",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
        }
