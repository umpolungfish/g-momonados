"""
HarmonicAnalysis Discipline Register
Maps CLINK primitives to concepts in HarmonicAnalysis
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class HarmonicAnalysisRegister(TemplateDisciplineRegister):
    """HarmonicAnalysis - Fourier analysis, wavelets, and harmonic functions"""
    
    @classmethod
    def get_name(cls):
        return "harmonic_analysis"
    
    @classmethod
    def get_description(cls):
        return "Fourier analysis, wavelets, and harmonic functions"
    
    def to_lean_imports(self):
        return ["Mathlib.Analysis.Fourier.Basic", "Mathlib.MeasureTheory.Function.LpSpace"]
    
    def to_lean_definitions(self):
        return """
variable {n : ℕ} (f g : ℝ → ℂ)

def FourierTransform (f : ℝ → ℂ) (ξ : ℝ) : ℂ := sorry
def IsPeriodic (f : ℝ → ℂ) : Prop := sorry
def IsSchwartzClass (f : ℝ → ℂ) : Prop := sorry
def FourierInversion (f : ℝ → ℂ) : Prop := sorry
def PlancherelTheorem (f : ℝ → ℂ) : Prop := sorry

def SmoothFunctions (M : Type*) : Type* := sorry
def Lp (p : ℕ) (M : Type*) : Type* := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"L^2(S^1)",
                "lean_expression": "Lp 2 (Circle)",
                "description": "Space of square-integrable functions on the circle",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"C^∞(ℝ) ⊆ L^2(ℝ)",
                "lean_expression": "SmoothFunctions ℝ ⊆ Lp 2 ℝ",
                "description": "Smooth functions are a subset of square-integrable functions",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"f ≃ \hat{f}",
                "lean_expression": "f ↔ FourierTransform f",
                "description": "f and its Fourier transform are equivalent",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(f = g)",
                "lean_expression": "f != g",
                "description": "f and g are distinct functions",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"f is periodic",
                "lean_expression": "IsPeriodic f",
                "description": "f is a periodic function",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"\hat{f}(ξ) = ∫ f(x) e^{-2πiξx} dx",
                "lean_expression": "FourierTransform f ξ = ∫ x, f x * Complex.exp (-2 * Complex.I * Complex.pi * ξ * x)",
                "description": "Fourier transform definition",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀f ∈ L^2. ||f||_2 = ||\hat{f}||_2",
                "lean_expression": "forall f : Lp 2 ℝ, norm f 2 = norm (FourierTransform f) 2",
                "description": "Plancherel identity - L^2 norm is preserved",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"L^2(ℝ) ⊕ L^2(ℝ)",
                "lean_expression": "Lp 2 ℝ ⊕ Lp 2 ℝ",
                "description": "Direct sum of L^2 spaces",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"Fourier inversion holds \land μ∘δ = id",
                "lean_expression": "FourierInversion f and mu >>= delta = id",
                "description": "Fourier inversion theorem holds with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃f: f = \hat{f}",
                "lean_expression": "Exists f, f = FourierTransform f",
                "description": "There exists a self-Fourier function",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀f,g ∈ L^2. type(f) = type(g)",
                "lean_expression": "forall f g : Lp 2 ℝ, type f = type g",
                "description": "All L^2 functions have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"f is Schwartz class",
                "lean_expression": "IsSchwartzClass f",
                "description": "f is a Schwartz class function",
                "promoted_atom": "ZWIND",
            },
        }
