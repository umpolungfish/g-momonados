#!/usr/bin/env python3
"""
Batch 2 Discipline Generator

Generates the next set of discipline register files.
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


# Mappings for Algebra disciplines
REPRESENTATION_THEORY_MAPPINGS = {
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
        "lean_expression": "ρ \u2295 σ",
        "description": "Direct sum of representations",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"ρ ⊗ σ is irreducible \land \mu\circ\delta = id",
        "lean_expression": "Irreducible (ρ \u2293 σ) and mu >>= delta = id",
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


COMMUTATIVE_ALGEBRA_MAPPINGS = {
    0: {
        "conventional_math": r"dim(R) = n",
        "lean_expression": "KrullDim R = n",
        "description": "Ring R has Krull dimension n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"I \subseteq J",
        "lean_expression": "I \subseteq J",
        "description": "I is a subideal of J",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"R/I \cong S",
        "lean_expression": "R / I \equiv S",
        "description": "R modulo I is isomorphic to S",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(I = J)",
        "lean_expression": "I != J",
        "description": "Ideals I and J are distinct",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"R is Noetherian",
        "lean_expression": "IsNoetherian R",
        "description": "R is a Noetherian ring",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"I + J",
        "lean_expression": "I + J",
        "description": "Sum of ideals I and J",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall I \subseteq R. I is finitely generated",
        "lean_expression": "forall I : Ideal R, Finite I",
        "description": "All ideals of R are finitely generated",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"I ∩ J",
        "lean_expression": "I \u2229 J",
        "description": "Intersection of ideals I and J",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"R is integral domain \land \mu\circ\delta = id",
        "lean_expression": "IsIntegralDomain R and mu >>= delta = id",
        "description": "R is an integral domain with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: R→R. f^2 = id",
        "lean_expression": "Exists f : R -> R, f >> f = id",
        "description": "R has an involution",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall a,b \in R. type(a) = type(b)",
        "lean_expression": "forall a b : R, type a = type b",
        "description": "All elements of R have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"R is local ring",
        "lean_expression": "IsLocalRing R",
        "description": "R is a local ring",
        "promoted_atom": "ZWIND",
    },
}


HOMOLOGICAL_ALGEBRA_MAPPINGS = {
    0: {
        "conventional_math": r"H_n(C) = 0",
        "lean_expression": "Homology C n = 0",
        "description": "The n-th homology of complex C is trivial",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"C' \subseteq C",
        "lean_expression": "C' \subseteq C",
        "description": "C' is a subcomplex of C",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"C ≅ D",
        "lean_expression": "C \equiv D",
        "description": "C and D are chain homotopic",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(C = D)",
        "lean_expression": "C != D",
        "description": "Complexes C and D are distinct",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"f is chain map",
        "lean_expression": "IsChainMap f",
        "description": "f is a chain map",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"H_n(f): H_n(C)→H_n(D)",
        "lean_expression": "Homology.map f n",
        "description": "Induced map on homology",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall n. dim(H_n(C)) < \infty",
        "lean_expression": "forall n, FiniteDimensional (Homology C n)",
        "description": "All homology groups have finite dimension",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"C ⊕ D",
        "lean_expression": "C \u2295 D",
        "description": "Direct sum of chain complexes",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"C is exact \land \mu\circ\delta = id",
        "lean_expression": "IsExact C and mu >>= delta = id",
        "description": "C is an exact complex with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: C→C. f^2 = id",
        "lean_expression": "Exists f : C -> C, f >> f = id",
        "description": "C has an involution chain map",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall C,D. type(H_n(C)) = type(H_n(D))",
        "lean_expression": "forall C D, type (Homology C n) = type (Homology D n)",
        "description": "All homology groups have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"C is projective resolution",
        "lean_expression": "IsProjectiveResolution C",
        "description": "C is a projective resolution",
        "promoted_atom": "ZWIND",
    },
}


COMPLEX_ANALYSIS_MAPPINGS = {
    0: {
        "conventional_math": r"dim(H) = n",
        "lean_expression": "FiniteDimensional.finrank H = n",
        "description": "Space of holomorphic functions H has dimension n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"U \subseteq \mathbb{C}",
        "lean_expression": "U \subseteq Complex",
        "description": "U is a subset of the complex plane",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"f: U→V is biholomorphic",
        "lean_expression": "Biholomorphic f",
        "description": "f is a biholomorphism between U and V",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(f = g)",
        "lean_expression": "f != g",
        "description": "f and g are distinct holomorphic functions",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"f is analytic",
        "lean_expression": "Differentiable Complex f",
        "description": "f is analytic (complex differentiable)",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"\oint_C f(z) dz = 0",
        "lean_expression": "contourIntegral C f = 0",
        "description": "Contour integral of f over C is zero",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall z \in U. |f(z)| < \infty",
        "lean_expression": "forall z : Complex, z in U -> Complex.abs (f z) < infinity",
        "description": "f is bounded on U",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"U × V",
        "lean_expression": "U \u00d7 V",
        "description": "Product of complex domains",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"f is entire \land \mu\circ\delta = id",
        "lean_expression": "Entire f and mu >>= delta = id",
        "description": "f is entire with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: \mathbb{C}→\mathbb{C}. f^2 = id",
        "lean_expression": "Exists f : Complex -> Complex, f >> f = id",
        "description": "There exists an involution on complex plane",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall f,g \in H(U). type(f) = type(g)",
        "lean_expression": "forall f g : Complex -> Complex, type f = type g",
        "description": "All holomorphic functions have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"f has isolated zeros",
        "lean_expression": "HasIsolatedZeros f",
        "description": "f has isolated zeros",
        "promoted_atom": "ZWIND",
    },
}


MEASURE_THEORY_MAPPINGS = {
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
        "lean_expression": "Measure.mu (A \u222a B) = Measure.mu A + Measure.mu B",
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
        "lean_expression": "X \u00d7 Y",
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



def main():
    """Generate next batch of discipline register files"""
    
    output_dir = "/home/mrnob0dy666/imsgct/G-mOMonadOS/clink-pipeline/clink_decomposition/registers"
    
    disciplines = [
        {
            "file": "representation_theory.py",
            "name": "representation_theory",
            "display": "RepresentationTheory",
            "description": "Group representations and character theory",
            "imports": '["Mathlib.RepresentationTheory.Basic", "Mathlib.GroupTheory.Basic"]',
            "definitions": """variable {G : Type*} [Group G]
variable {K : Type*} [Field K]

def Representation (G : Type*) [Group G] (V : Type*) [AddCommGroup V] [Module K V] : Type* := G →* (V →L[K] V)
def Character (G : Type*) [Group G] (ρ : Representation G) : G → K := sorry
def Irreducible (ρ : Representation G) : Prop := sorry
def Faithful (ρ : Representation G) : Prop := sorry
""",
            "mappings": REPRESENTATION_THEORY_MAPPINGS,
        },
        {
            "file": "commutative_algebra.py",
            "name": "commutative_algebra",
            "display": "CommutativeAlgebra",
            "description": "Commutative rings, ideals, and modules",
            "imports": '["Mathlib.RingTheory.Basic", "Mathlib.RingTheory.Ideal.Basic"]',
            "definitions": """variable {R : Type*} [CommRing R]

def KrullDim (R : Type*) [CommRing R] : WithTop ℕ := sorry
def IsNoetherian (R : Type*) [CommRing R] : Prop := sorry
def IsIntegralDomain (R : Type*) [Ring R] : Prop := sorry
def IsLocalRing (R : Type*) [CommRing R] : Prop := sorry
""",
            "mappings": COMMUTATIVE_ALGEBRA_MAPPINGS,
        },
        {
            "file": "homological_algebra.py",
            "name": "homological_algebra",
            "display": "HomologicalAlgebra",
            "description": "Homology, cohomology, and derived functors",
            "imports": '["Mathlib.Homology.Basic", "Mathlib.CategoryTheory.Homology"]',
            "definitions": """variable {C : Type*} [Category C]

def Homology (C : Type*) [Category C] (n : ℕ) : C := sorry
def IsChainMap (f : C → C) : Prop := sorry
def IsExact (C : Type*) [Category C] : Prop := sorry
def IsProjectiveResolution (C : Type*) [Category C] : Prop := sorry
""",
            "mappings": HOMOLOGICAL_ALGEBRA_MAPPINGS,
        },
        {
            "file": "complex_analysis.py",
            "name": "complex_analysis",
            "display": "ComplexAnalysis",
            "description": "Holomorphic functions, contour integration, and complex dynamics",
            "imports": '["Mathlib.Analysis.Complex.Basic", "Mathlib.Analysis.Complex.ContourIntegral"]',
            "definitions": """variable {U : Set Complex}

def Biholomorphic (f : Complex → Complex) : Prop := sorry
def Entire (f : Complex → Complex) : Prop := sorry
def contourIntegral (C : Path Complex) (f : Complex → Complex) : Complex := sorry
def HasIsolatedZeros (f : Complex → Complex) : Prop := sorry
""",
            "mappings": COMPLEX_ANALYSIS_MAPPINGS,
        },
        {
            "file": "measure_theory.py",
            "name": "measure_theory",
            "display": "MeasureTheory",
            "description": "Measures, measurable sets, and integration",
            "imports": '["Mathlib.MeasureTheory.Basic", "Mathlib.MeasureTheory.Measure.MeasureSpace"]',
            "definitions": """variable {X : Type*} [MeasurableSpace X]

def Measure (X : Type*) [MeasurableSpace X] : Type* := MeasureTheory.Measure X
def MeasurableSet (A : Set X) : Prop := MeasurableSet A

def IsCompleteMeasure (mu : Measure X) : Prop := sorry

def SigmaFinite (mu : Measure X) : Prop := sorry
""",
            "mappings": MEASURE_THEORY_MAPPINGS,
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
    print(f"📊 Total disciplines now: {len(disciplines) + 20}")


if __name__ == "__main__":
    main()
