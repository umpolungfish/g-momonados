"""
InformationTheory Discipline Register
Maps CLINK primitives to concepts in InformationTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class InformationTheoryRegister(TemplateDisciplineRegister):
    """InformationTheory - Entropy, information, coding, and communication theory"""
    
    @classmethod
    def get_name(cls):
        return "information_theory"
    
    @classmethod
    def get_description(cls):
        return "Entropy, information, coding, and communication theory"
    
    def to_lean_imports(self):
        return ["Mathlib.Probability.Basic", "Mathlib.Data.Fintype.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {X Y : Type*} [Fintype X] [Fintype Y]

def Entropy (X : Type*) [Fintype X] : ℝ := sorry
def MutualInformation (X Y : Type*) [Fintype X] [Fintype Y] : ℝ := sorry
def ConditionalEntropy (X Y : Type*) [Fintype X] [Fintype Y] : ℝ := sorry
def JointEntropy (X Y : Type*) [Fintype X] [Fintype Y] : ℝ := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"H(X) = k bits",
                "lean_expression": "Entropy X = k",
                "description": "Entropy of X is k bits",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"X ⊆ Y",
                "lean_expression": "X ⊆ Y",
                "description": "X is a subset of Y",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"X ≃ Y",
                "lean_expression": "X ≃ Y",
                "description": "X and Y have the same information content",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(H(X) = H(Y))",
                "lean_expression": "Entropy X != Entropy Y",
                "description": "X and Y have different entropies",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"I(X;Y) = H(X)",
                "lean_expression": "MutualInformation X Y = Entropy X",
                "description": "X and Y have maximal mutual information",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"H(X|Y) = 0",
                "lean_expression": "ConditionalEntropy X Y = 0",
                "description": "X is determined by Y (zero conditional entropy)",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀X. 0 ≤ H(X) < ∞",
                "lean_expression": "forall X, 0 ≤ Entropy X ∧ Entropy X < ∞",
                "description": "Entropy is non-negative and finite",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"X × Y",
                "lean_expression": "X × Y",
                "description": "Joint information source",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"H(X) = log |X| \land μ∘δ = id",
                "lean_expression": "Entropy X = Real.log (Fintype.card X) and mu >>= delta = id",
                "description": "X has maximal entropy with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃f: X→X. f is entropy-preserving",
                "lean_expression": "Exists f : X → X, Entropy (f X) = Entropy X",
                "description": "X has an entropy-preserving transformation",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀X,Y. type(X) = type(Y)",
                "lean_expression": "forall X Y, type X = type Y",
                "description": "All information sources have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"H(X|Y) = H(X)",
                "lean_expression": "ConditionalEntropy X Y = Entropy X",
                "description": "X and Y are independent",
                "promoted_atom": "ZWIND",
            },
        }
