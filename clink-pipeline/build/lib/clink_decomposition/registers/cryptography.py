"""
Cryptography Discipline Register
Maps CLINK primitives to concepts in Cryptography
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class CryptographyRegister(TemplateDisciplineRegister):
    """Cryptography - Cryptographic protocols, encryption, and security"""
    
    @classmethod
    def get_name(cls):
        return "cryptography"
    
    @classmethod
    def get_description(cls):
        return "Cryptographic protocols, encryption, and security"
    
    def to_lean_imports(self):
        return ["Mathlib.Data.Fintype.Basic", "Mathlib.Probability.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {K M C : Type*}

def Encryption (K M C : Type*) : Type* := K -> M -> C
def Decryption (K C M : Type*) : Type* := K -> C -> M
def IsSecure (E : Encryption K M C) : Prop := sorry
def IsPerfectSecrecy (E : Encryption K M C) : Prop := sorry
def BitLength (k : K) : ℕ := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|K| = 2^n",
                "lean_expression": "Fintype.card K = 2 ^ n",
                "description": "Keyspace K has 2^n elements",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"A \subseteq B",
                "lean_expression": "A ⊆ B",
                "description": "A is a subset of B",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"E \cong D",
                "lean_expression": "E ∼ D",
                "description": "E and D are equivalent cryptosystems",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(E = D)",
                "lean_expression": "E != D",
                "description": "E and D are distinct cryptosystems",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"E is secure",
                "lean_expression": "IsSecure E",
                "description": "E is a secure encryption scheme",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"P(break) < ε",
                "lean_expression": "Probability (Break E) < epsilon",
                "description": "Probability of breaking E is less than ε",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall k \in K. |k| = n",
                "lean_expression": "forall k : K, BitLength k = n",
                "description": "All keys have bit-length n",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"E ∘ D",
                "lean_expression": "E ∘ D",
                "description": "Composition of encryption and decryption",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"E ∘ D = id \land \mu\circ\δ = id",
                "lean_expression": "E ∘ D = id and mu >>= delta = id",
                "description": "Encryption and decryption compose to identity with Frobenius",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: K→K. f^2 = id",
                "lean_expression": "Exists f : K -> K, f >> f = id",
                "description": "Keyspace has an involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall k1,k2 \in K. type(k1) = type(k2)",
                "lean_expression": "forall k1 k2 : K, type k1 = type k2",
                "description": "All keys have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"E is perfect secrecy",
                "lean_expression": "IsPerfectSecrecy E",
                "description": "E provides perfect secrecy",
                "promoted_atom": "ZWIND",
            },
        }
