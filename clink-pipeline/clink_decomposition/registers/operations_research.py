"""
OperationsResearch Discipline Register
Maps CLINK primitives to concepts in OperationsResearch
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class OperationsResearchRegister(TemplateDisciplineRegister):
    """OperationsResearch - Operations research, decision analysis, and optimization under constraints"""
    
    @classmethod
    def get_name(cls):
        return "operations_research"
    
    @classmethod
    def get_description(cls):
        return "Operations research, decision analysis, and optimization under constraints"
    
    def to_lean_imports(self):
        return ["Mathlib.Analysis.Convex.Basic", "Mathlib.Data.Real.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {P : Type*}

def Feasible (P : Type*) : Prop := sorry
def objective (P : Type*) : ℝ := sorry
def cost (x : P) : ℝ := sorry
def IsLP (P : Type*) : Prop := sorry
def IsOptimal (P : Type*) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(P) = n",
                "lean_expression": "dimension P = n",
                "description": "Problem P has dimension n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"x \in F",
                "lean_expression": "x ∈ F",
                "description": "Decision x is in feasible region F",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"P \cong Q",
                "lean_expression": "P ∼ Q",
                "description": "Problems P and Q are equivalent",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(x = y)",
                "lean_expression": "x != y",
                "description": "Decisions x and y are distinct",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"P is feasible",
                "lean_expression": "Feasible P",
                "description": "Problem P is feasible",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"obj(P) = c",
                "lean_expression": "objective P = c",
                "description": "Optimal objective value is c",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall x \in F. cost(x) < \infty",
                "lean_expression": "forall x in F, cost x < infinity",
                "description": "All feasible decisions have finite cost",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"P ⊕ Q",
                "lean_expression": "P ⊕ Q",
                "description": "Composition of problems",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"P is optimal \land \mu\circ\δ = id",
                "lean_expression": "IsOptimal P and mu >>= delta = id",
                "description": "P is optimal with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists f: P→P. f^2 = id",
                "lean_expression": "Exists f : P -> P, f >> f = id",
                "description": "Problem has an involution transformation",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall P,Q. type(P) = type(Q)",
                "lean_expression": "forall P Q, type P = type Q",
                "description": "All problems have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"P is LP problem",
                "lean_expression": "IsLP P",
                "description": "P is a linear programming problem",
                "promoted_atom": "ZWIND",
            },
        }
