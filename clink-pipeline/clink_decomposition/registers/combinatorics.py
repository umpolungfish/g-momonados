"""
Combinatorics Discipline Register
Maps CLINK primitives to concepts in Combinatorics
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class CombinatoricsRegister(TemplateDisciplineRegister):
    """Combinatorics - Counting principles, permutations, combinations, and discrete structures"""
    
    @classmethod
    def get_name(cls):
        return "combinatorics"
    
    @classmethod
    def get_description(cls):
        return "Counting principles, permutations, combinations, and discrete structures"
    
    def to_lean_imports(self):
        return ["Mathlib.Combinatorics.SimpleGraph.Basic", "Mathlib.Combinatorics.SetPartition"]
    
    def to_lean_definitions(self):
        return """
def Factorial (n : Nat) : Nat := Nat.factorial n
def Binomial (n k : Nat) : Nat := Nat.choose n k
def Permutation (n k : Nat) : Nat := Nat.perm n k
def Partition (n : Nat) : Type* := SetPartition n
def StirlingNumbers (n k : Nat) : Nat := sorry
def Catalan (n : Nat) : Nat := Nat.catalan n
def Graph (V : Type*) (E : V -> V -> Prop) : Type* := SimpleGraph V
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|S| = n",
                "lean_expression": "Fintype.card S = n",
                "description": "Set S has cardinality n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"S \subseteq T",
                "lean_expression": "S \subseteq T",
                "description": "S is a subset of T",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"S \approx T",
                "lean_expression": "S ∼ T",
                "description": "S and T are in bijection",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(S = T)",
                "lean_expression": "S != T",
                "description": "S and T are distinct sets",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"S is finite",
                "lean_expression": "Finite S",
                "description": "S is a finite set",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"P(S)",
                "lean_expression": "Set S -> Prop",
                "description": "Power set of S",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall A \subseteq S. |A| < \infty",
                "lean_expression": "forall A subseteq S, Finite A",
                "description": "All subsets of S are finite",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"S \u222a T",
                "lean_expression": "S ∪ T",
                "description": "Union of S and T",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"|P(S)| = 2^|S| \land \mu\circ\delta = id",
                "lean_expression": "Fintype.card (Set S) = 2 ^ Fintype.card S and mu >>= delta = id",
                "description": "Power set cardinality with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: S->S. f^2 = id",
                "lean_expression": "Exists f : S -> S, f >> f = id",
                "description": "S has an involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall x,y \in S. type(x) = type(y)",
                "lean_expression": "forall x y : S, type x = type y",
                "description": "All elements of S have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"S is countable",
                "lean_expression": "Countable S",
                "description": "S is a countable set",
                "promoted_atom": "ZWIND",
            },
        }
