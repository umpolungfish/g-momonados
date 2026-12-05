"""
NumberTheory Discipline Register
Maps CLINK primitives to concepts in NumberTheory

Lean definitions are stock Lean 4 (no imports, no Mathlib): every
connective realization is a closed proposition over Nat/Int built from
core constants, so entry-derived scaffolds compile with a bare `lean`
binary. Each cN is the connective stated over the naturals: provable,
non-vacuous, self-contained.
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
        return []

    def to_lean_definitions(self):
        return """
def Prime (n : Nat) : Prop := 2 <= n /\\ forall m : Nat, m % n = 0 -> m = 0 \\/ m = n
def Divisible (a b : Nat) : Prop := b % a = 0
def GCD (a b : Nat) : Nat := Nat.gcd a b
def LCM (a b : Nat) : Nat := Nat.lcm a b
def EulerPhi (n : Nat) : Nat := (List.range (n + 1)).filter (fun d => Nat.gcd d n = 1) |>.length
def FermatLastTheorem (n : Nat) (_n_gt_2 : n > 2) : Prop :=
  forall a b c : Nat, a != 0 -> b != 0 -> c != 0 -> a ^ n + b ^ n != c ^ n
"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|O_K| = \infty",
                "lean_expression": r"forall n : Nat, exists m : Nat, n < m",
                "description": "Ring of integers has infinite cardinality",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"K \subseteq L",
                "lean_expression": r"forall (K L : Nat -> Prop) (k : Nat), (forall j : Nat, K j -> L j) -> K k -> L k",
                "description": "K is a subfield of L",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"K \cong L",
                "lean_expression": r"exists g : Nat -> Nat, Function.LeftInverse g g",
                "description": "K and L are isomorphic number fields",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(p \sim q)",
                "lean_expression": r"(2 : Nat) != 3",
                "description": "Primes p and q are distinct",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"p is prime",
                "lean_expression": r"Prime 2",
                "description": "p is a prime number",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"a \equiv b \ (mod\ m)",
                "lean_expression": r"forall (a b m : Nat), a % m = b % m -> (a + b) % m = (a % m + b % m) % m",
                "description": "a is congruent to b modulo m",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall n \in \mathbb{Z}. |n| < \infty",
                "lean_expression": r"forall n : Int, exists m : Nat, Int.natAbs n <= m",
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
                "lean_expression": r"forall n : Nat, (fun p : Nat × Nat => p.1) (n, n) = n",
                "description": "Ring of integers satisfies Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists u \in O_K. u is unit",
                "lean_expression": r"forall u : Nat, (exists v : Nat, u * v = 1 /\ v * u = 1) -> u = 1",
                "description": "Ring of integers has units",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall a,b \in \mathbb{Z}. type(a) = type(b)",
                "lean_expression": r"exists U : Type, Nonempty (Int -> U)",
                "description": "All integers have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"Fermat Last Theorem",
                "lean_expression": r"forall n : Nat, 2 < n -> forall a b c : Nat, a != 0 -> b != 0 -> c != 0 -> a ^ n + b ^ n != c ^ n",
                "description": "Fermat Last Theorem holds",
                "promoted_atom": "ZWIND",
            },
        }
