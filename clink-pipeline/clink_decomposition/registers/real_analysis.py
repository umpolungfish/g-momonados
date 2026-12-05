"""
RealAnalysis Discipline Register
Maps CLINK primitives to concepts in RealAnalysis
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class RealAnalysisRegister(TemplateDisciplineRegister):
    """RealAnalysis - Limits, continuity, differentiation, and integration of real functions"""
    
    @classmethod
    def get_name(cls):
        return "real_analysis"
    
    @classmethod
    def get_description(cls):
        return "Limits, continuity, differentiation, and integration of real functions"
    
    def to_lean_imports(self):
        return ["Mathlib.Analysis.Calculus.Basic", "Mathlib.Analysis.NormedSpace.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {alpha : Type*} [NormedAddCommGroup alpha]
def ConvergesTo (f : Nat -> alpha) (a : alpha) : Prop := Tendsto f atTop (nhds a)
def ContinuousAt (f : α -> α) (x : α) : Prop := ContinuousAt f x
def DifferentiableAt (f : Real -> Real) (x : Real) : Prop := DifferentiableAt Real f x
def Derivative (f : Real -> Real) (x : Real) : Real := deriv f x
def RiemannIntegral (f : Real -> Real) (a b : Real) : Real := integral x in a..b, f x
def TaylorSeries (f : Real -> Real) (x : Real) : Real -> Real := sorry
"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(V) = \infty",
                "lean_expression": "InfiniteDimensional V",
                "description": "Vector space V is infinite dimensional",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"U \subseteq V",
                "lean_expression": "U \subseteq V",
                "description": "U is a subspace of V",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"f \in C(X)",
                "lean_expression": "f in ContinuousMap X",
                "description": "f is a continuous function on X",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(f = g)",
                "lean_expression": "f != g",
                "description": "f and g are distinct functions",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"f is differentiable",
                "lean_expression": "Differentiable f",
                "description": "f is differentiable",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"integral f dx = F",
                "lean_expression": "integral x, f x = F",
                "description": "F is the integral of f",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall x \in X. |f(x)| < \infty",
                "lean_expression": "forall x in X, Complex.abs (f x) < infinity",
                "description": "f is bounded on X",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"L2(X)",
                "lean_expression": "Lp 2 X",
                "description": "Space of square integrable functions",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"C0(X) \land \mu\circ\delta = id",
                "lean_expression": "C0 X and mu >>= delta = id",
                "description": "Space of continuous functions vanishing at infinity with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: X->X. f^-1 = f",
                "lean_expression": "Exists f : X -> X, f >> f = id",
                "description": "X has an involution",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall f,g \in C(X). type(f) = type(g)",
                "lean_expression": "forall f g : ContinuousMap X, type f = type g",
                "description": "All continuous functions have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"C(X) is complete",
                "lean_expression": "CompleteSpace (ContinuousMap X)",
                "description": "Space of continuous functions is complete",
                "promoted_atom": "ZWIND",
            },
        }
