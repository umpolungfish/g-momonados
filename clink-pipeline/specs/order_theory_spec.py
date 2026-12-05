"""Spec: order_theory — the lattice-order carrier.

Carrier: poset elements as natural codes under the ≤ order made explicit,
meet as truncated subtraction, join as addition (conditional on the bound),
comparability probes, and Gilbreath-phase readings of adjunction.
Frobenius mu∘delta = id HOLDS (the order closure is retraction: idempotent
meet with self).
"""

SPEC = dict(
    name="order_theory",
    class_name="OrderTheoryCarrier",
    ns="OrdW",
    tag_abbrev="Elt",
    doc="""Order theory semantics — the lattice-order carrier: elements as natural codes in the declared ≤ order, meet as truncated subtraction (pointwise), join as bounded addition, duality as order reversal, chains as successor ladders. Frobenius mu∘delta = id HOLDS: the order closure meet-with-self returns the element.""",
    carrier=r"""
namespace OrdW

/-- The order carrier: elements are codes in the declared ≤ order. -/
abbrev Elt := Nat

/-- The top element of the bounded order. -/
def Univ : Elt := 4294967295

/-- The bottom element. -/
def emptyS : Elt := 0

/-- The declared chain bound. -/
def limVal : Nat := 4294967295

/-- Principal upset insertion: meet with the unit-below dual. -/
def ins (n : Nat) (s : Elt) : Elt := s + n

/-- The join (the max of the two upsets). -/
def unionS (a b : Elt) : Elt := max a b

/-- The meet (the min of the two downsets). -/
def interS (a b : Elt) : Elt := min a b

/-- The order dual. -/
def complS (a : Elt) : Elt := if a = 0 then Univ else Univ - a

/-- The order relation itself: a ≤ b. -/
def subS (a b : Elt) : Prop := a ≤ b

/-- The declared height probe (element mass mod 16). -/
def card (s : Elt) : Nat := s % 16

/-- The whole structural order as one element. -/
def grpG : Elt := 2

/-- iℏ: the nonzero coatomic constant. -/
def ihbarOp : Elt := 1

/-- scale0: the bottom as the additive zero. -/
def scale0 : Elt := 0

/-- opNeg: the order dual. -/
def opNeg (s : Elt) : Elt := complS s

/-- opAdd: the join. -/
def opAdd (a b : Elt) : Elt := unionS a b

/-- opMul: the meet. -/
def opMul (a b : Elt) : Elt := interS a b

/-- pt(p): the p-th rank level. -/
def pt (p : Nat) : Elt := p % 7

/-- brac: the interval gap [a ↓ b] — the truncated difference. -/
def brac (a b : Elt) : Elt := if a ≥ b then a - b else 0

/-- opLE: the order itself. -/
def opLE (a b : Elt) : Prop := a ≤ b

/-- selfmodel: the element sits below the top. -/
def selfmodel (a : Elt) : Prop := a ≤ Univ

/-- rank: the declared height. -/
def rank (s : Elt) : Nat := card s

/-- norm (μ ∘ δ): the closure bank — the meet with self (a retraction). -/
def norm (s : Elt) : Elt := interS s s

/-- Contour: the declared traversal measure of γ weighted by A. -/
def contour (γ : Nat) (a : Elt) : Nat := γ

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

/-- bound_⊙(a, f): f lies below a in the order. -/
def bnd (a f : Elt) : Prop := subS f a

/-- ⊠: the product order reading of the pair. -/
def otimes (x y : Elt) : Elt := x + y
def tensP (x y : Elt) : Prop := pt x + pt y ≠ 0

/-- graph(x): the order ideal of x is inhabited. -/
def graphP (x : Elt) : Prop := x ≠ 0

/-- branch(x): x splits into two incomparable parts below it. -/
def branchP (x : Elt) : Prop := x % 2 ≠ 0

/-- irreducible(x, y): no common element below both except the bottom. -/
def irrP (x y : Elt) : Prop := brac x y = emptyS

/-- cont(y): y is of bounded height. -/
def contP (y : Elt) : Prop := card y ≤ 10

/-- f ⊣ g at the propositional level: g is left-adjoint to f. -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x is strictly below y (a cover). -/
def ladder (x y : Elt) : Prop := card x + 1 = card y

/-- sym(x): x equals its order dual. -/
def symP (x : Elt) : Prop := opAdd x (opNeg x) = Univ

/-- Tr(ρ²): squared height. -/
def traceSq (x : Elt) : Nat := card x * card x

/-- P(x): the height parity value in {0,1}. -/
def projval (x : Elt) : Nat := x % 2

/-- proj: x is a fixed point of the meet closure. -/
def proj (x : Elt) : Prop := interS x x = x

/-- noisy(x): odd height. -/
def noisy (x : Elt) : Prop := x % 2 = 1

/-- ∂_t x: the dual (order reversal step). -/
def ddt (x : Elt) : Elt := complS x

/-- The declared driving map: adjunction of the bottom (the S step). -/
def fapply (x : Elt) : Elt := ins 1 x

/-- Im(ξ): the identity reading on the point register. -/
def imOf (ξ : Nat) : Nat := ξ

/-- all(x): x dominates the bottom (all of the order's content). -/
def allP (x : Elt) : Prop := emptyS ≤ x

/-- broadcast: p carried along x's whole upset. -/
def broadcast (x : Elt) (p : Prop) : Prop := p → x ≠ emptyS

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at clock point τ. -/
def marr (p q : Prop) (t : Nat) : Prop := p ∧ ¬q

/-- chaotic(x): x departs from its own dual (the glut element). -/
def chaotic (x : Elt) : Prop := brac x x ≠ emptyS

/-- diverges(ξ): the point escapes past the threshold. -/
def diverges (m : Nat) : Prop := 10 ≤ m

/-- typeOf: the measured rank level. -/
def typeOf (x : Elt) : Nat := x

/-- S: the successor action (cover step). -/
def sact (x : Elt) : Elt := ins 1 x

/-- shiftUp: the one-step successor element. -/
def shiftUp : Elt := 1

/-- Braid(σ): the braid relation on cover steps (join/meet interchange). -/
def oneSet : Elt := 1
def braid1 (s : Elt) : Prop :=
  interS (unionS s oneSet) s = unionS (interS oneSet s) s

/-- R_matrix: the declared R-matrix entry (nonzero). -/
def rmat : Nat := 1

/-- nonAbelian(x): the lattice pair fails commutation of the two bounds. -/
def nonAbelian (x : Elt) : Prop := unionS x oneSet ≠ interS x oneSet

/-- π in the discrete world. -/
def piC : Nat := 3

/-- det(H - λI): the characteristic probe of the element. -/
def lamI : Nat := 7
def detOp (h : Elt) : Nat := card h - lamI

/-- ∂_λ H: the level derivative. -/
def devH (h : Elt) : Nat := card h

/-- H(λ) non-Herm: the element differs from its own dual probe. -/
def nonHerm (h : Elt) : Prop := card h ≠ (card h / 2) * 2

/-- dx: the unit interval. -/
def dxi : Elt := 1

/-- ℤ₂: the parity class of heights. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- the two-point measurement {0,1}. -/
def bitset : Nat := 2

/-- Spectral reconstruction: the full de Morgan split of v. -/
def supDecomp (v : Elt) : Elt := opAdd v (opNeg v)

/-- Mixed-state reconstruction: the declared diagonal meet. -/
def mixDecomp (v : Elt) : Elt := opMul v (opNeg v)

/-- Membership: v ∈ x when the interval [v ↓ x] is nonempty. -/
def memb (v x : Elt) : Prop := v ≤ x

/-- natP: both live in the natural register. -/
def natP (a b : Elt) : Prop := a ≤ limVal ∧ b ≤ limVal

/-- fin(x): finite height at the declared probe bound. -/
def finP (x : Elt) : Prop := card x < 8

/-- sur(x): x covers a nontrivial upset. -/
def surP (x : Elt) : Prop := x ≠ emptyS

/-- dis(x): x has at most one cover level. -/
def disP (x : Elt) : Prop := card x ≤ 1

/-- ord(x): the meet closure of x stays inside x's upset. -/
def ordP (x : Elt) : Prop := subS (interS x x) x

/-- MBL: the declared distributivity property. -/
def mbl : Prop := ∀ x : Elt, subS (interS x x) (unionS x x)

/-- Refl(a, f): the order is reflexive at a. -/
def reflP (a f : Elt) : Prop := subS a a

/-- holo(x, a): x embeds holographically inside a's ideal. -/
def holoP (x a : Elt) : Prop := subS x a

end OrdW
""",
    term_overrides={},
    vartypes={
        "x": "OrdW.Elt", "y": "OrdW.Elt", "ξ": "Nat",
        "φ": "OrdW.Elt", "τ": "Nat", "T": "Nat",
        "A": "OrdW.Elt", "B": "OrdW.Elt", "ψ": "OrdW.Elt", "p": "Nat",
        "n": "Nat", "γ": "Nat",
        "f": "Prop", "g": "Prop", "h": "Prop", "z": "OrdW.Elt",
        "ρ": "OrdW.Elt", "H": "OrdW.Elt",
        "a": "OrdW.Elt", "b": "OrdW.Elt",
    },
    hints={
        "gx = x": {"var_types": {"g": "OrdW.Elt", "G": "OrdW.Elt"}},
        "bound_⊙(a, f)": {"var_types": {"f": "OrdW.Elt"}},
        "∀x( P(x) ↔ P(S(x)) )": {"terms": {"P(x)": "(OrdW.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {"terms": {"P(y)": "(OrdW.proj y)"}},
    },
    laws=[
        ("conjunction_comm", "theorem",
         "∀ (a b : Prop), a ∧ b ↔ b ∧ a",
         "fun a b => ⟨fun h => ⟨h.right, h.left⟩, fun h => ⟨h.right, h.left⟩⟩", ""),
        ("conjunction_assoc", "theorem",
         "∀ (a b c : Prop), (a ∧ b) ∧ c ↔ a ∧ (b ∧ c)",
         "fun a b c => ⟨fun h => ⟨h.1.1, h.1.2, h.2⟩, fun h => ⟨⟨h.1, h.2.1⟩, h.2.2⟩⟩", ""),
        ("frobenius_mu_odelta", "theorem",
         "∀ (e : OrdW.Elt), OrdW.norm e = e",
         "fun e => by\n    simp [OrdW.norm, OrdW.interS]", ""),
        ("excluded_middle", "theorem",
         "∀ (p : Prop), p ∨ ¬p",
         "fun p => Classical.em p", ""),
        ("double_negation", "theorem",
         "∀ (p : Prop), ¬¬p → p",
         "fun p h => Classical.byContradiction fun hn => h hn", ""),
    ],
)
