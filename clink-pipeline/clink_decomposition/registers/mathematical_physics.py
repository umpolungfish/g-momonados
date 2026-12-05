"""
MathematicalPhysics Discipline Register
Maps CLINK primitives to concepts in MathematicalPhysics
"""

from clink_decomposition.registers.discipline_template import TemplateDisciplineRegister


class MathematicalPhysicsRegister(TemplateDisciplineRegister):
    """MathematicalPhysics - Rigorous formulations of physical theory: Hamiltonian systems, spectral theory, statistical mechanics"""

    @classmethod
    def get_name(cls):
        return "mathematical_physics"

    @classmethod
    def get_description(cls):
        return "Rigorous formulations of physical theory: Hamiltonian systems, spectral theory, statistical mechanics"

    def to_lean_imports(self):
        return ["Mathlib.Analysis.Calculus.FDeriv.Basic", "Mathlib.LinearAlgebra.Matrix.Spectrum"]

    def to_lean_definitions(self):
        return """
-- Mathematical physics definitions for CLINK decomposition

variable {M : Type*} [PlotTopology M]

def Hamiltonian (H : ℕ → ℝ) (q p : ℕ → ℝ) : Prop := sorry
def PoissonBracket (f g : ℕ → ℝ) : ℝ := sorry
def PartitionFunction (β : ℝ) (E : ℕ → ℝ) : ℝ := ∑ i, exp (-β * E i)
def Conserved (f : (ℝ → ℝ) → Prop) : Prop := sorry
def SymplecticForm (ω : Type) : Prop := sorry

"""

    def get_primitive_mappings(self):
        return {
            0: {
                "conventional_math": r"A_μ(x) ∈ Ω¹(M, 𝔤),  U_μ(x) ∈ G,  (A_i,E_i) ∈ T*𝒜",
                "lean_expression": "q p phase trajectory",
                "description": "Gauge-field configuration and canonical phase space",
                "promoted_atom": "HOLOGRAPHIC_STATE",
            },
            1: {
                "conventional_math": r"F_{μν} = ∂_μA_ν − ∂_νA_μ + ig[A_μ,A_ν],  D_μF^{μν}=0",
                "lean_expression": "p' = -∂ H / ∂ q",
                "description": "Non-Abelian field strength",
                "promoted_atom": "HOLOBOUND",
            },
            2: {
                "conventional_math": r"D_μF^{μν}=0,  D_μ=∂_μ+ig[A_μ,·],  C(t)=Σ_{n>0}|⟨0|O|n⟩|²e^{−(E_n−E₀)t}",
                "lean_expression": "Φ_t symplectic flow",
                "description": "Yang–Mills field equation and covariant flow",
                "promoted_atom": "LR_DUAL",
            },
            3: {
                "conventional_math": r"{f,g}=∂_qf·∂_pg−∂_pf·∂_qg",
                "lean_expression": "PoissonBracket f g ≠ 0",
                "description": "Classical Poisson bracket",
                "promoted_atom": None,
            },
            4: {
                "conventional_math": r"[A_i^a(x),E_j^b(y)]=iℏδ^{ab}δ_{ij}δ³(x−y)",
                "lean_expression": "Pairing of observables",
                "description": "Canonical gauge-field commutator",
                "promoted_atom": "PM_Z2",
            },
            5: {
                "conventional_math": r"Z(β)=Tr(e^{−βH}),  ρ_β=Z(β)^{−1}e^{−βH},  spec(H)∩(0,Δ)=∅,  Δ>0",
                "lean_expression": "PartitionFunction β E",
                "description": "Thermal partition function and Gibbs state",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            6: {
                "conventional_math": r"ψ ∈ Fix(e^{−itH/ℏ}),  ⟨(ΘF)F⟩ ≥ 0,  Θ²=id",
                "lean_expression": "x ∈ FixedSet Φ_t",
                "description": "Time-translation invariant state",
                "promoted_atom": "HOLOBOUND",
            },
            7: {
                "conventional_math": r"[Q_a,Q_b]=f_{ab}{}^cQ_c  (gauge Lie algebra)",
                "lean_expression": "Lie algebra of symmetries",
                "description": "Gauge-symmetry generator algebra",
                "promoted_atom": "ZWIND",
            },
            8: {
                "conventional_math": r"μ∘δ=id,  X=Σ_α Tr(XE_α)D_α  (dual-frame reconstruction)",
                "lean_expression": "IsFrobeniusCarrier ∧ mu >>= delta = id",
                "description": "Canonical self-consistency: Frobenius identity on the symplectic manifold",
                "promoted_atom": "PHI_C",
            },
            9: {
                "conventional_math": r"d⟨O⟩/dt=(i/ℏ)⟨[H,O]⟩;  [H,O]=0 ⇒ O conserved;  C(t)=O(e^{−Δt})",
                "lean_expression": "PoissonBracket f H = 0",
                "description": "Conserved quantity / vanishing bracket",
                "promoted_atom": "PM_Z2",
            },
            10: {
                "conventional_math": r"dim(ℋ_phys)=1  (one-state sector)",
                "lean_expression": "FreeModule.rank = 1",
                "description": "One-degree-of-freedom system",
                "promoted_atom": "ETERNAL_FIXEDPOINT",
            },
            11: {
                "conventional_math": r"U_{μν}(x)=U_μ(x)U_ν(x+aμ̂)U_μ†(x+aν̂)U_ν†(x),  W_p=d_R^{−1}ReTr_R U_{μν},  S_W=βΣ_p(1−W_p),  W_R(C)=d_R^{−1}Tr_R Pexp(ig∮_C A)",
                "lean_expression": "∮ p dq = S",
                "description": "Action integral over closed orbit",
                "promoted_atom": "BROADCAST_TRANSCENDENCE",
            },
        }
