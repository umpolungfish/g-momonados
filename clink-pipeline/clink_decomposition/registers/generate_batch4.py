#!/usr/bin/env python3
"""
Batch 4 Discipline Generator

Generates more discipline register files.
"""

import os


def format_promoted_atom(pa):
    """Format promoted atom value for Python code"""
    if pa is None:
        return "None"
    return f'"{pa}"'


def generate_discipline_file(discipline_name, display_name, description, lean_imports, lean_definitions, primitive_mappings):
    """
    Generate a discipline register file.
    """
    
    # Build the primitive mappings string
    mappings_str = ""
    for idx, mapping in primitive_mappings.items():
        cm = mapping['conventional_math']
        le = mapping['lean_expression']
        desc = mapping['description']
        pa = mapping.get('promoted_atom', None)
        
        mappings_str += f'''            {idx}: {{
                "conventional_math": r"{cm}",
                "lean_expression": "{le}",
                "description": "{desc}",
                "promoted_atom": {format_promoted_atom(pa)},
            }},
'''
    
    content = f'''"""
{display_name} Discipline Register
Maps CLINK primitives to concepts in {display_name}
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class {display_name.replace(" ", "").replace("-", "_").replace(" ", "")}Register(TemplateDisciplineRegister):
    """{display_name} - {description}"""
    
    @classmethod
    def get_name(cls):
        return "{discipline_name}"
    
    @classmethod
    def get_description(cls):
        return "{description}"
    
    def to_lean_imports(self):
        return {lean_imports}
    
    def to_lean_definitions(self):
        return """
{lean_definitions}
"""
    
    def get_primitive_mappings(self):
        return {{
{mappings_str}        }}
'''
    
    return content


# Mappings for remaining disciplines
LATTICE_THEORY_MAPPINGS = {
    0: {
        "conventional_math": r"|L| = n",
        "lean_expression": "Fintype.card L = n",
        "description": "Lattice L has cardinality n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"a \leq b",
        "lean_expression": "a \u2264 b",
        "description": "a is less than or equal to b",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"L \cong M",
        "lean_expression": "L \u223c M",
        "description": "L and M are lattice-isomorphic",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(a = b)",
        "lean_expression": "a != b",
        "description": "a and b are distinct elements",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"L is modular",
        "lean_expression": "IsModularLattice L",
        "description": "L is a modular lattice",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"a ∧ b",
        "lean_expression": "a \u2227 b",
        "description": "Meet of a and b",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall a,b \in L. \exists a∧b",
        "lean_expression": "forall a b : L, Exists meet : L, meet = a \u2227 b",
        "description": "All pairs have a meet",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"L × M",
        "lean_expression": "L \u00d7 M",
        "description": "Product lattice",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"L is distributive \land \mu\circ\δ = id",
        "lean_expression": "IsDistributiveLattice L and mu >>= delta = id",
        "description": "L is a distributive lattice with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: L→L. f^2 = id",
        "lean_expression": "Exists f : L -> L, f >> f = id",
        "description": "L has an involution",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall a,b \in L. type(a) = type(b)",
        "lean_expression": "forall a b : L, type a = type b",
        "description": "All elements have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"L is Boolean",
        "lean_expression": "IsBooleanLattice L",
        "description": "L is a Boolean lattice",
        "promoted_atom": "ZWIND",
    },
}


CODING_THEORY_MAPPINGS = {
    0: {
        "conventional_math": r"|C| = q^n",
        "lean_expression": "Fintype.card C = q ^ n",
        "description": "Code C has q^n codewords",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"C \subseteq F^n",
        "lean_expression": "C \u2286 F^n",
        "description": "C is a subset of F^n",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"C \cong D",
        "lean_expression": "C \u223c D",
        "description": "C and D are equivalent codes",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(C = D)",
        "lean_expression": "C != D",
        "description": "C and D are distinct codes",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"C is linear",
        "lean_expression": "IsLinear C",
        "description": "C is a linear code",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"d(C) = k",
        "lean_expression": "distance C = k",
        "description": "Minimum distance of C is k",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall c \in C. |c| < \infty",
        "lean_expression": "forall c : C, weight c < infinity",
        "description": "All codewords have finite weight",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"C ⊕ D",
        "lean_expression": "C \u2295 D",
        "description": "Direct sum of codes",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"C is perfect \land \mu\circ\δ = id",
        "lean_expression": "IsPerfect C and mu >>= delta = id",
        "description": "C is a perfect code with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: C→C. f^2 = id",
        "lean_expression": "Exists f : C -> C, f >> f = id",
        "description": "C has an involution",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall c,d \in C. type(c) = type(d)",
        "lean_expression": "forall c d : C, type c = type d",
        "description": "All codewords have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"C is self-dual",
        "lean_expression": "IsSelfDual C",
        "description": "C is a self-dual code",
        "promoted_atom": "ZWIND",
    },
}


CRYPTOGRAPHY_MAPPINGS = {
    0: {
        "conventional_math": r"|K| = 2^n",
        "lean_expression": "Fintype.card K = 2 ^ n",
        "description": "Keyspace K has 2^n elements",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"A \subseteq B",
        "lean_expression": "A \u2286 B",
        "description": "A is a subset of B",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"E \cong D",
        "lean_expression": "E \u223c D",
        "description": "E and D are equivalent cryptosystems",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(E = D)",
        "lean_expression": "E != D",
        "description": "E and D are distinct cryptosystems",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"E is secure",
        "lean_expression": "IsSecure E",
        "description": "E is a secure encryption scheme",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"P(break) < ε",
        "lean_expression": "Probability (Break E) < epsilon",
        "description": "Probability of breaking E is less than ε",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall k \in K. |k| = n",
        "lean_expression": "forall k : K, BitLength k = n",
        "description": "All keys have bit-length n",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"E ∘ D",
        "lean_expression": "E \u2218 D",
        "description": "Composition of encryption and decryption",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"E ∘ D = id \land \mu\circ\δ = id",
        "lean_expression": "E \u2218 D = id and mu >>= delta = id",
        "description": "Encryption and decryption compose to identity with Frobenius",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: K→K. f^2 = id",
        "lean_expression": "Exists f : K -> K, f >> f = id",
        "description": "Keyspace has an involution",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall k1,k2 \in K. type(k1) = type(k2)",
        "lean_expression": "forall k1 k2 : K, type k1 = type k2",
        "description": "All keys have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"E is perfect secrecy",
        "lean_expression": "IsPerfectSecrecy E",
        "description": "E provides perfect secrecy",
        "promoted_atom": "ZWIND",
    },
}


ALGORITHMS_MAPPINGS = {
    0: {
        "conventional_math": r"T(n) = O(f(n))",
        "lean_expression": "TimeComplexity n = O (f n)",
        "description": "Algorithm has time complexity O(f(n))",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"A \subseteq B",
        "lean_expression": "A \u2286 B",
        "description": "A is a subalgorithm of B",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"A ≡ B",
        "lean_expression": "A \u223c B",
        "description": "A and B are equivalent algorithms",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(A = B)",
        "lean_expression": "A != B",
        "description": "A and B are distinct algorithms",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"A is correct",
        "lean_expression": "IsCorrect A",
        "description": "Algorithm A is correct",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"A(x) = y",
        "lean_expression": "A x = y",
        "description": "Algorithm A on input x produces output y",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall x. |A(x)| < \infty",
        "lean_expression": "forall x, |A x| < infinity",
        "description": "Algorithm A produces finite outputs",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"A; B",
        "lean_expression": "A >> B",
        "description": "Sequential composition of A and B",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"A terminates \land \mu\circ\δ = id",
        "lean_expression": "Terminates A and mu >>= delta = id",
        "description": "Algorithm A terminates with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: A→A. f^2 = id",
        "lean_expression": "Exists f : A -> A, f >> f = id",
        "description": "A has an involution transformation",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall A,B. type(A) = type(B)",
        "lean_expression": "forall A B, type A = type B",
        "description": "All algorithms have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"A is optimal",
        "lean_expression": "IsOptimal A",
        "description": "Algorithm A is optimal",
        "promoted_atom": "ZWIND",
    },
}


OPTIMIZATION_MAPPINGS = {
    0: {
        "conventional_math": r"min f(x)",
        "lean_expression": "Minimize f",
        "description": "Minimize function f",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"x* \in S",
        "lean_expression": "x* \u2208 S",
        "description": "Optimal solution x* is in feasible set S",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"f \cong g",
        "lean_expression": "f \u223c g",
        "description": "f and g are equivalent objectives",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(x = y)",
        "lean_expression": "x != y",
        "description": "x and y are distinct solutions",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"f is convex",
        "lean_expression": "Convex f",
        "description": "f is a convex function",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"\nabla f(x) = 0",
        "lean_expression": "grad f x = 0",
        "description": "Gradient of f at x is zero",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall x \in S. |f(x)| < \infty",
        "lean_expression": "forall x in S, |f x| < infinity",
        "description": "Objective is bounded on feasible set",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"S × T",
        "lean_expression": "S \u00d7 T",
        "description": "Product of constraint sets",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"x* is global minimum \land \mu\circ\δ = id",
        "lean_expression": "IsGlobalMinimum x* and mu >>= delta = id",
        "description": "x* is a global minimum with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: S→S. f^2 = id",
        "lean_expression": "Exists f : S -> S, f >> f = id",
        "description": "Feasible set has an involution",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall x,y \in S. type(x) = type(y)",
        "lean_expression": "forall x y in S, type x = type y",
        "description": "All feasible points have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"Problem is convex",
        "lean_expression": "IsConvexProblem",
        "description": "The optimization problem is convex",
        "promoted_atom": "ZWIND",
    },
}


OPERATIONS_RESEARCH_MAPPINGS = {
    0: {
        "conventional_math": r"dim(P) = n",
        "lean_expression": "dimension P = n",
        "description": "Problem P has dimension n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"x \in F",
        "lean_expression": "x \u2208 F",
        "description": "Decision x is in feasible region F",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"P \cong Q",
        "lean_expression": "P \u223c Q",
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
        "lean_expression": "P \u2295 Q",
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



def main():
    """Generate batch 4 of discipline register files"""
    
    output_dir = "/home/mrnob0dy666/imsgct/G-mOMonadOS/clink-pipeline/clink_decomposition/registers"
    
    disciplines = [
        {
            "file": "lattice_theory.py",
            "name": "lattice_theory",
            "display": "LatticeTheory",
            "description": "Lattices, meets, joins, and lattice properties",
            "imports": '["Mathlib.Order.Lattice", "Mathlib.Order.Boolean"]',
            "definitions": """variable {L : Type*} [Lattice L]

def IsModularLattice (L : Type*) [Lattice L] : Prop := sorry
def IsDistributiveLattice (L : Type*) [Lattice L] : Prop := sorry
def IsBooleanLattice (L : Type*) [Lattice L] : Prop := sorry
""",
            "mappings": LATTICE_THEORY_MAPPINGS,
        },
        {
            "file": "coding_theory.py",
            "name": "coding_theory",
            "display": "CodingTheory",
            "description": "Error-correcting codes and coding theory",
            "imports": '["Mathlib.Data.Fintype.Basic", "Mathlib.Algebra.Module.LinearMap.Basic"]',
            "definitions": """variable {F : Type*} [Field F]
variable {n k : ℕ}

def LinearCode (F : Type*) [Field F] (n : ℕ) : Type* := Submodule F (Fin n -> F)
def distance (C : LinearCode F n) : ℕ := sorry
def weight (c : LinearCode F n) : ℕ := sorry
def IsLinear (C : LinearCode F n) : Prop := sorry
def IsPerfect (C : LinearCode F n) : Prop := sorry
def IsSelfDual (C : LinearCode F n) : Prop := sorry
""",
            "mappings": CODING_THEORY_MAPPINGS,
        },
        {
            "file": "cryptography.py",
            "name": "cryptography",
            "display": "Cryptography",
            "description": "Cryptographic protocols, encryption, and security",
            "imports": '["Mathlib.Data.Fintype.Basic", "Mathlib.Probability.Basic"]',
            "definitions": """variable {K M C : Type*}

def Encryption (K M C : Type*) : Type* := K -> M -> C
def Decryption (K C M : Type*) : Type* := K -> C -> M
def IsSecure (E : Encryption K M C) : Prop := sorry
def IsPerfectSecrecy (E : Encryption K M C) : Prop := sorry
def BitLength (k : K) : ℕ := sorry
""",
            "mappings": CRYPTOGRAPHY_MAPPINGS,
        },
        {
            "file": "algorithms.py",
            "name": "algorithms",
            "display": "Algorithms",
            "description": "Algorithms, complexity, and computational procedures",
            "imports": '["Mathlib.Data.Nat.Basic", "Mathlib.Algebra.Function.Basic"]',
            "definitions": """variable {α β : Type*}

def TimeComplexity (A : α -> β) : ℕ -> ℕ := sorry
def IsCorrect (A : α -> β) (P : α -> β -> Prop) : Prop := sorry
def Terminates (A : α -> β) : Prop := sorry
def IsOptimal (A : α -> β) : Prop := sorry
""",
            "mappings": ALGORITHMS_MAPPINGS,
        },
        {
            "file": "optimization.py",
            "name": "optimization",
            "display": "Optimization",
            "description": "Mathematical optimization and optimization theory",
            "imports": '["Mathlib.Analysis.Convex.Basic", "Mathlib.Analysis.Convex.Function"]',
            "definitions": """variable {α : Type*} [InnerProductSpace α ℝ]

def Convex (f : α -> ℝ) : Prop := sorry
def Minimize (f : α -> ℝ) : α := sorry
def grad (f : α -> ℝ) (x : α) : α := sorry
def IsGlobalMinimum (x : α) (f : α -> ℝ) : Prop := sorry
def IsConvexProblem (f : α -> ℝ) (S : Set α) : Prop := sorry
""",
            "mappings": OPTIMIZATION_MAPPINGS,
        },
        {
            "file": "operations_research.py",
            "name": "operations_research",
            "display": "OperationsResearch",
            "description": "Operations research, decision analysis, and optimization under constraints",
            "imports": '["Mathlib.Analysis.Convex.Basic", "Mathlib.Data.Real.Basic"]',
            "definitions": """variable {P : Type*}

def Feasible (P : Type*) : Prop := sorry
def objective (P : Type*) : ℝ := sorry
def cost (x : P) : ℝ := sorry
def IsLP (P : Type*) : Prop := sorry
def IsOptimal (P : Type*) : Prop := sorry
""",
            "mappings": OPERATIONS_RESEARCH_MAPPINGS,
        },
    ]
    
    for disc in disciplines:
        content = generate_discipline_file(
            disc["name"],
            disc["display"],
            disc["description"],
            disc["imports"],
            disc["definitions"],
            disc["mappings"]
        )
        
        filepath = os.path.join(output_dir, disc["file"])
        with open(filepath, 'w') as f:
            f.write(content)
        
        print(f"✅ Generated: {filepath}")
    
    print(f"\n✅ Generated {len(disciplines)} new discipline files")
    print(f"📊 Total disciplines now: 35")


if __name__ == "__main__":
    main()
