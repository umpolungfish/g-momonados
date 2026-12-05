"""
AlgebraicTopology Discipline Register
Maps CLINK primitives to concepts in AlgebraicTopology
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class AlgebraicTopologyRegister(TemplateDisciplineRegister):
    """AlgebraicTopology - Homotopy groups, homology, cohomology, and algebraic invariants"""
    
    @classmethod
    def get_name(cls):
        return "algebraic_topology"
    
    @classmethod
    def get_description(cls):
        return "Homotopy groups, homology, cohomology, and algebraic invariants"
    
    def to_lean_imports(self):
        return ["Mathlib.Topology.Homotopy.Basic", "Mathlib.Topology.Homology.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y]
variable {n : ℕ}

def HomotopyGroup (n : ℕ) (X : Type*) [TopologicalSpace X] : Type* := sorry
def Homology (n : ℕ) (X : Type*) [TopologicalSpace X] : Type* := sorry
def PathConnectedSpace (X : Type*) [TopologicalSpace X] : Prop := sorry
def SimplyConnectedSpace (X : Type*) [TopologicalSpace X] : Prop := sorry
def Wedge (X Y : Type*) [TopologicalSpace X] [TopologicalSpace Y] : Type* := sorry
def IsFree (G : Type*) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"π_n(X) = G",
                "lean_expression": "HomotopyGroup n X = G",
                "description": "n-th homotopy group of X is G",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"X ⊆ Y",
                "lean_expression": "X ⊆ Y",
                "description": "X is a subspace of Y",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"X ≃ Y",
                "lean_expression": "X ≃ Y",
                "description": "X and Y are homotopy equivalent",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(X ≅ Y)",
                "lean_expression": "¬ (X ≅ Y)",
                "description": "X and Y are not homeomorphic",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"X is path-connected",
                "lean_expression": "PathConnectedSpace X",
                "description": "X is a path-connected space",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"f_*: π_n(X) → π_n(Y)",
                "lean_expression": "HomotopyGroup.map f : HomotopyGroup n X → HomotopyGroup n Y",
                "description": "Induced homomorphism on homotopy groups",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀X. |H_n(X)| < ∞",
                "lean_expression": "forall X, Fintype.card (Homology n X) < ∞",
                "description": "Homology groups are finite",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"X ∨ Y",
                "lean_expression": "Wedge X Y",
                "description": "Wedge sum of X and Y",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"H_n(X) is free \land μ∘δ = id",
                "lean_expression": "IsFree (Homology n X) and mu >>= delta = id",
                "description": "Homology groups are free with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃f: X→X. f ≃ id",
                "lean_expression": "Exists f : X → X, f ≃ id",
                "description": "X has a homotopy involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀X,Y. type(X) = type(Y)",
                "lean_expression": "forall X Y, type X = type Y",
                "description": "All spaces have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"X is simply connected",
                "lean_expression": "SimplyConnectedSpace X",
                "description": "X is simply connected",
                "promoted_atom": "ZWIND",
            },
        }
