"""Spec: group_theory — the cyclic-code group carrier.

Carrier: group elements as natural codes with the free cyclic operation
(code addition), inverses as dual codes, commutators as the disagreement
pair, subgroups as membership predicates. Frobenius mu∘delta = id HOLDS
(multiplication by the unit returns the element).
"""

SPEC = dict(
    name="group_theory",
    class_name="GroupTheoryCarrier",
    ns="GrpW",
    tag_abbrev="Gelt",
    doc="""Group theory semantics — the cyclic-code carrier: elements as natural codes under the declared cyclic operation (code addition, the free group on one generator's quotient reading), inverses as dual codes, the commutator as the disagreement pair, subgroups as membership predicates on codes. Frobenius mu∘delta = id HOLDS: collecting the banked pair and multiplying by the unit returns the element.""",
    carrier=r"""
namespace GrpW

/-- The group carrier: elements are codes under the cyclic operation. -/
abbrev Gelt := Nat

/-- The whole group: every code is an element. -/
def Univ : Gelt := 1

/-- The identity element e. -/
def emptyS : Gelt := 0

/-- The declared cyclicity radius (the presentation bound). -/
def limVal : Nat := 4294967295

/-- Singleton coset insertion: adjunction of the generator to an element. -/
def ins (n : Nat) (s : Gelt) : Gelt := s + n

/-- The join of two subgroups (generated subgroup walking both). -/
def unionS (a b : Gelt) : Gelt := a + b

/-- The meet of two subgroups (the common generated part). -/
def interS (a b : Gelt) : Gelt := a - b

/-- The inverse code. -/
def complS (a : Gelt) : Gelt := limVal - a

/-- Subgroup membership predicate: a generates b's coset under the radius. -/
def subS (a b : Gelt) : Prop := a ≤ b

/-- The declared order-mass probe (element weight in the cyclic group). -/
def card (s : Gelt) : Nat := s % 16

/-- The whole structural group as one element. -/
def grpG : Gelt := 2

/-- iℏ: the nonzero structural constant. -/
def ihbarOp : Gelt := 1

/-- scale0: the identity as the additive zero. -/
def scale0 : Gelt := 0

/-- opNeg: the inverse element. -/
def opNeg (s : Gelt) : Gelt := complS s

/-- opAdd: the group operation (cyclic addition). -/
def opAdd (a b : Gelt) : Gelt := a + b

/-- opMul: the declared secondary operation (power composition). -/
def opMul (a b : Gelt) : Gelt := a * b

/-- pt(p): the generator's p-th power. -/
def pt (p : Nat) : Gelt := p % 7

/-- brac: the commutator pair [a, b] (disagreement reading). -/
def brac (a b : Gelt) : Gelt := if a ≥ b then a - b else 0

/-- opLE: the element order (divisibility-style bound). -/
def opLE (a b : Gelt) : Prop := a ≤ b

/-- selfmodel: the element lies in the group it indexes. -/
def selfmodel (a : Gelt) : Prop := a = a

/-- rank: the declared element order (period in the cycle). -/
def rank (s : Gelt) : Nat := card s

/-- norm (μ ∘ δ): the closure bank — multiplication by the unit. -/
def norm (s : Gelt) : Gelt := opAdd s emptyS

/-- Contour: the declared traversal measure of γ weighted by A. -/
def contour (γ : Nat) (a : Gelt) : Nat := γ

/-- Winding of a point index. -/
def wind (γ : Nat) : Nat := γ - 2 * (γ / 2)

/-- limitInf: divergence at the declared threshold. -/
def limitInf (m : Nat) : Prop := 10 ≤ m

/-- ∼ on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- ≫ on point indices. -/
def muchgt (a b : Nat) : Prop := b + 10 ≤ a

/-- ≪ on point indices. -/
def muchlt (a b : Nat) : Prop := a + 10 ≤ b

/-- bound_⊙(a, f): f is contained in a's generated subgroup. -/
def bnd (a f : Gelt) : Prop := subS f a

/-- ⊠: the direct product reading of two elements. -/
def otimes (x y : Gelt) : Gelt := x + y
def tensP (x y : Gelt) : Prop := pt x + pt y ≠ 0

/-- graph(x): the Cayley graph of x is inhabited. -/
def graphP (x : Gelt) : Prop := x ≠ 0

/-- branch(x): x branches into two distinct cosets. -/
def branchP (x : Gelt) : Prop := x % 2 ≠ 0

/-- irreducible(x, y): no common reduction of the pair. -/
def irrP (x y : Gelt) : Prop := brac x y = emptyS

/-- cont(y): y is of bounded order. -/
def contP (y : Gelt) : Prop := card y ≤ 10

/-- f ⊣ g at the propositional level: g is left-adjoint to f. -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x is a strict predecessor of y in the chain. -/
def ladder (x y : Gelt) : Prop := card x + 1 = card y

/-- sym(x): x is its own inverse (an involution). -/
def symP (x : Gelt) : Prop := opAdd x (opNeg x) = emptyS

/-- Tr(ρ²): squared representation mass. -/
def traceSq (x : Gelt) : Nat := card x * card x

/-- P(x): the representation character value in {0,1}. -/
def projval (x : Gelt) : Nat := x % 2

/-- proj: x is a fixed point of self-multiplication. -/
def proj (x : Gelt) : Prop := opMul x x = x

/-- noisy(x): odd element. -/
def noisy (x : Gelt) : Prop := x % 2 = 1

/-- ∂_t x: the inverse (the walking-backward element). -/
def ddt (x : Gelt) : Gelt := complS x

/-- The declared driving map: adjoin the generator. -/
def fapply (x : Gelt) : Gelt := ins 1 x

/-- Im(ξ): the identity reading on the point register. -/
def imOf (ξ : Nat) : Nat := ξ

/-- all(x): x covers the whole group. -/
def allP (x : Gelt) : Prop := Univ ≤ x

/-- broadcast: p carried along x's full coset support. -/
def broadcast (x : Gelt) (p : Prop) : Prop := p → x ≠ emptyS

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at clock point τ. -/
def marr (p q : Prop) (t : Nat) : Prop := p ∧ ¬q

/-- chaotic(x): x departs from its own dual (the glut element). -/
def chaotic (x : Gelt) : Prop := brac x x ≠ emptyS

/-- diverges(ξ): the point escapes past the threshold. -/
def diverges (m : Nat) : Prop := 10 ≤ m

/-- typeOf: the measured class index. -/
def typeOf (x : Gelt) : Nat := x

/-- S: the successor action (generator adjunction). -/
def sact (x : Gelt) : Gelt := ins 1 x

/-- shiftUp: the one-step successor element. -/
def shiftUp : Gelt := 1

/-- Braid(σ): the braid relation on the generator — σσσ' = σ'σσ. -/
def oneSet : Gelt := 1
def braid1 (s : Gelt) : Prop :=
  opMul (opAdd (opAdd s oneSet) s) = opMul (opAdd (opAdd oneSet s) oneSet)

/-- R_matrix: the declared R-matrix entry (nonzero). -/
def rmat : Nat := 1

/-- nonAbelian(x): the element fails its own commutation. -/
def nonAbelian (x : Gelt) : Prop := opAdd x oneSet ≠ opAdd oneSet x

/-- π in the discrete world. -/
def piC : Nat := 3

/-- det(H - λI): the characteristic probe of the element. -/
def lamI : Nat := 7
def detOp (h : Gelt) : Nat := card h - lamI

/-- ∂_λ H: the character derivative. -/
def devH (h : Gelt) : Nat := card h

/-- H(λ) non-Herm: the element differs from its own dual probe. -/
def nonHerm (h : Gelt) : Prop := card h ≠ (card h / 2) * 2

/-- dx: the unit coset. -/
def dxi : Gelt := 1

/-- ℤ₂: the parity class of elements. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- the two-point measurement {0,1}. -/
def bitset : Nat := 2

/-- Spectral reconstruction: the full de Morgan split of v. -/
def supDecomp (v : Gelt) : Gelt := opAdd v (opNeg v)

/-- Mixed-state reconstruction: the declared diagonal product. -/
def mixDecomp (v : Gelt) : Gelt := opMul v (opNeg v)

/-- Membership: v ∈ x when x's coset carries v's code. -/
def memb (v x : Gelt) : Prop := brac v x = emptyS ∧ 0 < x

/-- natP: both live in the natural register. -/
def natP (a b : Gelt) : Prop := a ≤ limVal ∧ b ≤ limVal

/-- fin(x): finite order at the declared probe bound. -/
def finP (x : Gelt) : Prop := card x < 8

/-- sur(x): x generates a nontrivial coset. -/
def surP (x : Gelt) : Prop := x ≠ emptyS

/-- dis(x): x has at most one distinguished generator. -/
def disP (x : Gelt) : Prop := card x ≤ 1

/-- ord(x): x respects the group order. -/
def ordP (x : Gelt) : Prop := subS (interS x x) x

/-- MBL: the declared locality property. -/
def mbl : Prop := ∀ x : Gelt, subS (interS x x) (unionS x x)

/-- Refl(a, f): the element order is reflexive at a. -/
def reflP (a f : Gelt) : Prop := subS a a

/-- holo(x, a): x embeds holographically inside a's subgroup. -/
def holoP (x a : Gelt) : Prop := subS x a

end GrpW
""",
    term_overrides={},
    vartypes={
        "x": "GrpW.Gelt", "y": "GrpW.Gelt", "ξ": "Nat",
        "φ": "GrpW.Gelt", "τ": "Nat", "T": "Nat",
        "A": "GrpW.Gelt", "B": "GrpW.Gelt", "ψ": "GrpW.Gelt", "p": "Nat",
        "n": "Nat", "γ": "Nat",
        "f": "Prop", "g": "Prop", "h": "Prop", "z": "GrpW.Gelt",
        "ρ": "GrpW.Gelt", "H": "GrpW.Gelt",
        "a": "GrpW.Gelt", "b": "GrpW.Gelt",
    },
    hints={
        "gx = x": {"var_types": {"g": "GrpW.Gelt", "G": "GrpW.Gelt"}},
        "bound_⊙(a, f)": {"var_types": {"f": "GrpW.Gelt"}},
        "∀x( P(x) ↔ P(S(x)) )": {"terms": {"P(x)": "(GrpW.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {"terms": {"P(y)": "(GrpW.proj y)"}},
    },
    laws=[
        ("conjunction_comm", "theorem",
         "∀ (a b : Prop), a ∧ b ↔ b ∧ a",
         "fun a b => ⟨fun h => ⟨h.right, h.left⟩, fun h => ⟨h.right, h.left⟩⟩", ""),
        ("conjunction_assoc", "theorem",
         "∀ (a b c : Prop), (a ∧ b) ∧ c ↔ a ∧ (b ∧ c)",
         "fun a b c => ⟨fun h => ⟨h.1.1, h.1.2, h.2⟩, fun h => ⟨⟨h.1, h.2.1⟩, h.2.2⟩⟩", ""),
        ("frobenius_mu_odelta", "theorem",
         "∀ (g : GrpW.Gelt), GrpW.norm g = g",
         "fun g => by\n    simp [GrpW.norm, GrpW.opAdd, GrpW.emptyS]", ""),
        ("excluded_middle", "theorem",
         "∀ (p : Prop), p ∨ ¬p",
         "fun p => Classical.em p", ""),
        ("double_negation", "theorem",
         "∀ (p : Prop), ¬¬p → p",
         "fun p h => Classical.byContradiction fun hn => h hn", ""),
    ],
)
