"""
ComplexAnalysis Discipline Register
Maps CLINK primitives to concepts in ComplexAnalysis
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class ComplexAnalysisRegister(TemplateDisciplineRegister):
    """ComplexAnalysis - Holomorphic functions, contour integration, and complex dynamics"""
    
    @classmethod
    def get_name(cls):
        return "complex_analysis"
    
    @classmethod
    def get_description(cls):
        return "Holomorphic functions, contour integration, and complex dynamics"
    
    def to_lean_imports(self):
        return ["Mathlib.Analysis.Complex.Basic", "Mathlib.Analysis.Complex.ContourIntegral"]
    
    def to_lean_definitions(self):
        return """
variable {U : Set Complex}

def Biholomorphic (f : Complex → Complex) : Prop := sorry
def Entire (f : Complex → Complex) : Prop := sorry
def contourIntegral (C : Path Complex) (f : Complex → Complex) : Complex := sorry
def HasIsolatedZeros (f : Complex → Complex) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(H) = n",
                "lean_expression": "FiniteDimensional.finrank H = n",
                "description": "Space of holomorphic functions H has dimension n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"U \subseteq \mathbb{C}",
                "lean_expression": "U \subseteq Complex",
                "description": "U is a subset of the complex plane",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"f: U→V is biholomorphic",
                "lean_expression": "Biholomorphic f",
                "description": "f is a biholomorphism between U and V",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(f = g)",
                "lean_expression": "f != g",
                "description": "f and g are distinct holomorphic functions",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"f is analytic",
                "lean_expression": "Differentiable Complex f",
                "description": "f is analytic (complex differentiable)",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"\oint_C f(z) dz = 0",
                "lean_expression": "contourIntegral C f = 0",
                "description": "Contour integral of f over C is zero",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall z \in U. |f(z)| < \infty",
                "lean_expression": "forall z : Complex, z in U -> Complex.abs (f z) < infinity",
                "description": "f is bounded on U",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"U × V",
                "lean_expression": "U × V",
                "description": "Product of complex domains",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"f is entire \land \mu\circ\delta = id",
                "lean_expression": "Entire f and mu >>= delta = id",
                "description": "f is entire with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: \mathbb{C}→\mathbb{C}. f^2 = id",
                "lean_expression": "Exists f : Complex -> Complex, f >> f = id",
                "description": "There exists an involution on complex plane",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall f,g \in H(U). type(f) = type(g)",
                "lean_expression": "forall f g : Complex -> Complex, type f = type g",
                "description": "All holomorphic functions have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"f has isolated zeros",
                "lean_expression": "HasIsolatedZeros f",
                "description": "f has isolated zeros",
                "promoted_atom": "ZWIND",
            },
        }
