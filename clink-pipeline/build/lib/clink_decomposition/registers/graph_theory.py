"""
GraphTheory Discipline Register
Maps CLINK primitives to concepts in GraphTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class GraphTheoryRegister(TemplateDisciplineRegister):
    """GraphTheory - Graphs, vertices, edges, and graph properties"""
    
    @classmethod
    def get_name(cls):
        return "graph_theory"
    
    @classmethod
    def get_description(cls):
        return "Graphs, vertices, edges, and graph properties"
    
    def to_lean_imports(self):
        return ["Mathlib.Combinatorics.SimpleGraph.Basic", "Mathlib.Combinatorics.SimpleGraph.Degree"]
    
    def to_lean_definitions(self):
        return """
variable {V : Type*}

def Graph (V : Type*) (E : V → V → Prop) : Type* := SimpleGraph V

def Vertex (G : Graph V) : Type* := V
def Edge (G : Graph V) : V → V → Prop := G.Adj
def IsSimpleGraph (G : Graph V) : Prop := sorry
def IsConnected (G : Graph V) : Prop := sorry
def IsBipartite (G : Graph V) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"|V(G)| = n",
                "lean_expression": "Fintype.card (Vertex G) = n",
                "description": "Graph G has n vertices",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"H \subseteq G",
                "lean_expression": "H ⊆ G",
                "description": "H is a subgraph of G",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"G \cong H",
                "lean_expression": "G ∼ H",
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
                "lean_expression": "G ∪ H",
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
