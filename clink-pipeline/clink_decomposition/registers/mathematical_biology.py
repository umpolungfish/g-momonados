"""
MathematicalBiology Discipline Register
Maps CLINK primitives to concepts in MathematicalBiology
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class MathematicalBiologyRegister(TemplateDisciplineRegister):
    """MathematicalBiology - Population dynamics, epidemiological models, and biological pattern formation"""

    @classmethod
    def get_name(cls):
        return "mathematical_biology"

    @classmethod
    def get_description(cls):
        return "Population dynamics, epidemiological models, and biological pattern formation"

    def to_lean_imports(self):
        return ["Mathlib.Analysis.Calculus.FDeriv.Basic", "Mathlib.LinearAlgebra.Eigenspace.Basic"]

    def to_lean_definitions(self):
        return """
-- Mathematical biology definitions for CLINK decomposition

variable {S : Type*} [NormedAddCommGroup S] [NormedSpace ℝ S]

def PopulationModel (f : S → S) : Prop := sorry
def ReproductionNumber (R₀ : ℝ) : Prop := R₀ > 0
def SIRSModel (S I R : ℝ) : Prop := sorry
def StableEndemic (f : S → S) (x : S) : Prop := sorry
def TravelingWave (u : (ℝ × ℝ) → ℝ) : Prop := sorry

"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"N(t) population state",
                "lean_expression": "N : ℝ → ℝ≥0",
                "description": "Time-dependent population state",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            1: {
                "conventional_math": r"dN/dt = f(N, t) growth law",
                "lean_expression": "N' = f N t",
                "description": "Growth law governing the population",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"N → K carrying-capacity flow",
                "lean_expression": "Tendsto N atTop (nhds K)",
                "description": "Approach to carrying capacity direction",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r" species do not coexist",
                "lean_expression": "¬Coexist sp₁ sp₂",
                "description": "Species exclusion / non-coexistence",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"(S, I, R) compartment vector",
                "lean_expression": "S × I × R compartments",
                "description": "Compartmental model state",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"R₀ > 1 threshold",
                "lean_expression": "ReproductionNumber R₀",
                "description": "Basic reproduction number threshold",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            6: {
                "conventional_math": r"x₀ initial condition",
                "lean_expression": "x₀ ∈ S",
                "description": "Initial population vector",
                "promoted_atom": "HOLOBOUND",
            },
            7: {
                "conventional_math": r" payload of subpopulations",
                "lean_expression": "SubPopulation family",
                "description": "Family of interacting subpopulations",
                "promoted_atom": "ZWIND",
            },
            8: {
                "conventional_math": r"\\xi → ∞ ∧ μ∘δ = id",
                "lean_expression": "IsFrobeniusCarrier ∧ mu >>= delta = id",
                "description": "Population self-consistency: Frobenius identity on the dynamical model closure",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"N = 0 extinction",
                "lean_expression": "N = 0",
                "description": "Extinction state",
                "promoted_atom": "PM_Z2",
            },
            10: {
                "conventional_math": r"single species",
                "lean_expression": "Card species = 1",
                "description": "Single-species model",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            11: {
                "conventional_math": r"∫₀^T N dt total exposure",
                "lean_expression": "∫ t in 0..T, N t",
                "description": "Cumulative exposure integral over the window",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
        }
