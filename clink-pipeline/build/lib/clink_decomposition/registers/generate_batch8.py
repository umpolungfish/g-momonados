#!/usr/bin/env python3
"""
Batch 8 Discipline Generator

Generates the 11 remaining disciplines from Lando's master list that have no
register: arithmetic_geometry, partial_differential_equations,
ordinary_differential_equations, control_theory, quantum_information,
mathematical_physics, mathematical_biology, formal_languages,
programming_language_theory, scientific_computing, machine_learning_theory.

Brings the total from 54 to 65 disciplines.
"""

import os

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)))


def generate_discipline_file(discipline_name, display_name, description,
                             lean_imports, lean_definitions, primitive_mappings):
    """Generate a discipline register file following the standard template."""
    mappings_str = ""
    for idx, mapping in primitive_mappings.items():
        cm = mapping['conventional_math']
        le = mapping['lean_expression']
        desc = mapping['description']
        pa = mapping.get('promoted_atom', None)
        pa_str = 'None' if pa is None else f'"{pa}"'
        mappings_str += f'''            {idx}: {{
                "conventional_math": r"{cm}",
                "lean_expression": "{le}",
                "description": "{desc}",
                "promoted_atom": {pa_str},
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


FROB_8 = r"\\xi → ∞ ∧ μ∘δ = id"
FROB_8_LEAN = "IsFrobeniusCarrier ∧ mu >>= delta = id"


def m(cm, le, desc, pa=None):
    return {
        "conventional_math": cm,
        "lean_expression": le,
        "description": desc,
        "promoted_atom": pa,
    }


DISCIPLINES = [
    # ------------------------------------------------------------------
    {
        "name": "arithmetic_geometry",
        "display": "ArithmeticGeometry",
        "description": "Arithmetic schemes, Diophantine geometry, and the arithmetic of varieties",
        "imports": '["Mathlib.AlgebraicGeometry.Scheme", "Mathlib.NumberTheory.NumberField.Basic"]',
        "definitions": """-- Arithmetic Geometry definitions for CLINK decomposition

open Scheme

variable {K : Type*} [Field K]

def ArithmeticScheme (S : Scheme) : Prop := sorry
def HasRationalPoints (X : Scheme) (K : Type) [Field K] : Prop := sorry
def HeightBound (P : Type) (B : ℝ) : Prop := sorry
def IsIntegralModel (X : Scheme) : Prop := sorry
def NeronModel (K A : Type) : Prop := sorry
def GaloisCohomology (G : Type) (M : Type) : Prop := sorry
def IsDiophantineSet (S : Type) : Prop := sorry
""",
        "mappings": {
            0: m(r"X/K arithmetic scheme",
                 "X : Scheme over Spec K",
                 "Arithmetic scheme X over Spec K",
                 "HOLOGRAPHIC_STATE"),
            1: m(r"X(ℚ_p) ≠ ∅",
                 "Nonempty (X × Spec ℚ_p)",
                 "X has p-adic points",
                 "HOLOBOUND"),
            2: m(r"X → Y dominant",
                 "IsDominant f",
                 "Dominant morphism of arithmetic schemes",
                 "LR_DUAL"),
            3: m(r"¬∃ rational point",
                 "IsEmpty (X × Spec ℚ)",
                 "X has no rational points",
                 None),
            4: m(r"X(K) ∩ Y(K)",
                 "X(K) ∩ Y(K)",
                 "Intersection of rational point sets",
                 "PM_Z2"),
            5: m(r"H(X, L) ≤ B",
                 "HeightBound P B",
                 "Bounded height of rational points",
                 "ETERNAL_FIXEDPOINT"),
            6: m(r"P ∈ X(K)",
                 "P ∈ X(K)",
                 "P is a K-rational point of X",
                 "HOLOGRAPHIC_STATE"),
            7: m(r"{P_i} ⊢= X(K) finite",
                 "Set.Finite X(K)",
                 "Finiteness family of rational points",
                 "ZWIND"),
            8: m(FROB_8, FROB_8_LEAN,
                 "Arithmetic self-closure: Frobenius identity on the arithmetic scheme",
                 "PHI_C"),
            9: m(r"X(𝔽_p) reduction",
                 "X(PullbackSpec F_p)",
                 "Reduction of X modulo p",
                 "PM_Z2"),
            10: m(r"|X(𝔽_p)| = 1",
                 "Nat.card X(𝔽_p) = 1",
                 "Singleton reduction mod p",
                 "ETERNAL_FIXEDPOINT"),
            11: m(r"#X(𝔽_q) = q + 1 - a_p",
                 "Nat.card X(𝔽_q) = q + 1 - a_p",
                 "Point-counting / Hasse-Weil bound",
                 "BROADCAST_TRANSCENDENCE"),
        },
    },
    # ------------------------------------------------------------------
    {
        "name": "ordinary_differential_equations",
        "display": "OrdinaryDifferentialEquations",
        "description": "ODEs: existence, uniqueness, stability, and solution flows",
        "imports": '["Mathlib.Analysis.ODE.Gronwall", "Mathlib.Analysis.Calculus.FDeriv.Basic"]',
        "definitions": """-- ODE definitions for CLINK decomposition

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

def ODESolution (f : E → E) (u₀ : E) (u : ℝ → E) : Prop :=
  HasFDerivWithinAt u (fun _ => f) Ici 0 ∧ u 0 = u₀
def ExistenceInterval (f : E → E) (u₀ : E) : Prop := sorry
def UniquenessFlow (f : E → E) : Prop := sorry
def Equilibrium (f : E → E) (x : E) : Prop := f x = 0
def LyapunovStable (f : E → E) (x : E) : Prop := sorry
def FlowMap (f : E → E) : ℝ → E → E := sorry
""",
        "mappings": {
            0: m(r"u' = f(t, u), u(t₀) = u₀",
                 "ODESolution f u₀ u",
                 "Initial value problem with solution u",
                 "HOLOGRAPHIC_STATE"),
            1: m(r"∂u/∂t on [a,b]",
                 "HasFDerivWithinAt u f Ici a",
                 "Derivative of flow on time interval",
                 "HOLOBOUND"),
            2: m(r"u(t) → u∞",
                 "Tendsto u atTop (nhds u∞)",
                 "Asymptotic direction of the solution",
                 "LR_DUAL"),
            3: m(r"u ≠ v for distinct ICs",
                 "u₀ ≠ v₀ → u ≠ v",
                 "Distinct initial conditions give distinct flows",
                 None),
            4: m(r"[a,b] ⊂ ℝ, u: [a,b] → E",
                 "u : Set.Icc a b → E",
                 "Solution defined on closed interval",
                 "PM_Z2"),
            5: m(r"|u(t)| ≤ M on supremum",
                 "BoundOn supₜ ‖u t‖ M",
                 "Supremum bound on the trajectory",
                 "ETERNAL_FIXEDPOINT"),
            6: m(r"u₀ ∈ U",
                 "u₀ ∈ U",
                 "Initial state in basin U",
                 "HOLOBOUND"),
            7: m(r"𝔽(u) flow family",
                 "FlowMap f family",
                 "Flow family through states",
                 "ZWIND"),
            8: m(FROB_8, FROB_8_LEAN,
                 "Flow self-consistency: Frobenius identity on the solution flow",
                 "PHI_C"),
            9: m(r"f(t₀) = 0 equilibrium",
                 "Equilibrium f x",
                 "Equilibrium point of the vector field",
                 "PM_Z2"),
            10: m(r"u ≡ u* constant",
                 "∀ t, u t = u*",
                 "Constant solution",
                 "ETERNAL_FIXEDPOINT"),
            11: m(r"∮ u' dt = u(b) − u(a)",
                 "∫ t in a..b, f t = u b - u a",
                 "Integral form of the fundamental theorem over the solution",
                 "BROADCAST_TRANSCENDENCE"),
        },
    },
    # ------------------------------------------------------------------
    {
        "name": "partial_differential_equations",
        "display": "PartialDifferentialEquations",
        "description": "PDEs: weak solutions, elliptic/parabolic/hyperbolic regularity, Sobolev spaces",
        "imports": '["Mathlib.Analysis.Calculus.FDeriv.Basic", "Mathlib.Analysis.InnerProductSpace.Basic"]',
        "definitions": """-- PDE definitions for CLINK decomposition

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

def WeakSolution (L : E → E → ℝ) (f : E) (u : E → ℝ) : Prop := sorry
def SobolevSpace (k : ℕ) (p : ℝ≥0∞) : Type := sorry
def Elliptic (L : E → E → ℝ) : Prop := sorry
def DirichletBC (u : E → ℝ) (g : E → ℝ) : Prop := sorry
def HolderRegularity (u : E → ℝ) (α : ℝ) : Prop := sorry
def MaximumPrinciple (u : E → ℝ) : Prop := sorry
""",
        "mappings": {
            0: m(r"Lu = f in Ω",
                 "WeakSolution L f u",
                 "Weak solution of Lu = f in domain Ω",
                 "HOLOGRAPHIC_STATE"),
            1: m(r"∇u ⋅ n = g on ∂Ω",
                 "DirichletBC u g",
                 "Boundary trace data on ∂Ω",
                 "HOLOBOUND"),
            2: m(r"u ↦ Lu operator direction",
                 "L maps u to f",
                 "PDE operator maps solution to source",
                 "LR_DUAL"),
            3: m(r"¬C² smoothness",
                 "¬ Differentiable ℝ u",
                 "Failure of classical smoothness",
                 None),
            4: m(r"u ∈ H¹(Ω)",
                 "u ∈ SobolevSpace 1 2",
                 "u in Sobolev space H¹",
                 "PM_Z2"),
            5: m(r"sup_Ω u = sup_∂Ω u",
                 "MaximumPrinciple u",
                 "Maximum principle at the boundary",
                 "ETERNAL_FIXEDPOINT"),
            6: m(r"u_ε ∈ C_c^∞(Ω)",
                 "u_ε ∈ ContDiffBump Ω",
                 "Test functions compactly supported in Ω",
                 "HOLOBOUND"),
            7: m(r"{u_k} approximating sequence",
                 "u_k ⇀ u in H¹",
                 "Approximating sequence family / weak convergence",
                 "ZWIND"),
            8: m(FROB_8, FROB_8_LEAN,
                 "Weak-solution self-consistency: Frobenius identity on the operator solution pair",
                 "PHI_C"),
            9: m(r"u = 0 boundary value",
                 "∀ x ∈ ∂Ω, u x = 0",
                 "Zero Dirichlet boundary condition",
                 "PM_Z2"),
            10: m(r"u|_{∂Ω} = const",
                 "IsConstOn (boundary Ω) u c",
                 "Constant boundary trace",
                 "ETERNAL_FIXEDPOINT"),
            11: m(r"∫_Ω ∇u·∇v = ∫_Ω fv for all v",
                 "∫ Ω, ∇u ⋅ ∇v = ∫ Ω, f * v ∀ v",
                 "Energy / weak formulation integral identity",
                 "BROADCAST_TRANSCENDENCE"),
        },
    },
    # ------------------------------------------------------------------
    {
        "name": "control_theory",
        "display": "ControlTheory",
        "description": "Dynamical control systems: controllability, observability, stability, optimal control",
        "imports": '["Mathlib.Analysis.Matrix", "Mathlib.LinearAlgebra.Eigenspace.Basic"]',
        "definitions": """-- Control theory definitions for CLINK decomposition

variable {X U Y : Type*}

def ControlSystem (A : X → X) (B : U → X) : Prop := sorry
def Controllable (A B : Type) : Prop := sorry
def Observable (A : X → X) (C : X → Y) : Prop := sorry
def Stabilizable (A : X → X) (K : X → U) : Prop := sorry
def Cost (J : X → U → ℝ) : Prop := sorry
def FeedbackLaw (K : X → U) : Prop := sorry
""",
        "mappings": {
            0: m(r"ẋ = Ax + Bu, y = Cx",
                 "ControlSystem A B ∧ Observable A C",
                 "State-space control system with output",
                 "HOLOGRAPHIC_STATE"),
            1: m(r"u(t) input over [t₀,t₁]",
                 "u : ℝ → U",
                 "Control input over the driving interval",
                 "HOLOBOUND"),
            2: m(r"K: state → input flow",
                 "FeedbackLaw K",
                 "Feedback law directing the state flow",
                 "LR_DUAL"),
            3: m(r"	systems not equivalent",
                 "‹Sys P› ≄ ‹Sys Q›",
                 "Non-equivalent controlled systems",
                 None),
            4: m(r"(A,B,C) triple",
                 "A × B × C system triple",
                 "Joint state-input-output formulation",
                 "PM_Z2"),
            5: m(r"min J over sup horizon",
                 "IsMinOn J (univ × univ)",
                 "Optimal cost over horizon",
                 "ETERNAL_FIXEDPOINT"),
            6: m(r"x₀ reachable",
                 "x₀ ∈ ReachableSet (A, B)",
                 "Initial state in the reachable set",
                 "HOLOBOUND"),
            7: m(r"𝒰 admissible controls",
                 "U_adm ⊆ (ℝ → U)",
                 "Family of admissible control functions",
                 "ZWIND"),
            8: m(FROB_8, FROB_8_LEAN,
                 "Closed-loop self-consistency: Frobenius identity on the feedback loop",
                 "PHI_C"),
            9: m(r"Re(λ(A−BK)) < 0 stability",
                 "∀ i, (A - B * K).eigenvalues[i].re < 0",
                 "Closed-loop Hurwitz stability",
                 "PM_Z2"),
            10: m(r"dim 𝒰 = 1",
                 "Module.rank U = 1",
                 "Single input channel",
                 "ETERNAL_FIXEDPOINT"),
            11: m(r"∫₀^∞ (xᵀQx + uᵀRu) dt",
                 "∫ t in 0..∞, (xᵀ Q x + uᵀ R u)",
                 "Quadratic LQR cost integral",
                 "BROADCAST_TRANSCENDENCE"),
        },
    },
    # ------------------------------------------------------------------
    {
        "name": "quantum_information",
        "display": "QuantumInformation",
        "description": "Quantum states, channels, entanglement, and quantum complexity measures",
        "imports": '["Mathlib.LinearAlgebra.Matrix.Spectrum", "Mathlib.Analysis.InnerProductSpace.PiL2"]',
        "definitions": """-- Quantum information definitions for CLINK decomposition

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

def DensityMatrix (ρ : Matrix (Fin n) (Fin n) ℂ) : Prop :=
  ρ.IsHermitian ∧ ρ.trace = 1 ∧ ∀ v, 0 ≤ vᴴ * ρ * v
def QubitState (ψ : Fin 2 → ℂ) : Prop := ∑ i, |ψ i|² = 1
def EntanglementEntropy (ρ : Matrix (Fin n) (Fin n) ℂ) : ℝ := sorry
def QuantumChannel (Φ : (Fin n → ℂ) →ₗ[ℂ] (Fin m → ℂ)) : Prop := sorry
def BellState : Fin 4 → ℂ := sorry
""",
        "mappings": {
            0: m(r"|ψ⟩ ∈ H",
                 "ψ ∈ H",
                 "Pure state vector in Hilbert space H",
                 "HOLOGRAPHIC_STATE"),
            1: m(r"⟨ψ| Hamiltonian evolution",
                 "e^{-iHt/ℏ} • ψ",
                 "Unitary evolution generated by the Hamiltonian",
                 "HOLOBOUND"),
            2: m(r"|ψ⟩ → U|ψ⟩",
                 "U •ᵥ ψ",
                 "Linear map applied by quantum gate U",
                 "LR_DUAL"),
            3: m(r"⟨ψ|φ⟩ = 0 orthogonal",
                 "⟪ψ, φ⟫_ℂ = 0",
                 "Orthogonal states are perfectly distinguishable",
                 None),
            4: m(r"⊗ Hilbert product",
                 "H₁ ⊗[ℂ] H₂",
                 "Tensor product of quantum systems",
                 "PM_Z2"),
            5: m(r"S(ρ) = −tr ρ log ρ",
                 "EntanglementEntropy ρ",
                 "Von Neumann entropy bound",
                 "ETERNAL_FIXEDPOINT"),
            6: m(r"ψ ∈ supp ρ",
                 "ψ ∈ ρ.range",
                 "Vector in the support of the density matrix",
                 "HOLOBOUND"),
            7: m(r"{|ψ_i⟩ p_i} ensemble",
                 "Ensemble family",
                 "Ensemble family of states with probabilities",
                 "ZWIND"),
            8: m(FROB_8, FROB_8_LEAN,
                 "Channel-state self-consistency: Frobenius identity on the quantum channel composition",
                 "PHI_C"),
            9: m(r"ρ ≥ 0 trace class",
                 "DensityMatrix ρ",
                 "Valid density matrix (positive, trace one)",
                 "PM_Z2"),
            10: m(r"|0⟩ pure state rank 1",
                 "Rank ρ = 1",
                 "Pure state as rank-1 density matrix",
                 "ETERNAL_FIXEDPOINT"),
            11: m(r"F(ρ,σ) = tr√(√ρ σ √ρ)",
                 "Fidelity ρ σ",
                 "Uhlmann fidelity integral formula",
                 "BROADCAST_TRANSCENDENCE"),
        },
    },
    # ------------------------------------------------------------------
    {
        "name": "mathematical_physics",
        "display": "MathematicalPhysics",
        "description": "Rigorous formulations of physical theory: Hamiltonian systems, spectral theory, statistical mechanics",
        "imports": '["Mathlib.Analysis.Calculus.FDeriv.Basic", "Mathlib.LinearAlgebra.Matrix.Spectrum"]',
        "definitions": """-- Mathematical physics definitions for CLINK decomposition

variable {M : Type*} [PlotTopology M]

def Hamiltonian (H : ℕ → ℝ) (q p : ℕ → ℝ) : Prop := sorry
def PoissonBracket (f g : ℕ → ℝ) : ℝ := sorry
def PartitionFunction (β : ℝ) (E : ℕ → ℝ) : ℝ := ∑ i, exp (-β * E i)
def Conserved (f : (ℝ → ℝ) → Prop) : Prop := sorry
def SymplecticForm (ω : Type) : Prop := sorry
""",
        "mappings": {
            0: m(r"(q(t), p(t)) ∈ phase space",
                 "q p phase trajectory",
                 "Phase-space trajectory",
                 "HOLOGRAPHIC_STATE"),
            1: m(r"ṗ = −∂H/∂q",
                 "p' = -∂ H / ∂ q",
                 "Canonical momentum evolution",
                 "HOLOBOUND"),
            2: m(r"Φ_t time-evolution flow",
                 "Φ_t symplectic flow",
                 "Hamiltonian flow direction",
                 "LR_DUAL"),
            3: m(r"{f, g} ≠ 0 non-commuting",
                 "PoissonBracket f g ≠ 0",
                 "Non-vanishing Poisson bracket",
                 None),
            4: m(r"Cantor tensor observable product",
                 "Pairing of observables",
                 "Observable pairing",
                 "PM_Z2"),
            5: m(r"Z(β) → ∞, H min",
                 "PartitionFunction β E",
                 "Partition function binding configuration weights",
                 "ETERNAL_FIXEDPOINT"),
            6: m(r"x ∈ invariance set",
                 "x ∈ FixedSet Φ_t",
                 "State in invariant set",
                 "HOLOBOUND"),
            7: m(r"{H_i} symmetry algebra",
                 "Lie algebra of symmetries",
                 "Symmetry generator family",
                 "ZWIND"),
            8: m(FROB_8, FROB_8_LEAN,
                 "Canonical self-consistency: Frobenius identity on the symplectic manifold",
                 "PHI_C"),
            9: m(r"f conserved if {f,H} = 0",
                 "PoissonBracket f H = 0",
                 "Conserved quantity / vanishing bracket",
                 "PM_Z2"),
            10: m(r"single DOF limit",
                 "FreeModule.rank = 1",
                 "One-degree-of-freedom system",
                 "ETERNAL_FIXEDPOINT"),
            11: m(r"∮ p dq = action",
                 "∮ p dq = S",
                 "Action integral over closed orbit",
                 "BROADCAST_TRANSCENDENCE"),
        },
    },
    # ------------------------------------------------------------------
    {
        "name": "mathematical_biology",
        "display": "MathematicalBiology",
        "description": "Population dynamics, epidemiological models, and biological pattern formation",
        "imports": '["Mathlib.Analysis.Calculus.FDeriv.Basic", "Mathlib.LinearAlgebra.Eigenspace.Basic"]',
        "definitions": """-- Mathematical biology definitions for CLINK decomposition

variable {S : Type*} [NormedAddCommGroup S] [NormedSpace ℝ S]

def PopulationModel (f : S → S) : Prop := sorry
def ReproductionNumber (R₀ : ℝ) : Prop := R₀ > 0
def SIRSModel (S I R : ℝ) : Prop := sorry
def StableEndemic (f : S → S) (x : S) : Prop := sorry
def TravelingWave (u : (ℝ × ℝ) → ℝ) : Prop := sorry
""",
        "mappings": {
            0: m(r"N(t) population state",
                 "N : ℝ → ℝ≥0",
                 "Time-dependent population state",
                 "HOLOGRAPHIC_STATE"),
            1: m(r"dN/dt = f(N, t) growth law",
                 "N' = f N t",
                 "Growth law governing the population",
                 "HOLOBOUND"),
            2: m(r"N → K carrying-capacity flow",
                 "Tendsto N atTop (nhds K)",
                 "Approach to carrying capacity direction",
                 "LR_DUAL"),
            3: m(r" species do not coexist",
                 "¬Coexist sp₁ sp₂",
                 "Species exclusion / non-coexistence",
                 None),
            4: m(r"(S, I, R) compartment vector",
                 "S × I × R compartments",
                 "Compartmental model state",
                 "PM_Z2"),
            5: m(r"R₀ > 1 threshold",
                 "ReproductionNumber R₀",
                 "Basic reproduction number threshold",
                 "ETERNAL_FIXEDPOINT"),
            6: m(r"x₀ initial condition",
                 "x₀ ∈ S",
                 "Initial population vector",
                 "HOLOBOUND"),
            7: m(r" payload of subpopulations",
                 "SubPopulation family",
                 "Family of interacting subpopulations",
                 "ZWIND"),
            8: m(FROB_8, FROB_8_LEAN,
                 "Population self-consistency: Frobenius identity on the dynamical model closure",
                 "PHI_C"),
            9: m(r"N = 0 extinction",
                 "N = 0",
                 "Extinction state",
                 "PM_Z2"),
            10: m(r"single species",
                 "Card species = 1",
                 "Single-species model",
                 "ETERNAL_FIXEDPOINT"),
            11: m(r"∫₀^T N dt total exposure",
                 "∫ t in 0..T, N t",
                 "Cumulative exposure integral over the window",
                 "BROADCAST_TRANSCENDENCE"),
        },
    },
    # ------------------------------------------------------------------
    {
        "name": "formal_languages",
        "display": "FormalLanguages",
        "description": "Formal language hierarchy, grammars, and decidability of word problems",
        "imports": '["Mathlib.Computability.Language", "Mathlib.Data.Set.Basic"]',
        "definitions": """-- Formal language definitions for CLINK decomposition

variable {α : Type*} (G : Grammar α)

def RegularLanguage (L : Language α) : Prop := sorry
def ContextFree (L : Language α) : Prop := sorry
def PumpingLemma (L : Language α) (p : ℕ) : Prop := sorry
def Derivation (G : Grammar α) (w : List α) : Prop := sorry
def Ambiguous (G : Grammar α) : Prop := sorry
""",
        "mappings": {
            0: m(r"w ∈ L(G)",
                 "w ∈ Language α",
                 "Word w is in the language of G",
                 "HOLOGRAPHIC_STATE"),
            1: m(r"S ⇒* w derivation step",
                 "Derivation G w",
                 "Derivation from start symbol",
                 "HOLOBOUND"),
            2: m(r"regular ⊂ CF ⊂ CSL",
                 "Regular → ContextFree",
                 "Language hierarchy inclusion direction",
                 "LR_DUAL"),
            3: m(r"L₁ ≠ L₂",
                 "L₁ ≠ L₂",
                 "Distinct languages",
                 None),
            4: m(r"L₁ ∩ L₂ closed for regular",
                 "Regular closure of intersection",
                 "Closure under intersection",
                 "PM_Z2"),
            5: m(r"language over maximal Σ*",
                 "Language α = Set (List α)",
                 "Universal language Σ*",
                 "ETERNAL_FIXEDPOINT"),
            6: m(r"ε ∈ L epsilon membership",
                 "[] ∈ L",
                 "Empty word membership",
                 "HOLOBOUND"),
            7: m(r"{w_i} sample family",
                 "Finite family of words",
                 "Witness word family",
                 "ZWIND"),
            8: m(FROB_8, FROB_8_LEAN,
                 "Grammar self-consistency: Frobenius identity on the derivation closure",
                 "PHI_C"),
            9: m(r"L nonregular by pumping",
                 "¬ RegularLanguage L",
                 "Non-regularity via pumping",
                 "PM_Z2"),
            10: m(r"|Σ| = 1 unary alphabet",
                 "Card α = 1",
                 "Unary alphabet",
                 "ETERNAL_FIXEDPOINT"),
            11: m(r"Σ* = ∪ Σⁿ",
                 "⋃ n, (Σ ^ n) = univ",
                 "Word count by length / union of powers",
                 "BROADCAST_TRANSCENDENCE"),
        },
    },
    # ------------------------------------------------------------------
    {
        "name": "programming_language_theory",
        "display": "ProgrammingLanguageTheory",
        "description": "Type systems, operational semantics, and program logics",
        "imports": '["Mathlib.Data.Set.Basic", "Mathlib.Logic.Basic"]',
        "definitions": """-- Programming language theory definitions for CLINK decomposition

variable {Γ : Type} {A B : Type}

def TypeConstructor (A : Type) : Type := sorry
def TypingJudgment (Γ : Type) (A : Type) : Prop := sorry
def Progress (t : Term) : Prop := sorry
def Preservation (Γ : Context) (t : Term) (A : Type) : Prop := sorry
def SmallStep (t u : Term) : Prop := sorry
def Denotation (t : Term) : Type := sorry
""",
        "mappings": {
            0: m(r"Γ ⊢ t : A",
                 "TypingJudgment Γ A",
                 "Typing judgment",
                 "HOLOGRAPHIC_STATE"),
            1: m(r"λ x : A. t introduction",
                 "Lambda introductions",
                 "Intro rule binds variable of type A",
                 "HOLOBOUND"),
            2: m(r"t → u small-step",
                 "SmallStep t u",
                 "Operational step direction",
                 "LR_DUAL"),
            3: m(r"t ≄ u non-equivalent terms",
                 "Denotation t ≠ Denotation u",
                 "Terms with different denotations",
                 None),
            4: m(r"A × B / A + B constructors",
                 "Prod A B / Sum A B",
                 "Product / sum type constructors",
                 "PM_Z2"),
            5: m(r"unit type termination",
                 "Unit termination bound",
                 "Termination bound at the unit type",
                 "ETERNAL_FIXEDPOINT"),
            6: m(r"x ∈ Γ variable membership",
                 "x ∈ Γ",
                 "Variable in context",
                 "HOLOBOUND"),
            7: m(r"{t_i} well-typed family",
                 "WellTypedFamily Γ",
                 "Well-typed term family",
                 "ZWIND"),
            8: m(FROB_8, FROB_8_LEAN,
                 "Type-system self-consistency: Frobenius identity on the typing judgment closure",
                 "PHI_C"),
            9: m(r"t stuck (no rule applies)",
                 "¬∃ u, SmallStep t u ∧ ¬IsValue t",
                 "Stuck term / no reduction",
                 "PM_Z2"),
            10: m(r"|Γ| = 1 empty context plus one",
                 "Card Γ = 1",
                 "Singleton context",
                 "ETERNAL_FIXEDPOINT"),
            11: m(r"⟦t⟧ semantic sum-colimit",
                 "Denotation as colimit",
                 "Denotational colimit semantics",
                 "BROADCAST_TRANSCENDENCE"),
        },
    },
    # ------------------------------------------------------------------
    {
        "name": "scientific_computing",
        "display": "ScientificComputing",
        "description": "Numerical methods: discretization error, iterative solvers, floating-point analysis",
        "imports": '["Mathlib.Analysis.SpecialFunctions.ExpLower", "Mathlib.Data.Complex.Basic"]',
        "definitions": """-- Scientific computing definitions for CLINK decomposition

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

def DiscretizationError (u_exact u_num : ℝ → V) (h : ℝ) : Prop := sorry
def ConvergenceRate (e : ℕ → ℝ) (p : ℝ) : Prop := ∃ C, ∀ k, e k ≤ C * (1 / (k + 1)) ^ p
def Iteration (f : V → V) : ℕ → V → V := sorry
def MachineEpsilon : ℝ :=sorry
def StabilityCondition (h : ℝ) : Prop := sorry
""",
        "mappings": {
            0: m(r"u_h ≈ u solution",
                 "DiscretizationError u_exact u_num h",
                 "Discrete solution approximating exact solution",
                 "HOLOGRAPHIC_STATE"),
            1: m(r"∂/∂x ≈ (Δ_h) stencil",
                 "Discretize ∂ h",
                 "Stencil approximation of the derivative",
                 "HOLOBOUND"),
            2: m(r"residual r_h = b − A x_h",
                 "r_h = b - A x_h",
                 "Residual direction of the solver",
                 "LR_DUAL"),
            3: m(r"a_h not equal a exact",
                 "a_h ≠ a",
                 "Discrete coefficient mismatch",
                 None),
            4: m(r"grid refinement pair",
                 "RefineGrid h h/2 pairing",
                 "Paired grid levels",
                 "PM_Z2"),
            5: m(r"‖e_h‖ → 0 convergence",
                 "Tendsto (fun k => ‖e k‖) atTop (nhds 0)",
                 "Supremum error tending to zero",
                 "ETERNAL_FIXEDPOINT"),
            6: m(r"x_O ∈ grid",
                 "x_0 ∈ Grid h",
                 "Point in the discretization grid",
                 "HOLOBOUND"),
            7: m(r"{u_h^k} iterate family",
                 "Iteration f chain",
                 "Iterate family of the solver",
                 "ZWIND"),
            8: m(FROB_8, FROB_8_LEAN,
                 "Roundoff self-consistency: Frobenius identity on the numerical scheme closure",
                 "PHI_C"),
            9: m(r"e_h = u − u_h error",
                 "e_h = u - u_h",
                 "Discretization error",
                 "PM_Z2"),
            10: m(r"p = order accuracy 1",
                 "ConvergenceRate e 1",
                 "First-order accurate scheme",
                 "ETERNAL_FIXEDPOINT"),
            11: m(r"CFL: ∑ conditions",
                 "StabilityCondition h",
                 "CFL / stability condition sum",
                 "BROADCAST_TRANSCENDENCE"),
        },
    },
    # ------------------------------------------------------------------
    {
        "name": "machine_learning_theory",
        "display": "MachineLearningTheory",
        "description": "PAC learning, generalization bounds, optimization landscapes, and approximation theory",
        "imports": '["Mathlib.Probability.Distributions.Uniform", "Mathlib.Analysis.Calculus.FDeriv.Basic"]',
        "definitions": """-- Machine learning theory definitions for CLINK decomposition

variable {X Y : Type*} [MetricSpace X]

def HypothesisClass (H : Set (X → Y)) : Prop := sorry
def PACLearnable (H : Set (X → Y)) : Prop := sorry
def VCDimension (H : Set (X → Y)) : ℕ := sorry
def GeneralizationBound (ε δ : ℝ) : Prop := sorry
def EmpiricalRisk (L : Y → Y → ℝ≥0) (h : X → Y) : ℝ≥0 := sorry
def GradientDescent (L : ℝ → ℝ) (η : ℝ) : ℕ → ℝ := sorry
""",
        "mappings": {
            0: m(r"h ∈ H hypothesis",
                 "h ∈ HypothesisClass",
                 "Hypothesis drawn from the class",
                 "HOLOGRAPHIC_STATE"),
            1: m(r"loss ℓ(h(x), y) surface",
                 "EmpiricalRisk L h",
                 "Loss surface over samples",
                 "HOLOBOUND"),
            2: m(r"θ_{t+1} = θ_t − η∇L",
                 "GradientDescent L η steps",
                 "Gradient-flow optimization direction",
                 "LR_DUAL"),
            3: m(r"h₁ ≠ h₂ hypotheses differ",
                 "h₁ ≠ h₂ on some sample x",
                 "Hypotheses distinguish on a sample point",
                 None),
            4: m(r"sample (x_i, y_i) pairs",
                 "Sample pair family",
                 "Training sample pairing",
                 "PM_Z2"),
            5: m(r"sup_{h∈H} |gen| ≤ ε",
                 "GeneralizationBound ε δ on sup",
                 "Uniform generalization bound",
                 "ETERNAL_FIXEDPOINT"),
            6: m(r"distribution 𝒟 on X·Y",
                 "𝒟 ∈ ProbabilityMeasure (X × Y)",
                 "Data distribution over labeled points",
                 "HOLOBOUND"),
            7: m(r"{h_i} hypothesis family",
                 "Hypothesis family",
                 "Hypothesis family / version space",
                 "ZWIND"),
            8: m(FROB_8, FROB_8_LEAN,
                 "Generalization self-consistency: Frobenius identity on the learner closure",
                 "PHI_C"),
            9: m(r"~ ∃ consistent h (realizable)",
                 "¬∃ h, ∀ i, h x_i = y_i",
                 "No consistent hypothesis in the class",
                 "PM_Z2"),
            10: m(r"|H| = 1 finite class singleton",
                 "Nat.card H = 1",
                 "Singleton hypothesis class",
                 "ETERNAL_FIXEDPOINT"),
            11: m(r"VC dim (H) shatter count",
                 "VCDimension H",
                 "VC dimension as maximal shattered-set count",
                 "BROADCAST_TRANSCENDENCE"),
        },
    },
]


def main():
    generated = []
    for disc in DISCIPLINES:
        content = generate_discipline_file(
            disc["name"],
            disc["display"],
            disc["description"],
            disc["imports"],
            disc["definitions"],
            disc["mappings"],
        )
        filepath = os.path.join(OUTPUT_DIR, f"{disc['name']}.py")
        with open(filepath, 'w') as f:
            f.write(content)
        generated.append(filepath)
        print(f"Generated: {filepath}")

    print(f"\nGenerated {len(generated)} discipline files (54 -> {54 + len(generated)} registered)")


if __name__ == "__main__":
    main()
