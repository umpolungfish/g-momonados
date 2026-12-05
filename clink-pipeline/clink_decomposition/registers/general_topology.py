"""
GeneralTopology Discipline Register
Maps CLINK primitives to concepts in GeneralTopology
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class GeneralTopologyRegister(TemplateDisciplineRegister):
    """GeneralTopology - Topological spaces, continuous functions, and basic topological properties"""
    
    @classmethod
    def get_name(cls):
        return "general_topology"
    
    @classmethod
    def get_description(cls):
        return "Topological spaces, continuous functions, and basic topological properties"
    
    def to_lean_imports(self):
        return ["Mathlib.Topology.Basic", "Mathlib.Topology.Separation"]
    
    def to_lean_definitions(self):
        return """
variable {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y]
def Continuous (f : X -> Y) : Prop := Continuous f
def OpenSet (U : Set X) : Prop := IsOpen U
def ClosedSet (F : Set X) : Prop := IsClosed F
def CompactSet (K : Set X) : Prop := IsCompact K
def ConnectedSet (S : Set X) : Prop := IsConnected S
def PathConnected (X : Type*) [TopologicalSpace X] : Prop := PathConnectedSpace X
def Hausdorff (X : Type*) [TopologicalSpace X] : Prop := T2Space X
def NormalSpace (X : Type*) [TopologicalSpace X] : Prop := NormalSpace X
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(X) = n",
                "lean_expression": "TopologicalSpace.dim X = n",
                "description": "Topological space X has dimension n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"U \subseteq X",
                "lean_expression": "U \subseteq X",
                "description": "U is a subset of X",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"X \approx Y",
                "lean_expression": "X ≈ Y",
                "description": "X and Y are homeomorphic",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(X = Y)",
                "lean_expression": "X != Y",
                "description": "X and Y are not homeomorphic",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"X is Hausdorff",
                "lean_expression": "T2Space X",
                "description": "X is a Hausdorff space",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"X is compact",
                "lean_expression": "CompactSpace X",
                "description": "X is a compact space",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall x \in X. |U(x)| = aleph0",
                "lean_expression": "forall x : X, x = top or Exists U : Set X, U in Nhds x and Infinite U",
                "description": "Every point has infinite neighborhood basis",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"X x Y",
                "lean_expression": "X × Y",
                "description": "Product topology on X x Y",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"pi1(X) = 1 \land \mu\circ\delta = id",
                "lean_expression": "pi1 X = Unit and mu >>= delta = id",
                "description": "X is simply connected with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: X->X. f^2 = id",
                "lean_expression": "Exists f : X -> X, Continuous f and f >> f = id",
                "description": "X has a continuous involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall x,y \in X. type(x) = type(y)",
                "lean_expression": "forall x y : X, type x = type y",
                "description": "All points have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"X is connected",
                "lean_expression": "ConnectedSpace X",
                "description": "X is a connected space",
                "promoted_atom": "ZWIND",
            },
        }
