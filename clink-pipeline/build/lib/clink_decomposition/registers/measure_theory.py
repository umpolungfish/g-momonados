"""
MeasureTheory Discipline Register
Maps CLINK primitives to concepts in MeasureTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class MeasureTheoryRegister(TemplateDisciplineRegister):
    """MeasureTheory - Measures, measurable sets, and integration"""
    
    @classmethod
    def get_name(cls):
        return "measure_theory"
    
    @classmethod
    def get_description(cls):
        return "Measures, measurable sets, and integration"
    
    def to_lean_imports(self):
        return ["Mathlib.MeasureTheory.Basic", "Mathlib.MeasureTheory.Measure.MeasureSpace"]
    
    def to_lean_definitions(self):
        return """
variable {X : Type*} [MeasurableSpace X]

def Measure (X : Type*) [MeasurableSpace X] : Type* := MeasureTheory.Measure X
def MeasurableSet (A : Set X) : Prop := MeasurableSet A

def IsCompleteMeasure (mu : Measure X) : Prop := sorry

def SigmaFinite (mu : Measure X) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"μ(X) = r",
                "lean_expression": "Measure.mu X = r",
                "description": "X has measure r",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"A \subseteq X",
                "lean_expression": "A \subseteq X",
                "description": "A is a subset of X",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"μ(A ∪ B) = μ(A) + μ(B)",
                "lean_expression": "Measure.mu (A ∪ B) = Measure.mu A + Measure.mu B",
                "description": "Measure is additive on disjoint sets",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(μ(A) = μ(B))",
                "lean_expression": "Measure.mu A != Measure.mu B",
                "description": "A and B have different measures",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"A is measurable",
                "lean_expression": "MeasurableSet A",
                "description": "A is a measurable set",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"∫_X f dμ = I",
                "lean_expression": "integral x in X, f x = I",
                "description": "Integral of f over X with respect to μ is I",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall A. μ(A) < \infty",
                "lean_expression": "forall A : Set X, MeasurableSet A -> Measure.mu A < infinity",
                "description": "All measurable sets have finite measure",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"X × Y",
                "lean_expression": "X × Y",
                "description": "Product measure space",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"μ is complete \land \mu\circ\δ = id",
                "lean_expression": "IsCompleteMeasure mu and mu >>= delta = id",
                "description": "μ is a complete measure with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: X→X. f_*μ = μ",
                "lean_expression": "Exists f : X -> X, Measure.map f mu = mu",
                "description": "μ is invariant under some transformation",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall A,B. type(μ(A)) = type(μ(B))",
                "lean_expression": "forall A B : Set X, type (Measure.mu A) = type (Measure.mu B)",
                "description": "All measures have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"μ is σ-finite",
                "lean_expression": "SigmaFinite mu",
                "description": "μ is σ-finite",
                "promoted_atom": "ZWIND",
            },
        }
