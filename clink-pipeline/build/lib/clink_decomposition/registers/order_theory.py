"""
OrderTheory Discipline Register
Maps CLINK primitives to concepts in OrderTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class OrderTheoryRegister(TemplateDisciplineRegister):
    """OrderTheory - Partially ordered sets, lattices, and order properties"""
    
    @classmethod
    def get_name(cls):
        return "order_theory"
    
    @classmethod
    def get_description(cls):
        return "Partially ordered sets, lattices, and order properties"
    
    def to_lean_imports(self):
        return ["Mathlib.Order.Basic", "Mathlib.Order.Lattice"]
    
    def to_lean_definitions(self):
        return """
variable {α : Type*}

def IsLattice (α : Type*) [PartialOrder α] : Prop := sorry
def IsCompleteLattice (α : Type*) [PartialOrder α] : Prop := sorry
def IsTotalOrder (α : Type*) [PartialOrder α] : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|P| = n",
                "lean_expression": "Fintype.card P = n",
                "description": "Poset P has cardinality n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"a ≤ b",
                "lean_expression": "a ≤ b",
                "description": "a is less than or equal to b",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"P \cong Q",
                "lean_expression": "P ∼ Q",
                "description": "P and Q are order-isomorphic",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(a = b)",
                "lean_expression": "a != b",
                "description": "a and b are distinct elements",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"P is a lattice",
                "lean_expression": "IsLattice P",
                "description": "P is a lattice (has meets and joins)",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"a ∨ b",
                "lean_expression": "a ∨ b",
                "description": "Join of a and b",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall a,b \in P. a ∨ b ∈ P",
                "lean_expression": "forall a b : P, a ∨ b in P",
                "description": "P is closed under joins",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"P × Q",
                "lean_expression": "P × Q",
                "description": "Product order",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"P is complete \land \mu\circ\δ = id",
                "lean_expression": "IsCompleteLattice P and mu >>= delta = id",
                "description": "P is a complete lattice with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: P→P. f^2 = id",
                "lean_expression": "Exists f : P -> P, f >> f = id",
                "description": "P has an order involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall a,b \in P. type(a) = type(b)",
                "lean_expression": "forall a b : P, type a = type b",
                "description": "All elements have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"P is a total order",
                "lean_expression": "IsTotalOrder P",
                "description": "P is a total order",
                "promoted_atom": "ZWIND",
            },
        }
