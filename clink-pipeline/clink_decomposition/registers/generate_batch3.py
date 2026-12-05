#!/usr/bin/env python3
"""
Batch 3 Discipline Generator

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


# Mappings for more Analysis disciplines
FUNCTIONAL_ANALYSIS_MAPPINGS = {
    0: {
        "conventional_math": r"dim(X) = \infty",
        "lean_expression": "InfiniteDimensional X",
        "description": "X is infinite-dimensional Banach space",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"M \subseteq X",
        "lean_expression": "M \u2286 X",
        "description": "M is a closed subspace of X",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"X \cong Y",
        "lean_expression": "X \u223c Y",
        "description": "X and Y are isometrically isomorphic",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(X = Y)",
        "lean_expression": "X != Y",
        "description": "X and Y are not isometrically isomorphic",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"T is bounded",
        "lean_expression": "IsBounded T",
        "description": "T is a bounded linear operator",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"||T|| = M",
        "lean_expression": "norm T = M",
        "description": "Operator norm of T is M",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall x \in X. ||x|| < \infty",
        "lean_expression": "forall x : X, norm x < infinity",
        "description": "All vectors in X have finite norm",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"X \oplus Y",
        "lean_expression": "X \u2295 Y",
        "description": "Direct sum of Banach spaces",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"T is compact \land \mu\circ\delta = id",
        "lean_expression": "IsCompactOperator T and mu >>= delta = id",
        "description": "T is a compact operator with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists T: X\to X. T^2 = I",
        "lean_expression": "Exists T : X -> X, T * T = LinearMap.id",
        "description": "X admits an involution operator",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall T,S \in B(X). type(T) = type(S)",
        "lean_expression": "forall T S : X ->L[K] X, type T = type S",
        "description": "All bounded operators have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"X is reflexive",
        "lean_expression": "IsReflexive X",
        "description": "X is a reflexive Banach space",
        "promoted_atom": "ZWIND",
    },
}


DIFFERENTIAL_EQUATIONS_MAPPINGS = {
    0: {
        "conventional_math": r"order(n) = k",
        "lean_expression": "order n = k",
        "description": "Differential equation has order k",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"u \in C^k",
        "lean_expression": "u \u2208 C^k",
        "description": "Solution u is k-times continuously differentiable",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"y' = f(t,y)",
        "lean_expression": "deriv y t = f t (y t)",
        "description": "First-order ODE",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(y1 = y2)",
        "lean_expression": "y1 != y2",
        "description": "y1 and y2 are distinct solutions",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"f is Lipschitz",
        "lean_expression": "IsLipschitz f",
        "description": "f is Lipschitz continuous",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"∫ f(t) dt = F(t) + C",
        "lean_expression": "integral t, f t = F t + C",
        "description": "Antiderivative of f is F + C",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall t \in [a,b]. |y(t)| < \infty",
        "lean_expression": "forall t in Set.Icc a b, norm (y t) < infinity",
        "description": "Solution is bounded on [a,b]",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"y'' + y = 0",
        "lean_expression": "deriv (deriv y) + y = 0",
        "description": "Simple harmonic oscillator equation",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"∃! y: y' = f(t,y) \land \mu\circ\delta = id",
        "lean_expression": "ExistsUnique y, deriv y = fun t => f t (y t) and mu >>= delta = id",
        "description": "Unique solution with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists L: X\to X. L^2 = I",
        "lean_expression": "Exists L : X -> X, L * L = LinearMap.id",
        "description": "X admits a symmetric operator",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall y1,y2. type(y1) = type(y2)",
        "lean_expression": "forall y1 y2, type y1 = type y2",
        "description": "All solutions have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"Equation is well-posed",
        "lean_expression": "IsWellPosed",
        "description": "The differential equation is well-posed",
        "promoted_atom": "ZWIND",
    },
}


DIFFERENTIAL_GEOMETRY_MAPPINGS = {
    0: {
        "conventional_math": r"dim(M) = n",
        "lean_expression": "dim M = n",
        "description": "Manifold M has dimension n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"U \subseteq M",
        "lean_expression": "U \u2286 M",
        "description": "U is a coordinate chart on M",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"M \cong N",
        "lean_expression": "M \u223c N",
        "description": "M and N are diffeomorphic",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(M = N)",
        "lean_expression": "M != N",
        "description": "M and N are not diffeomorphic",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"X is smooth vector field",
        "lean_expression": "IsSmoothVectorField X",
        "description": "X is a smooth vector field",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"∫_γ ω = W",
        "lean_expression": "integral γ, ω = W",
        "description": "Integral of ω over curve γ is W",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall p \in M. |T_p M| = dim(M)",
        "lean_expression": "forall p : M, FiniteDimensional.finrank (Tangent p) = dim M",
        "description": "All tangent spaces have dimension equal to manifold dimension",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"M × N",
        "lean_expression": "M \u00d7 N",
        "description": "Product manifold",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"M is orientable \land \mu\circ\δ = id",
        "lean_expression": "IsOrientable M and mu >>= delta = id",
        "description": "M is orientable with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: M→M. f^2 = id",
        "lean_expression": "Exists f : M -> M, f >> f = id",
        "description": "M admits an involution diffeomorphism",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall p,q \in M. type(p) = type(q)",
        "lean_expression": "forall p q : M, type p = type q",
        "description": "All points have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"M is compact",
        "lean_expression": "CompactSpace M",
        "description": "M is a compact manifold",
        "promoted_atom": "ZWIND",
    },
}


GRAPH_THEORY_MAPPINGS = {
    0: {
        "conventional_math": r"|V(G)| = n",
        "lean_expression": "Fintype.card (Vertex G) = n",
        "description": "Graph G has n vertices",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"H \subseteq G",
        "lean_expression": "H \u2286 G",
        "description": "H is a subgraph of G",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"G \cong H",
        "lean_expression": "G \u223c H",
        "description": "G and H are isomorphic graphs",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(G = H)",
        "lean_expression": "G != H",
        "description": "G and H are not isomorphic",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"G is simple",
        "lean_expression": "IsSimpleGraph G",
        "description": "G is a simple graph (no loops or multiple edges)",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"deg(v) = k",
        "lean_expression": "Graph.degree G v = k",
        "description": "Vertex v has degree k",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall v \in V. deg(v) < \infty",
        "lean_expression": "forall v : Vertex G, Graph.degree G v < infinity",
        "description": "All vertices have finite degree",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"G ∪ H",
        "lean_expression": "G \u222a H",
        "description": "Union of graphs G and H",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"G is connected \land \mu\circ\δ = id",
        "lean_expression": "Connected G and mu >>= delta = id",
        "description": "G is connected with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: V→V. f^2 = id",
        "lean_expression": "Exists f : Vertex G -> Vertex G, f >> f = id",
        "description": "G has an involution automorphism",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall v,w \in V. type(v) = type(w)",
        "lean_expression": "forall v w : Vertex G, type v = type w",
        "description": "All vertices have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"G is bipartite",
        "lean_expression": "IsBipartite G",
        "description": "G is a bipartite graph",
        "promoted_atom": "ZWIND",
    },
}


ORDER_THEORY_MAPPINGS = {
    0: {
        "conventional_math": r"|P| = n",
        "lean_expression": "Fintype.card P = n",
        "description": "Poset P has cardinality n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"a ≤ b",
        "lean_expression": "a \u2264 b",
        "description": "a is less than or equal to b",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"P \cong Q",
        "lean_expression": "P \u223c Q",
        "description": "P and Q are order-isomorphic",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(a = b)",
        "lean_expression": "a != b",
        "description": "a and b are distinct elements",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"P is a lattice",
        "lean_expression": "IsLattice P",
        "description": "P is a lattice (has meets and joins)",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"a ∨ b",
        "lean_expression": "a \u2228 b",
        "description": "Join of a and b",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall a,b \in P. a ∨ b ∈ P",
        "lean_expression": "forall a b : P, a \u2228 b in P",
        "description": "P is closed under joins",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"P × Q",
        "lean_expression": "P \u00d7 Q",
        "description": "Product order",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"P is complete \land \mu\circ\δ = id",
        "lean_expression": "IsCompleteLattice P and mu >>= delta = id",
        "description": "P is a complete lattice with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: P→P. f^2 = id",
        "lean_expression": "Exists f : P -> P, f >> f = id",
        "description": "P has an order involution",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall a,b \in P. type(a) = type(b)",
        "lean_expression": "forall a b : P, type a = type b",
        "description": "All elements have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"P is a total order",
        "lean_expression": "IsTotalOrder P",
        "description": "P is a total order",
        "promoted_atom": "ZWIND",
    },
}



def main():
    """Generate batch 3 of discipline register files"""
    
    output_dir = "/home/mrnob0dy666/imsgct/G-mOMonadOS/clink-pipeline/clink_decomposition/registers"
    
    disciplines = [
        {
            "file": "functional_analysis.py",
            "name": "functional_analysis",
            "display": "FunctionalAnalysis",
            "description": "Banach and Hilbert spaces, operators, and functional analysis",
            "imports": '["Mathlib.Analysis.NormedSpace.Basic", "Mathlib.Analysis.NormedSpace.OperatorNorm"]',
            "definitions": """variable {K : Type*} [NormedField K]
variable {X Y : Type*} [NormedAddCommGroup X] [NormedSpace K X] [NormedAddCommGroup Y] [NormedSpace K Y]

def IsBounded (T : X →L[K] Y) : Prop := sorry
def IsCompactOperator (T : X →L[K] Y) : Prop := sorry
def IsReflexive (X : Type*) [NormedAddCommGroup X] [NormedSpace K X] : Prop := sorry
""",
            "mappings": FUNCTIONAL_ANALYSIS_MAPPINGS,
        },
        {
            "file": "differential_equations.py",
            "name": "differential_equations",
            "display": "DifferentialEquations",
            "description": "Ordinary and partial differential equations",
            "imports": '["Mathlib.Analysis.Calculus.ODE.Basic", "Mathlib.Analysis.Calculus.Deriv.Basic"]',
            "definitions": """variable {α : Type*} [NormedAddCommGroup α] [NormedSpace ℝ α]

def IsLipschitz (f : ℝ → α) : Prop := sorry
def IsWellPosed (f : ℝ → α → α) : Prop := sorry
def odeSolution (f : ℝ → α → α) (y0 : α) : ℝ → α := sorry
""",
            "mappings": DIFFERENTIAL_EQUATIONS_MAPPINGS,
        },
        {
            "file": "differential_geometry.py",
            "name": "differential_geometry",
            "display": "DifferentialGeometry",
            "description": "Smooth manifolds, tangent spaces, and differential forms",
            "imports": '["Mathlib.Geometry.Manifold.Basic", "Mathlib.Geometry.Manifold.Tangent"]',
            "definitions": """variable {𝕜 : Type*} [NontriviallyNormedField 𝕜]
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace 𝕜 E]
variable {H : Type*} [TopologicalSpace H]
variable {M : Type*} [TopologicalSpace M] [ChartedSpace H 𝕜 M]

def dim (M : Type*) [TopologicalSpace M] [ChartedSpace H 𝕜 M] : ℕ := sorry
def IsSmoothVectorField (X : M → E) : Prop := sorry
def IsOrientable (M : Type*) [TopologicalSpace M] [ChartedSpace H 𝕜 M] : Prop := sorry
""",
            "mappings": DIFFERENTIAL_GEOMETRY_MAPPINGS,
        },
        {
            "file": "graph_theory.py",
            "name": "graph_theory",
            "display": "GraphTheory",
            "description": "Graphs, vertices, edges, and graph properties",
            "imports": '["Mathlib.Combinatorics.SimpleGraph.Basic", "Mathlib.Combinatorics.SimpleGraph.Degree"]',
            "definitions": """variable {V : Type*}

def Graph (V : Type*) (E : V → V → Prop) : Type* := SimpleGraph V

def Vertex (G : Graph V) : Type* := V
def Edge (G : Graph V) : V → V → Prop := G.Adj
def IsSimpleGraph (G : Graph V) : Prop := sorry
def IsConnected (G : Graph V) : Prop := sorry
def IsBipartite (G : Graph V) : Prop := sorry
""",
            "mappings": GRAPH_THEORY_MAPPINGS,
        },
        {
            "file": "order_theory.py",
            "name": "order_theory",
            "display": "OrderTheory",
            "description": "Partially ordered sets, lattices, and order properties",
            "imports": '["Mathlib.Order.Basic", "Mathlib.Order.Lattice"]',
            "definitions": """variable {α : Type*}

def IsLattice (α : Type*) [PartialOrder α] : Prop := sorry
def IsCompleteLattice (α : Type*) [PartialOrder α] : Prop := sorry
def IsTotalOrder (α : Type*) [PartialOrder α] : Prop := sorry
""",
            "mappings": ORDER_THEORY_MAPPINGS,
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
    print(f"📊 Total disciplines now: 30")


if __name__ == "__main__":
    main()
