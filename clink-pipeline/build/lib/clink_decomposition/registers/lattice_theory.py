"""
LatticeTheory Discipline Register
Maps CLINK primitives to concepts in LatticeTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class LatticeTheoryRegister(TemplateDisciplineRegister):
    """LatticeTheory - Lattices, meets, joins, and lattice properties"""
    
    @classmethod
    def get_name(cls):
        return "lattice_theory"
    
    @classmethod
    def get_description(cls):
        return "Lattices, meets, joins, and lattice properties"
    
    def to_lean_imports(self):
        return ["Mathlib.Order.Lattice", "Mathlib.Order.Boolean"]
    
    def to_lean_definitions(self):
        return """
variable {L : Type*} [Lattice L]

def IsModularLattice (L : Type*) [Lattice L] : Prop := sorry
def IsDistributiveLattice (L : Type*) [Lattice L] : Prop := sorry
def IsBooleanLattice (L : Type*) [Lattice L] : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|L| = n",
                "lean_expression": "Fintype.card L = n",
                "description": "Lattice L has cardinality n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"a \leq b",
                "lean_expression": "a ≤ b",
                "description": "a is less than or equal to b",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"L \cong M",
                "lean_expression": "L ∼ M",
                "description": "L and M are lattice-isomorphic",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(a = b)",
                "lean_expression": "a != b",
                "description": "a and b are distinct elements",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"L is modular",
                "lean_expression": "IsModularLattice L",
                "description": "L is a modular lattice",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"a ∧ b",
                "lean_expression": "a ∧ b",
                "description": "Meet of a and b",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall a,b \in L. \exists a∧b",
                "lean_expression": "forall a b : L, Exists meet : L, meet = a ∧ b",
                "description": "All pairs have a meet",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"L × M",
                "lean_expression": "L × M",
                "description": "Product lattice",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"L is distributive \land \mu\circ\δ = id",
                "lean_expression": "IsDistributiveLattice L and mu >>= delta = id",
                "description": "L is a distributive lattice with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: L→L. f^2 = id",
                "lean_expression": "Exists f : L -> L, f >> f = id",
                "description": "L has an involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall a,b \in L. type(a) = type(b)",
                "lean_expression": "forall a b : L, type a = type b",
                "description": "All elements have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"L is Boolean",
                "lean_expression": "IsBooleanLattice L",
                "description": "L is a Boolean lattice",
                "promoted_atom": "ZWIND",
            },
        }
