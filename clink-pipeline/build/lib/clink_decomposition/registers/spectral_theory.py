"""
SpectralTheory Discipline Register
Maps CLINK primitives to concepts in SpectralTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class SpectralTheoryRegister(TemplateDisciplineRegister):
    """SpectralTheory - Spectra, eigenvalues, and spectral analysis of operators"""
    
    @classmethod
    def get_name(cls):
        return "spectral_theory"
    
    @classmethod
    def get_description(cls):
        return "Spectra, eigenvalues, and spectral analysis of operators"
    
    def to_lean_imports(self):
        return ["Mathlib.Analysis.NormedSpace.Spectrum", "Mathlib.Analysis.InnerProductSpace.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {𝕜 : Type*} [NontriviallyNormedField 𝕜]
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace 𝕜 H] [CompleteSpace H]
variable (T : H →L[𝕜] H)

def Spectrum (T : H →L[𝕜] H) : Set 𝕜 := sorry
def PointSpectrum (T : H →L[𝕜] H) : Set 𝕜 := sorry
def IsDiscrete (S : Set 𝕜) : Prop := sorry
def TensorProduct (T S : H →L[𝕜] H) : (H ⊗ H) →L[𝕜] (H ⊗ H) := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"λ ∈ σ(T)",
                "lean_expression": "λ ∈ Spectrum T",
                "description": "λ is in the spectrum of T",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"σ(T) ⊆ ℂ",
                "lean_expression": "Spectrum T ⊆ ℂ",
                "description": "Spectrum of T is a subset of complex numbers",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"σ(T) = σ(S)",
                "lean_expression": "Spectrum T = Spectrum S",
                "description": "T and S have the same spectrum",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"¬(0 ∈ σ(T))",
                "lean_expression": "0 ∉ Spectrum T",
                "description": "0 is not in the spectrum (T is invertible)",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"σ(T) ⊆ ℝ",
                "lean_expression": "Spectrum T ⊆ ℝ",
                "description": "T has real spectrum",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"T* = λT",
                "lean_expression": "Adjoint T = λ • T",
                "description": "T is a scalar multiple of its adjoint",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"∀T. |σ(T)| < ∞",
                "lean_expression": "forall T, Fintype.card (Spectrum T) < ∞",
                "description": "All operators have finite spectrum",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"T ⊗ S",
                "lean_expression": "T ⊗ S",
                "description": "Tensor product of operators",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"σ(T) = σ_p(T) \land μ∘δ = id",
                "lean_expression": "Spectrum T = PointSpectrum T and mu >>= delta = id",
                "description": "T has pure point spectrum with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"∃λ ∈ σ(T). λ^2 = 1",
                "lean_expression": "Exists λ ∈ Spectrum T, λ ^ 2 = 1",
                "description": "There exists an eigenvalue that is ±1",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"∀T. type(σ(T)) = type(σ(S))",
                "lean_expression": "forall T, type (Spectrum T) = type (Spectrum S)",
                "description": "All spectra have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"Spectrum is discrete",
                "lean_expression": "IsDiscrete (Spectrum T)",
                "description": "T has discrete spectrum",
                "promoted_atom": "ZWIND",
            },
        }
