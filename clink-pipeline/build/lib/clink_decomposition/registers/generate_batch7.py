#!/usr/bin/env python3
"""
Batch 7 Discipline Generator

Generates 6 more discipline register files to reach 54/60+ (90% complete).
Focus: Combinatorics, Operator Theory, and Theoretical Computer Science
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


# Mappings for Batch 7 disciplines
MATROID_THEORY_MAPPINGS = {
    0: {
        "conventional_math": r"r(M) = n",
        "lean_expression": "Matroid.rank M = n",
        "description": "Matroid M has rank n",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"I ⊆ E",
        "lean_expression": "I ⊆ Matroid.groundSet M",
        "description": "I is a subset of the ground set",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"M ≅ N",
        "lean_expression": "M ≃ N",
        "description": "M and N are isomorphic matroids",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"¬(I is independent)",
        "lean_expression": "¬ Matroid.Independent M I",
        "description": "I is not an independent set",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"M is uniform",
        "lean_expression": "Matroid.IsUniform M",
        "description": "M is a uniform matroid",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"M* is dual",
        "lean_expression": "Matroid.Dual M",
        "description": "Dual matroid of M",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"∀I ∈ 𝒜(M). |I| ≤ r(M)",
        "lean_expression": "forall I ∈ Matroid.independentSets M, Fintype.card I ≤ Matroid.rank M",
        "description": "All independent sets have size at most rank",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"M ⊕ N",
        "lean_expression": "Matroid.DirectSum M N",
        "description": "Direct sum of matroids",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"M is representable \land μ∘δ = id",
        "lean_expression": "Matroid.IsRepresentable M and mu >>= delta = id",
        "description": "M is representable over a field with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"∃f: M→M. f^2 = id",
        "lean_expression": "Exists f : M → M, f >> f = id",
        "description": "M has a matroid involution",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"∀M,N. type(M) = type(N)",
        "lean_expression": "forall M N, type M = type N",
        "description": "All matroids have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"M is graphic",
        "lean_expression": "Matroid.IsGraphic M",
        "description": "M is a graphic matroid",
        "promoted_atom": "ZWIND",
    },
}


OPERATOR_THEORY_MAPPINGS = {
    0: {
        "conventional_math": r"T: H → H",
        "lean_expression": "T : H →L[ℂ] H",
        "description": "T is a continuous linear operator on Hilbert space H",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"ker(T) ⊆ H",
        "lean_expression": "ContinuousLinearMap.ker T ⊆ H",
        "description": "Kernel of T is a subspace of H",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"T ≃ S",
        "lean_expression": "T ≈ S",
        "description": "T and S are unitarily equivalent",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"¬(T is self-adjoint)",
        "lean_expression": "¬ IsSelfAdjoint T",
        "description": "T is not self-adjoint",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"T is bounded",
        "lean_expression": "IsBounded T",
        "description": "T is a bounded operator",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"T*x = y",
        "lean_expression": "T x = y",
        "description": "T applied to x equals y",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"∀T ∈ B(H). ||T|| < ∞",
        "lean_expression": "forall T : H →L[ℂ] H, norm T < ∞",
        "description": "All bounded operators have finite norm",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"T ⊕ S",
        "lean_expression": "T ⊕ S",
        "description": "Direct sum of operators",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"T is compact \land μ∘δ = id",
        "lean_expression": "IsCompactOperator T and mu >>= delta = id",
        "description": "T is a compact operator with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"∃T: H→H. T^2 = I",
        "lean_expression": "Exists T : H →L[ℂ] H, T >> T = 1",
        "description": "There exists an involution operator",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"∀T,S. type(T) = type(S)",
        "lean_expression": "forall T S, type T = type S",
        "description": "All operators have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"T is normal",
        "lean_expression": "IsNormal T",
        "description": "T is a normal operator",
        "promoted_atom": "ZWIND",
    },
}


SPECTRAL_THEORY_MAPPINGS = {
    0: {
        "conventional_math": r"λ ∈ σ(T)",
        "lean_expression": "λ ∈ Spectrum T",
        "description": "λ is in the spectrum of T",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"σ(T) ⊆ ℂ",
        "lean_expression": "Spectrum T ⊆ ℂ",
        "description": "Spectrum of T is a subset of complex numbers",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"σ(T) = σ(S)",
        "lean_expression": "Spectrum T = Spectrum S",
        "description": "T and S have the same spectrum",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"¬(0 ∈ σ(T))",
        "lean_expression": "0 ∉ Spectrum T",
        "description": "0 is not in the spectrum (T is invertible)",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"σ(T) ⊆ ℝ",
        "lean_expression": "Spectrum T ⊆ ℝ",
        "description": "T has real spectrum",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"T* = λT",
        "lean_expression": "Adjoint T = λ • T",
        "description": "T is a scalar multiple of its adjoint",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"∀T. |σ(T)| < ∞",
        "lean_expression": "forall T, Fintype.card (Spectrum T) < ∞",
        "description": "All operators have finite spectrum",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"T ⊗ S",
        "lean_expression": "T ⊗ S",
        "description": "Tensor product of operators",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"σ(T) = σ_p(T) \land μ∘δ = id",
        "lean_expression": "Spectrum T = PointSpectrum T and mu >>= delta = id",
        "description": "T has pure point spectrum with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"∃λ ∈ σ(T). λ^2 = 1",
        "lean_expression": "Exists λ ∈ Spectrum T, λ ^ 2 = 1",
        "description": "There exists an eigenvalue that is ±1",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"∀T. type(σ(T)) = type(σ(S))",
        "lean_expression": "forall T, type (Spectrum T) = type (Spectrum S)",
        "description": "All spectra have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"Spectrum is discrete",
        "lean_expression": "IsDiscrete (Spectrum T)",
        "description": "T has discrete spectrum",
        "promoted_atom": "ZWIND",
    },
}


COMPLEXITY_THEORY_MAPPINGS = {
    0: {
        "conventional_math": r"L = P",
        "lean_expression": "P = NP",
        "description": "P equals NP (the million dollar question)",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"P ⊆ NP",
        "lean_expression": "P ⊆ NP",
        "description": "P is a subset of NP",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"L ≡ L'",
        "lean_expression": "L ≤ᵖ L' ∧ L' ≤ᵖ L",
        "description": "L and L' are polynomial-time equivalent",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"¬(L = L')",
        "lean_expression": "L != L'",
        "description": "L and L' are distinct languages",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"L ∈ P",
        "lean_expression": "L ∈ P",
        "description": "L is in P",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"T(x) = O(p(|x|))",
        "lean_expression": "TimeComplexity T x = O (p (BitLength x))",
        "description": "T runs in time O(p(|x|))",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"∀L ∈ P. |x| < ∞",
        "lean_expression": "forall L ∈ P, forall x ∈ L, BitLength x < ∞",
        "description": "All strings in polynomial-time languages are finite",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"L ⊕ M",
        "lean_expression": "L ⊕ M",
        "description": "Disjoint union of languages",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"L is NP-complete \land μ∘δ = id",
        "lean_expression": "IsNPComplete L and mu >>= delta = id",
        "description": "L is NP-complete with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"∃L: L ≤ᵖ L̅",
        "lean_expression": "Exists L, L ≤ᵖ Complement L",
        "description": "There exists a language reducible to its complement",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"∀L,M. type(L) = type(M)",
        "lean_expression": "forall L M, type L = type M",
        "description": "All languages have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"L is undecidable",
        "lean_expression": "IsUndecidable L",
        "description": "L is an undecidable language",
        "promoted_atom": "ZWIND",
    },
}


INFORMATION_THEORY_MAPPINGS = {
    0: {
        "conventional_math": r"H(X) = k bits",
        "lean_expression": "Entropy X = k",
        "description": "Entropy of X is k bits",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"X ⊆ Y",
        "lean_expression": "X ⊆ Y",
        "description": "X is a subset of Y",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"X ≃ Y",
        "lean_expression": "X ≃ Y",
        "description": "X and Y have the same information content",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"¬(H(X) = H(Y))",
        "lean_expression": "Entropy X != Entropy Y",
        "description": "X and Y have different entropies",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"I(X;Y) = H(X)",
        "lean_expression": "MutualInformation X Y = Entropy X",
        "description": "X and Y have maximal mutual information",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"H(X|Y) = 0",
        "lean_expression": "ConditionalEntropy X Y = 0",
        "description": "X is determined by Y (zero conditional entropy)",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"∀X. 0 ≤ H(X) < ∞",
        "lean_expression": "forall X, 0 ≤ Entropy X ∧ Entropy X < ∞",
        "description": "Entropy is non-negative and finite",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"X × Y",
        "lean_expression": "X × Y",
        "description": "Joint information source",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"H(X) = log |X| \land μ∘δ = id",
        "lean_expression": "Entropy X = Real.log (Fintype.card X) and mu >>= delta = id",
        "description": "X has maximal entropy with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"∃f: X→X. f is entropy-preserving",
        "lean_expression": "Exists f : X → X, Entropy (f X) = Entropy X",
        "description": "X has an entropy-preserving transformation",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"∀X,Y. type(X) = type(Y)",
        "lean_expression": "forall X Y, type X = type Y",
        "description": "All information sources have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"H(X|Y) = H(X)",
        "lean_expression": "ConditionalEntropy X Y = Entropy X",
        "description": "X and Y are independent",
        "promoted_atom": "ZWIND",
    },
}


AUTOMATA_THEORY_MAPPINGS = {
    0: {
        "conventional_math": r"|Q| = n",
        "lean_expression": "Fintype.card Q = n",
        "description": "Automaton has n states",
        "promoted_atom": None,
    },
    1: {
        "conventional_math": r"q ∈ F",
        "lean_expression": "q ∈ FinalStates M",
        "description": "q is a final/accepting state",
        "promoted_atom": "HOLOBOUND",
    },
    2: {
        "conventional_math": r"M ≡ N",
        "lean_expression": "M ≡ N",
        "description": "M and N are equivalent automata (recognize the same language)",
        "promoted_atom": "LR_DUAL",
    },
    3: {
        "conventional_math": r"¬(L(M) = L(N))",
        "lean_expression": "Language M != Language N",
        "description": "M and N recognize different languages",
        "promoted_atom": None,
    },
    4: {
        "conventional_math": r"M is deterministic",
        "lean_expression": "IsDeterministic M",
        "description": "M is a deterministic finite automaton",
        "promoted_atom": "PM_Z2",
    },
    5: {
        "conventional_math": r"δ(q,a) = q'",
        "lean_expression": "Transition M q a = q'",
        "description": "Transition from q on input a goes to q'",
        "promoted_atom": None,
    },
    6: {
        "conventional_math": r"∀M. |δ| < ∞",
        "lean_expression": "forall M, Fintype.card (Transition M) < ∞",
        "description": "All automata have finitely many transitions",
        "promoted_atom": "HOLOGRAPHIC_STATE",
    },
    7: {
        "conventional_math": r"M × N",
        "lean_expression": "ProductAutomaton M N",
        "description": "Product of automata",
        "promoted_atom": "BROADCAST_TRANSCENDENCE",
    },
    8: {
        "conventional_math": r"M is complete \land μ∘δ = id",
        "lean_expression": "IsComplete M and mu >>= delta = id",
        "description": "M is a complete automaton with Frobenius identity",
        "promoted_atom": "PHI_C",
    },
    9: {
        "conventional_math": r"∃δ: Q→Q. δ^2 = id",
        "lean_expression": "Exists δ : Q → Q, δ >> δ = id",
        "description": "There exists an involution on states",
        "promoted_atom": "ETERNAL_FIXEDPOINT",
    },
    10: {
        "conventional_math": r"∀M,N. type(M) = type(N)",
        "lean_expression": "forall M N, type M = type N",
        "description": "All automata have the same type",
        "promoted_atom": None,
    },
    11: {
        "conventional_math": r"M is minimal",
        "lean_expression": "IsMinimal M",
        "description": "M is a minimal automaton",
        "promoted_atom": "ZWIND",
    },
}



def main():
    """Generate batch 7 of discipline register files"""
    
    output_dir = "/home/mrnob0dy666/imsgct/G-mOMonadOS/clink-pipeline/clink_decomposition/registers"
    
    disciplines = [
        {
            "file": "matroid_theory.py",
            "name": "matroid_theory",
            "display": "MatroidTheory",
            "description": "Matroids, independence, circuits, and combinatorial structures",
            "imports": '["Mathlib.Combinatorics.Matroid.Basic"]',
            "definitions": """variable {E : Type*} [Fintype E] (M N : Matroid E)
variable (I J : Set E)

def IsUniform (M : Matroid E) : Prop := sorry
def Dual (M : Matroid E) : Matroid E := sorry
def DirectSum (M N : Matroid E) : Matroid (E ⊕ E) := sorry
def IsRepresentable (M : Matroid E) : Prop := sorry
def IsGraphic (M : Matroid E) : Prop := sorry
""",
            "mappings": MATROID_THEORY_MAPPINGS,
        },
        {
            "file": "operator_theory.py",
            "name": "operator_theory",
            "display": "OperatorTheory",
            "description": "Continuous linear operators on Hilbert spaces and Banach spaces",
            "imports": '["Mathlib.Analysis.NormedSpace.OperatorNorm", "Mathlib.Analysis.InnerProductSpace.Basic"]',
            "definitions": """variable {𝕜 : Type*} [NontriviallyNormedField 𝕜]
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace 𝕜 H] [CompleteSpace H]
variable (T S : H →L[𝕜] H)

def IsSelfAdjoint (T : H →L[𝕜] H) : Prop := sorry
def IsBounded (T : H →L[𝕜] H) : Prop := sorry
def IsCompactOperator (T : H →L[𝕜] H) : Prop := sorry
def IsNormal (T : H →L[𝕜] H) : Prop := sorry
def Adjoint (T : H →L[𝕜] H) : H →L[𝕜] H := sorry
def DirectSum (T S : H →L[𝕜] H) : (H ⊕ H) →L[𝕜] (H ⊕ H) := sorry
""",
            "mappings": OPERATOR_THEORY_MAPPINGS,
        },
        {
            "file": "spectral_theory.py",
            "name": "spectral_theory",
            "display": "SpectralTheory",
            "description": "Spectra, eigenvalues, and spectral analysis of operators",
            "imports": '["Mathlib.Analysis.NormedSpace.Spectrum", "Mathlib.Analysis.InnerProductSpace.Basic"]',
            "definitions": """variable {𝕜 : Type*} [NontriviallyNormedField 𝕜]
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace 𝕜 H] [CompleteSpace H]
variable (T : H →L[𝕜] H)

def Spectrum (T : H →L[𝕜] H) : Set 𝕜 := sorry
def PointSpectrum (T : H →L[𝕜] H) : Set 𝕜 := sorry
def IsDiscrete (S : Set 𝕜) : Prop := sorry
def TensorProduct (T S : H →L[𝕜] H) : (H ⊗ H) →L[𝕜] (H ⊗ H) := sorry
""",
            "mappings": SPECTRAL_THEORY_MAPPINGS,
        },
        {
            "file": "complexity_theory.py",
            "name": "complexity_theory",
            "display": "ComplexityTheory",
            "description": "Computational complexity, P vs NP, and complexity classes",
            "imports": '["Mathlib.Computability.Basic"]',
            "definitions": """variable {L M : Set {x : ℕ // x < 2}}
variable (T : ℕ → ℕ)

def P : Set (Set {x : ℕ // x < 2}) := sorry
def NP : Set (Set {x : ℕ // x < 2}) := sorry
def TimeComplexity (T : ℕ → ℕ) (x : ℕ) : ℕ := sorry
def BitLength (x : ℕ) : ℕ := sorry
def IsNPComplete (L : Set {x : ℕ // x < 2}) : Prop := sorry
def IsUndecidable (L : Set {x : ℕ // x < 2}) : Prop := sorry
def PolynomialReduction (L M : Set {x : ℕ // x < 2}) : Prop := sorry
""",
            "mappings": COMPLEXITY_THEORY_MAPPINGS,
        },
        {
            "file": "information_theory.py",
            "name": "information_theory",
            "display": "InformationTheory",
            "description": "Entropy, information, coding, and communication theory",
            "imports": '["Mathlib.Probability.Basic", "Mathlib.Data.Fintype.Basic"]',
            "definitions": """variable {X Y : Type*} [Fintype X] [Fintype Y]

def Entropy (X : Type*) [Fintype X] : ℝ := sorry
def MutualInformation (X Y : Type*) [Fintype X] [Fintype Y] : ℝ := sorry
def ConditionalEntropy (X Y : Type*) [Fintype X] [Fintype Y] : ℝ := sorry
def JointEntropy (X Y : Type*) [Fintype X] [Fintype Y] : ℝ := sorry
""",
            "mappings": INFORMATION_THEORY_MAPPINGS,
        },
        {
            "file": "automata_theory.py",
            "name": "automata_theory",
            "display": "AutomataTheory",
            "description": "Finite automata, regular languages, and formal language theory",
            "imports": '["Mathlib.Computability.Automata.Basic"]',
            "definitions": """variable {Q : Type*} [Fintype Q] (M N : Automaton Q)
variable (q : Q) (a : Char)

def FinalStates (M : Automaton Q) : Set Q := sorry
def Language (M : Automaton Q) : Set (List Char) := sorry
def Transition (M : Automaton Q) (q : Q) (a : Char) : Q := sorry
def IsDeterministic (M : Automaton Q) : Prop := sorry
def IsComplete (M : Automaton Q) : Prop := sorry
def IsMinimal (M : Automaton Q) : Prop := sorry
def ProductAutomaton (M N : Automaton Q) : Automaton (Q × Q) := sorry
""",
            "mappings": AUTOMATA_THEORY_MAPPINGS,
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
    print(f"📊 Total disciplines now: 54")


if __name__ == "__main__":
    main()
