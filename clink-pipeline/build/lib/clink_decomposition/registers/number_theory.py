"""
NumberTheory Discipline Register
Maps CLINK primitives to concepts in NumberTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class NumberTheoryRegister(TemplateDisciplineRegister):
    """NumberTheory - Elementary number theory including primes, divisibility, and Diophantine equations"""
    
    @classmethod
    def get_name(cls):
        return "number_theory"
    
    @classmethod
    def get_description(cls):
        return "Elementary number theory including primes, divisibility, and Diophantine equations"
    
    def to_lean_imports(self):
        return ["Mathlib.NumberTheory.Prime", "Mathlib.NumberTheory.NumberField.Basic"]
    
    def to_lean_definitions(self):
        return """
def Prime (n : Nat) : Prop := Nat.Prime n
def Divisible (a b : Nat) : Prop := b divides a
def GCD (a b : Nat) : Nat := Nat.gcd a b
def LCM (a b : Nat) : Nat := Nat.lcm a b
def EulerPhi (n : Nat) : Nat := Nat.totient n
def FermatLastTheorem (n : Nat) (n_gt_2 : n > 2) : Prop := 
  Not (Exists a b c : Int, a ^ n + b ^ n = c ^ n And a != 0 And b != 0 And c != 0)
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|O_K| = \infty",
                "lean_expression": "Infinite (Ring.card (IntegralClosure K))",
                "description": "Ring of integers has infinite cardinality",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"K \subseteq L",
                "lean_expression": "K \subseteq L",
                "description": "K is a subfield of L",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"K \cong L",
                "lean_expression": "K \equiv L",
                "description": "K and L are isomorphic number fields",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(p \sim q)",
                "lean_expression": "p != q",
                "description": "Primes p and q are distinct",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"p is prime",
                "lean_expression": "Prime p",
                "description": "p is a prime number",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"a \equiv b \ (mod\ m)",
                "lean_expression": "a ≡ b [ZMOD m]",
                "description": "a is congruent to b modulo m",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall n \in \mathbb{Z}. |n| < \infty",
                "lean_expression": "forall n : Int, Int.natAbs n < infinity",
                "description": "All integers have finite absolute value",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"\mathbb{Z} \oplus \mathbb{N}",
                "lean_expression": "Int ⊕ Nat",
                "description": "Direct sum of integers and naturals",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"O_K is a ring \land \mu\circ\delta = id",
                "lean_expression": "IsRing (IntegralClosure K) and mu >>= delta = id",
                "description": "Ring of integers satisfies Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists u \in O_K. u is unit",
                "lean_expression": "Exists u : IntegralClosure K, IsUnit u",
                "description": "Ring of integers has units",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall a,b \in \mathbb{Z}. type(a) = type(b)",
                "lean_expression": "forall a b : Int, type a = type b",
                "description": "All integers have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"Fermat Last Theorem",
                "lean_expression": "FermatLastTheorem",
                "description": "Fermat Last Theorem holds",
                "promoted_atom": "ZWIND",
            },
        }
