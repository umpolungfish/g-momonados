"""
LinearAlgebra Discipline Register
Maps CLINK primitives to concepts in LinearAlgebra
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class LinearAlgebraRegister(TemplateDisciplineRegister):
    """LinearAlgebra - Vector spaces, linear transformations, and matrices"""
    
    @classmethod
    def get_name(cls):
        return "linear_algebra"
    
    @classmethod
    def get_description(cls):
        return "Vector spaces, linear transformations, and matrices"
    
    def to_lean_imports(self):
        return ["Mathlib.LinearAlgebra.Basic", "Mathlib.LinearAlgebra.FiniteDimensional"]
    
    def to_lean_definitions(self):
        return """
variable {K V W : Type*} [Field K] [AddCommGroup V] [AddCommGroup W] [Module K V] [Module K W]
def LinearMap (V W : Type*) [AddCommGroup V] [AddCommGroup W] [Module K V] [Module K W] : Type* := V ->L[K] W
def Basis (s : Set V) : Prop := IsBasis K s
def Dimension (V : Type*) [AddCommGroup V] [Module K V] : Nat := FiniteDimensional.finrank K V
def Kernel (f : V ->L[K] W) : Submodule K V := LinearMap.ker f
def Image (f : V ->L[K] W) : Submodule K W := LinearMap.range f
def Rank (f : V ->L[K] W) : Nat := LinearMap.rank f
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(V) = n",
                "lean_expression": "FiniteDimensional.finrank V = n",
                "description": "Vector space V has dimension n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"W \leq V",
                "lean_expression": "W <= V",
                "description": "W is a subspace of V",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"W \oplus U = V",
                "lean_expression": "W ⊕ U = V",
                "description": "V is the direct sum of W and U",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(W = U)",
                "lean_expression": "W != U",
                "description": "Subspaces W and U are distinct",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"T is linear",
                "lean_expression": "IsLinear T",
                "description": "T is a linear transformation",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"ker(T) = {0}",
                "lean_expression": "LinearMap.ker T = Bot.bot",
                "description": "T is injective trivial kernel",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall v \in V. |v| < \infty",
                "lean_expression": "forall v : V, norm v < infinity",
                "description": "All vectors have finite norm",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"V \oplus W",
                "lean_expression": "V ⊕ W",
                "description": "Direct sum of vector spaces",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"det(T) != 0 \land \mu\circ\delta = id",
                "lean_expression": "LinearMap.det T != 0 and mu >>= delta = id",
                "description": "T is invertible with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists T: V->V. T^2 = I",
                "lean_expression": "Exists T : V -> V, T * T = LinearMap.id",
                "description": "V admits an involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall v,w \in V. type(v) = type(w)",
                "lean_expression": "forall v w : V, type v = type w",
                "description": "All vectors have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"B is a basis",
                "lean_expression": "IsBasis B",
                "description": "B is a basis for V",
                "promoted_atom": "ZWIND",
            },
        }
