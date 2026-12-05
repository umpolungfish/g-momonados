#!/usr/bin/env python3
"""
Mass Discipline Generator

Generates discipline register files for multiple mathematical disciplines at once.
Each discipline follows the template pattern and provides mappings for all 12 CLINK primitives.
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


class {display_name.replace(" ", "").replace("-", "_")}Register(TemplateDisciplineRegister):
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


# Predefined mappings for different discipline types

NUMBER_THEORY_MAPPINGS = {
    0: {
        "conventional_math": r"|O_K| = \infty",
        "lean_expression": "Infinite (Ring.card (IntegralClosure K))",
        "description": "Ring of integers has infinite cardinality",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"K \subseteq L",
        "lean_expression": "K \subseteq L",
        "description": "K is a subfield of L",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"K \cong L",
        "lean_expression": "K \equiv L",
        "description": "K and L are isomorphic number fields",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(p \sim q)",
        "lean_expression": "p != q",
        "description": "Primes p and q are distinct",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"p is prime",
        "lean_expression": "Prime p",
        "description": "p is a prime number",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"a \equiv b \ (mod\ m)",
        "lean_expression": "a \u2261 b [ZMOD m]",
        "description": "a is congruent to b modulo m",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall n \in \mathbb{Z}. |n| < \infty",
        "lean_expression": "forall n : Int, Int.natAbs n < infinity",
        "description": "All integers have finite absolute value",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"\mathbb{Z} \oplus \mathbb{N}",
        "lean_expression": "Int \u2295 Nat",
        "description": "Direct sum of integers and naturals",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"O_K is a ring \land \mu\circ\delta = id",
        "lean_expression": "IsRing (IntegralClosure K) and mu >>= delta = id",
        "description": "Ring of integers satisfies Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists u \in O_K. u is unit",
        "lean_expression": "Exists u : IntegralClosure K, IsUnit u",
        "description": "Ring of integers has units",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall a,b \in \mathbb{Z}. type(a) = type(b)",
        "lean_expression": "forall a b : Int, type a = type b",
        "description": "All integers have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"Fermat Last Theorem",
        "lean_expression": "FermatLastTheorem",
        "description": "Fermat Last Theorem holds",
        "promoted_atom": "ZWIND",
    },
}


LINEAR_ALGEBRA_MAPPINGS = {
    0: {
        "conventional_math": r"dim(V) = n",
        "lean_expression": "FiniteDimensional.finrank V = n",
        "description": "Vector space V has dimension n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"W \leq V",
        "lean_expression": "W <= V",
        "description": "W is a subspace of V",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"W \oplus U = V",
        "lean_expression": "W \u2295 U = V",
        "description": "V is the direct sum of W and U",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(W = U)",
        "lean_expression": "W != U",
        "description": "Subspaces W and U are distinct",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"T is linear",
        "lean_expression": "IsLinear T",
        "description": "T is a linear transformation",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"ker(T) = {0}",
        "lean_expression": "LinearMap.ker T = Bot.bot",
        "description": "T is injective trivial kernel",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall v \in V. |v| < \infty",
        "lean_expression": "forall v : V, norm v < infinity",
        "description": "All vectors have finite norm",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"V \oplus W",
        "lean_expression": "V \u2295 W",
        "description": "Direct sum of vector spaces",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"det(T) != 0 \land \mu\circ\delta = id",
        "lean_expression": "LinearMap.det T != 0 and mu >>= delta = id",
        "description": "T is invertible with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists T: V->V. T^2 = I",
        "lean_expression": "Exists T : V -> V, T * T = LinearMap.id",
        "description": "V admits an involution",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall v,w \in V. type(v) = type(w)",
        "lean_expression": "forall v w : V, type v = type w",
        "description": "All vectors have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"B is a basis",
        "lean_expression": "IsBasis B",
        "description": "B is a basis for V",
        "promoted_atom": "ZWIND",
    },
}


TOPOLOGY_MAPPINGS = {
    0: {
        "conventional_math": r"dim(X) = n",
        "lean_expression": "TopologicalSpace.dim X = n",
        "description": "Topological space X has dimension n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"U \subseteq X",
        "lean_expression": "U \subseteq X",
        "description": "U is a subset of X",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"X \approx Y",
        "lean_expression": "X \u2248 Y",
        "description": "X and Y are homeomorphic",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(X = Y)",
        "lean_expression": "X != Y",
        "description": "X and Y are not homeomorphic",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"X is Hausdorff",
        "lean_expression": "T2Space X",
        "description": "X is a Hausdorff space",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"X is compact",
        "lean_expression": "CompactSpace X",
        "description": "X is a compact space",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall x \in X. |U(x)| = aleph0",
        "lean_expression": "forall x : X, x = top or Exists U : Set X, U in Nhds x and Infinite U",
        "description": "Every point has infinite neighborhood basis",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"X x Y",
        "lean_expression": "X \u00d7 Y",
        "description": "Product topology on X x Y",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"pi1(X) = 1 \land \mu\circ\delta = id",
        "lean_expression": "pi1 X = Unit and mu >>= delta = id",
        "description": "X is simply connected with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: X->X. f^2 = id",
        "lean_expression": "Exists f : X -> X, Continuous f and f >> f = id",
        "description": "X has a continuous involution",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall x,y \in X. type(x) = type(y)",
        "lean_expression": "forall x y : X, type x = type y",
        "description": "All points have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"X is connected",
        "lean_expression": "ConnectedSpace X",
        "description": "X is a connected space",
        "promoted_atom": "ZWIND",
    },
}


ANALYSIS_MAPPINGS = {
    0: {
        "conventional_math": r"dim(V) = \infty",
        "lean_expression": "InfiniteDimensional V",
        "description": "Vector space V is infinite dimensional",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"U \subseteq V",
        "lean_expression": "U \subseteq V",
        "description": "U is a subspace of V",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"f \in C(X)",
        "lean_expression": "f in ContinuousMap X",
        "description": "f is a continuous function on X",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(f = g)",
        "lean_expression": "f != g",
        "description": "f and g are distinct functions",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"f is differentiable",
        "lean_expression": "Differentiable f",
        "description": "f is differentiable",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"integral f dx = F",
        "lean_expression": "integral x, f x = F",
        "description": "F is the integral of f",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall x \in X. |f(x)| < \infty",
        "lean_expression": "forall x in X, Complex.abs (f x) < infinity",
        "description": "f is bounded on X",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"L2(X)",
        "lean_expression": "Lp 2 X",
        "description": "Space of square integrable functions",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"C0(X) \land \mu\circ\delta = id",
        "lean_expression": "C0 X and mu >>= delta = id",
        "description": "Space of continuous functions vanishing at infinity with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: X->X. f^-1 = f",
        "lean_expression": "Exists f : X -> X, f >> f = id",
        "description": "X has an involution",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall f,g \in C(X). type(f) = type(g)",
        "lean_expression": "forall f g : ContinuousMap X, type f = type g",
        "description": "All continuous functions have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"C(X) is complete",
        "lean_expression": "CompleteSpace (ContinuousMap X)",
        "description": "Space of continuous functions is complete",
        "promoted_atom": "ZWIND",
    },
}


COMBINATORICS_MAPPINGS = {
    0: {
        "conventional_math": r"|S| = n",
        "lean_expression": "Fintype.card S = n",
        "description": "Set S has cardinality n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"S \subseteq T",
        "lean_expression": "S \subseteq T",
        "description": "S is a subset of T",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"S \approx T",
        "lean_expression": "S \u223c T",
        "description": "S and T are in bijection",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"\neg(S = T)",
        "lean_expression": "S != T",
        "description": "S and T are distinct sets",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"S is finite",
        "lean_expression": "Finite S",
        "description": "S is a finite set",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"P(S)",
        "lean_expression": "Set S -> Prop",
        "description": "Power set of S",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"\forall A \subseteq S. |A| < \infty",
        "lean_expression": "forall A subseteq S, Finite A",
        "description": "All subsets of S are finite",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"S \u222a T",
        "lean_expression": "S \u222a T",
        "description": "Union of S and T",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"|P(S)| = 2^|S| \land \mu\circ\delta = id",
        "lean_expression": "Fintype.card (Set S) = 2 ^ Fintype.card S and mu >>= delta = id",
        "description": "Power set cardinality with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"\exists f: S->S. f^2 = id",
        "lean_expression": "Exists f : S -> S, f >> f = id",
        "description": "S has an involution",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"\forall x,y \in S. type(x) = type(y)",
        "lean_expression": "forall x y : S, type x = type y",
        "description": "All elements of S have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"S is countable",
        "lean_expression": "Countable S",
        "description": "S is a countable set",
        "promoted_atom": "ZWIND",
    },
}


def main():
    """Generate discipline register files"""
    
    output_dir = "/home/mrnob0dy666/imsgct/G-mOMonadOS/clink-pipeline/clink_decomposition/registers"
    
    disciplines = [
        {
            "file": "number_theory.py",
            "name": "number_theory",
            "display": "NumberTheory",
            "description": "Elementary number theory including primes, divisibility, and Diophantine equations",
            "imports": '["Mathlib.NumberTheory.Prime", "Mathlib.NumberTheory.NumberField.Basic"]',
            "definitions": """def Prime (n : Nat) : Prop := Nat.Prime n
def Divisible (a b : Nat) : Prop := b divides a
def GCD (a b : Nat) : Nat := Nat.gcd a b
def LCM (a b : Nat) : Nat := Nat.lcm a b
def EulerPhi (n : Nat) : Nat := Nat.totient n
def FermatLastTheorem (n : Nat) (n_gt_2 : n > 2) : Prop := 
  Not (Exists a b c : Int, a ^ n + b ^ n = c ^ n And a != 0 And b != 0 And c != 0)""",
            "mappings": NUMBER_THEORY_MAPPINGS,
        },
        {
            "file": "linear_algebra.py",
            "name": "linear_algebra",
            "display": "LinearAlgebra",
            "description": "Vector spaces, linear transformations, and matrices",
            "imports": '["Mathlib.LinearAlgebra.Basic", "Mathlib.LinearAlgebra.FiniteDimensional"]',
            "definitions": """variable {K V W : Type*} [Field K] [AddCommGroup V] [AddCommGroup W] [Module K V] [Module K W]
def LinearMap (V W : Type*) [AddCommGroup V] [AddCommGroup W] [Module K V] [Module K W] : Type* := V ->L[K] W
def Basis (s : Set V) : Prop := IsBasis K s
def Dimension (V : Type*) [AddCommGroup V] [Module K V] : Nat := FiniteDimensional.finrank K V
def Kernel (f : V ->L[K] W) : Submodule K V := LinearMap.ker f
def Image (f : V ->L[K] W) : Submodule K W := LinearMap.range f
def Rank (f : V ->L[K] W) : Nat := LinearMap.rank f""",
            "mappings": LINEAR_ALGEBRA_MAPPINGS,
        },
        {
            "file": "general_topology.py",
            "name": "general_topology",
            "display": "GeneralTopology",
            "description": "Topological spaces, continuous functions, and basic topological properties",
            "imports": '["Mathlib.Topology.Basic", "Mathlib.Topology.Separation"]',
            "definitions": """variable {X Y : Type*} [TopologicalSpace X] [TopologicalSpace Y]
def Continuous (f : X -> Y) : Prop := Continuous f
def OpenSet (U : Set X) : Prop := IsOpen U
def ClosedSet (F : Set X) : Prop := IsClosed F
def CompactSet (K : Set X) : Prop := IsCompact K
def ConnectedSet (S : Set X) : Prop := IsConnected S
def PathConnected (X : Type*) [TopologicalSpace X] : Prop := PathConnectedSpace X
def Hausdorff (X : Type*) [TopologicalSpace X] : Prop := T2Space X
def NormalSpace (X : Type*) [TopologicalSpace X] : Prop := NormalSpace X""",
            "mappings": TOPOLOGY_MAPPINGS,
        },
        {
            "file": "real_analysis.py",
            "name": "real_analysis",
            "display": "RealAnalysis",
            "description": "Limits, continuity, differentiation, and integration of real functions",
            "imports": '["Mathlib.Analysis.Calculus.Basic", "Mathlib.Analysis.NormedSpace.Basic"]',
            "definitions": """variable {alpha : Type*} [NormedAddCommGroup alpha]
def ConvergesTo (f : Nat -> alpha) (a : alpha) : Prop := Tendsto f atTop (nhds a)
def ContinuousAt (f : α -> α) (x : α) : Prop := ContinuousAt f x
def DifferentiableAt (f : Real -> Real) (x : Real) : Prop := DifferentiableAt Real f x
def Derivative (f : Real -> Real) (x : Real) : Real := deriv f x
def RiemannIntegral (f : Real -> Real) (a b : Real) : Real := integral x in a..b, f x
def TaylorSeries (f : Real -> Real) (x : Real) : Real -> Real := sorry""",
            "mappings": ANALYSIS_MAPPINGS,
        },
        {
            "file": "combinatorics.py",
            "name": "combinatorics",
            "display": "Combinatorics",
            "description": "Counting principles, permutations, combinations, and discrete structures",
            "imports": '["Mathlib.Combinatorics.SimpleGraph.Basic", "Mathlib.Combinatorics.SetPartition"]',
            "definitions": """def Factorial (n : Nat) : Nat := Nat.factorial n
def Binomial (n k : Nat) : Nat := Nat.choose n k
def Permutation (n k : Nat) : Nat := Nat.perm n k
def Partition (n : Nat) : Type* := SetPartition n
def StirlingNumbers (n k : Nat) : Nat := sorry
def Catalan (n : Nat) : Nat := Nat.catalan n
def Graph (V : Type*) (E : V -> V -> Prop) : Type* := SimpleGraph V""",
            "mappings": COMBINATORICS_MAPPINGS,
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
        
        print(f"Generated: {filepath}")
    
    print(f"\nGenerated {len(disciplines)} discipline files")


if __name__ == "__main__":
    main()
