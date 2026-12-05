"""
RepresentationTheory Discipline Register
Maps CLINK primitives to concepts in RepresentationTheory
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class RepresentationTheoryRegister(TemplateDisciplineRegister):
    """RepresentationTheory - Group representations and character theory"""
    
    @classmethod
    def get_name(cls):
        return "representation_theory"
    
    @classmethod
    def get_description(cls):
        return "Group representations and character theory"
    
    def to_lean_imports(self):
        return ["Mathlib.RepresentationTheory.Basic", "Mathlib.GroupTheory.Basic"]
    
    def to_lean_definitions(self):
        return """
variable {G : Type*} [Group G]
variable {K : Type*} [Field K]

def Representation (G : Type*) [Group G] (V : Type*) [AddCommGroup V] [Module K V] : Type* := G →* (V →L[K] V)
def Character (G : Type*) [Group G] (ρ : Representation G) : G → K := sorry
def Irreducible (ρ : Representation G) : Prop := sorry
def Faithful (ρ : Representation G) : Prop := sorry

"""
    
    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"dim(ρ) = n",
                "lean_expression": "FiniteDimensional.finrank ρ = n",
                "description": "Representation ρ has dimension n",
                "promoted_atom": None,
            },
            1: {
                "conventional_math": r"V \subseteq W",
                "lean_expression": "V \subseteq W",
                "description": "V is a subrepresentation of W",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"ρ \cong σ",
                "lean_expression": "ρ \equiv σ",
                "description": "ρ and σ are isomorphic representations",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"\neg(ρ = σ)",
                "lean_expression": "ρ != σ",
                "description": "ρ and σ are distinct representations",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"ρ is irreducible",
                "lean_expression": "Irreducible ρ",
                "description": "ρ is an irreducible representation",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"χ_ρ(g)",
                "lean_expression": "Character ρ g",
                "description": "Character of representation ρ at g",
                "promoted_atom": None,
            },
            6: {
                "conventional_math": r"\forall g \in G. |χ_ρ(g)| < \infty",
                "lean_expression": "forall g : G, Complex.abs (Character ρ g) < infinity",
                "description": "All character values have finite magnitude",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            7: {
                "conventional_math": r"ρ ⊕ σ",
                "lean_expression": "ρ ⊕ σ",
                "description": "Direct sum of representations",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
            8: {
                "conventional_math": r"ρ ⊗ σ is irreducible \land \mu\circ\delta = id",
                "lean_expression": "Irreducible (ρ ⊓ σ) and mu >>= delta = id",
                "description": "Tensor product is irreducible with Frobenius identity",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"\exists ρ: G→GL(V). ρ* = ρ",
                "lean_expression": "Exists ρ : G -> GL(V), ρ* = ρ",
                "description": "G has a self-dual representation",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            10: {
                "conventional_math": r"\forall ρ,σ \in Rep(G). type(ρ) = type(σ)",
                "lean_expression": "forall ρ σ : Rep(G), type ρ = type σ",
                "description": "All representations have the same type",
                "promoted_atom": None,
            },
            11: {
                "conventional_math": r"ρ is faithful",
                "lean_expression": "Faithful ρ",
                "description": "ρ is a faithful representation",
                "promoted_atom": "ZWIND",
            },
        }
