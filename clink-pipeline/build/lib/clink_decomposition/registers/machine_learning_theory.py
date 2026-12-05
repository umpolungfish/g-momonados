"""
MachineLearningTheory Discipline Register
Maps CLINK primitives to concepts in MachineLearningTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class MachineLearningTheoryRegister(TemplateDisciplineRegister):
    """MachineLearningTheory - PAC learning, generalization bounds, optimization landscapes, and approximation theory"""

    @classmethod
    def get_name(cls):
        return "machine_learning_theory"

    @classmethod
    def get_description(cls):
        return "PAC learning, generalization bounds, optimization landscapes, and approximation theory"

    def to_lean_imports(self):
        return ["Mathlib.Probability.Distributions.Uniform", "Mathlib.Analysis.Calculus.FDeriv.Basic"]

    def to_lean_definitions(self):
        return """
-- Machine learning theory definitions for CLINK decomposition

variable {X Y : Type*} [MetricSpace X]

def HypothesisClass (H : Set (X → Y)) : Prop := sorry
def PACLearnable (H : Set (X → Y)) : Prop := sorry
def VCDimension (H : Set (X → Y)) : ℕ := sorry
def GeneralizationBound (ε δ : ℝ) : Prop := sorry
def EmpiricalRisk (L : Y → Y → ℝ≥0) (h : X → Y) : ℝ≥0 := sorry
def GradientDescent (L : ℝ → ℝ) (η : ℝ) : ℕ → ℝ := sorry

"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"h ∈ H hypothesis",
                "lean_expression": "h ∈ HypothesisClass",
                "description": "Hypothesis drawn from the class",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            1: {
                "conventional_math": r"loss ℓ(h(x), y) surface",
                "lean_expression": "EmpiricalRisk L h",
                "description": "Loss surface over samples",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"θ_{t+1} = θ_t − η∇L",
                "lean_expression": "GradientDescent L η steps",
                "description": "Gradient-flow optimization direction",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"h₁ ≠ h₂ hypotheses differ",
                "lean_expression": "h₁ ≠ h₂ on some sample x",
                "description": "Hypotheses distinguish on a sample point",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"sample (x_i, y_i) pairs",
                "lean_expression": "Sample pair family",
                "description": "Training sample pairing",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"sup_{h∈H} |gen| ≤ ε",
                "lean_expression": "GeneralizationBound ε δ on sup",
                "description": "Uniform generalization bound",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            6: {
                "conventional_math": r"distribution 𝒟 on X·Y",
                "lean_expression": "𝒟 ∈ ProbabilityMeasure (X × Y)",
                "description": "Data distribution over labeled points",
                "promoted_atom": "HOLOBOUND",
            },
            7: {
                "conventional_math": r"{h_i} hypothesis family",
                "lean_expression": "Hypothesis family",
                "description": "Hypothesis family / version space",
                "promoted_atom": "ZWIND",
            },
            8: {
                "conventional_math": r"\\xi → ∞ ∧ μ∘δ = id",
                "lean_expression": "IsFrobeniusCarrier ∧ mu >>= delta = id",
                "description": "Generalization self-consistency: Frobenius identity on the learner closure",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"~ ∃ consistent h (realizable)",
                "lean_expression": "¬∃ h, ∀ i, h x_i = y_i",
                "description": "No consistent hypothesis in the class",
                "promoted_atom": "PM_Z2",
            },
            10: {
                "conventional_math": r"|H| = 1 finite class singleton",
                "lean_expression": "Nat.card H = 1",
                "description": "Singleton hypothesis class",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            11: {
                "conventional_math": r"VC dim (H) shatter count",
                "lean_expression": "VCDimension H",
                "description": "VC dimension as maximal shattered-set count",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
        }
