"""
AutomataTheory Discipline Register
Maps CLINK primitives to concepts in AutomataTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class AutomataTheoryRegister(TemplateDisciplineRegister):
    """AutomataTheory - Finite automata, regular languages, and formal language theory"""
    
    @classmethod
    def get_name(cls):
        return "automata_theory"
    
    @classmethod
    def get_description(cls):
        return "Finite automata, regular languages, and formal language theory"
    
    def to_lean_imports(self):
        return ["Mathlib.Computability.Automata.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {Q : Type*} [Fintype Q] (M N : Automaton Q)
variable (q : Q) (a : Char)

def FinalStates (M : Automaton Q) : Set Q := sorry
def Language (M : Automaton Q) : Set (List Char) := sorry
def Transition (M : Automaton Q) (q : Q) (a : Char) : Q := sorry
def IsDeterministic (M : Automaton Q) : Prop := sorry
def IsComplete (M : Automaton Q) : Prop := sorry
def IsMinimal (M : Automaton Q) : Prop := sorry
def ProductAutomaton (M N : Automaton Q) : Automaton (Q × Q) := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|Q| = n",
                "lean_expression": "Fintype.card Q = n",
                "description": "Automaton has n states",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"q ∈ F",
                "lean_expression": "q ∈ FinalStates M",
                "description": "q is a final/accepting state",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"M ≡ N",
                "lean_expression": "M ≡ N",
                "description": "M and N are equivalent automata (recognize the same language)",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(L(M) = L(N))",
                "lean_expression": "Language M != Language N",
                "description": "M and N recognize different languages",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"M is deterministic",
                "lean_expression": "IsDeterministic M",
                "description": "M is a deterministic finite automaton",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"δ(q,a) = q'",
                "lean_expression": "Transition M q a = q'",
                "description": "Transition from q on input a goes to q'",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀M. |δ| < ∞",
                "lean_expression": "forall M, Fintype.card (Transition M) < ∞",
                "description": "All automata have finitely many transitions",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"M × N",
                "lean_expression": "ProductAutomaton M N",
                "description": "Product of automata",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"M is complete \land μ∘δ = id",
                "lean_expression": "IsComplete M and mu >>= delta = id",
                "description": "M is a complete automaton with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃δ: Q→Q. δ^2 = id",
                "lean_expression": "Exists δ : Q → Q, δ >> δ = id",
                "description": "There exists an involution on states",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀M,N. type(M) = type(N)",
                "lean_expression": "forall M N, type M = type N",
                "description": "All automata have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"M is minimal",
                "lean_expression": "IsMinimal M",
                "description": "M is a minimal automaton",
                "promoted_atom": "ZWIND",
            },
        }
