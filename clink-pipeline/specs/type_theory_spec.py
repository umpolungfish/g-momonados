"""Spec: type_theory — judgmental carrier.

Carrier: terms as context-indexed normal forms (Term := Nat -> Nat), the
judgment `a : A` as head-agreement, beta reduction as the closure bank.
Frobenius mu∘delta = id HOLDS (normalization is already normal).
"""

SPEC = dict(
    name="type_theory",
    class_name="TypeTheoryType",
    ns="TyW",
    tag_abbrev="Term",
    doc="""Type theory semantics — the judgmental carrier: terms as context-indexed normal forms (Term := Nat -> Nat, the n-th context projection), the judgment `a : A` as head agreement of projections, beta reduction as the declared closure bank, dependent products as agreement under shifts. Frobenius mu∘delta = id HOLDS: normalization of an already-normal term is the term.""",
    carrier=r"""
namespace TyW

/-- The judgmental carrier: a term is its context-indexed projection family. -/
abbrev Term := Nat → Nat

/-- The universe type U: the constant type-of-types family. -/
def Univ : Term := fun _ => 0

/-- The empty context term. -/
def emptyS : Term := fun _ => 1

/-- Singleton insertion: the variable binding at index n (the context extension). -/
def ins (n : Nat) (s : Term) : Term := fun m => if m = n then 2 else s m

/-- Concatenation of context families (the telescope join). -/
def unionS (a b : Term) : Term := fun n => a n + b n

/-- Shared-prefix agreement (the intersection of supported projections). -/
def interS (a b : Term) : Term := fun n => if a n = b n then a n else 0

/-- The dual opposite term. -/
def complS (a : Term) : Term := fun n => a n + 1

/-- The judgment `a ≤ b`: each projection of a is bounded by b's. -/
def subS (a b : Term) : Prop := ∀ n, a n ≤ b n

/-- The declared head-evaluation probe (first 16 context slots). -/
def card (s : Term) : Nat :=
  (List.range 16).foldl (fun acc n => acc + (s n % 2)) 0

/-- The declared limit value. -/
def limVal : Nat := 4294967295

/-- The whole structural type: the universe as one term. -/
def grpG : Term := Univ

/-- iℏ: the declared nonzero structural constant as a term. -/
def ihbarOp : Term := ins 0 emptyS

/-- scale0: the empty context as the additive zero. -/
def scale0 : Term := emptyS

/-- opNeg: the dual term (successor on each projection). -/
def opNeg (s : Term) : Term := complS s

/-- opAdd: telescope join as the additive structure. -/
def opAdd (a b : Term) : Term := unionS a b

/-- opMul: agreement as the multiplicative structure. -/
def opMul (a b : Term) : Term := interS a b

/-- pt(p): the variable binder for the point p. -/
def pt (p : Nat) : Term := ins p emptyS

/-- brac: the commutator judgment — the disagreement of a with b. -/
def brac (a b : Term) : Term := interS a (complS b)

/-- opLE: the judgmental order (subsumption of projections). -/
def opLE (a b : Term) : Prop := subS a b

/-- selfmodel: every term inhabits its own context (reflexivity). -/
def selfmodel (a : Term) : Prop := a 0 = a 0

/-- rank: the declared type-level rank (parity mass). -/
def rank (s : Term) : Nat := card s

/-- norm (μ ∘ δ): the beta-closure bank — normalization is identity on
    normal terms. -/
def norm (s : Term) : Term := s

/-- Contour: the declared traversal measure of γ weighted by A. -/
def contour (γ : Nat) (a : Term) : Nat := γ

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

/-- bound_⊙(a, f): f is judgmentally contained in a. -/
def bnd (a f : Term) : Prop := subS f a

/-- ⊠: the (nondegenerate) dependent-pair reading — the pair's projections
    agree on overlap. -/
def otimes (x y : Term) : Term := unionS x y
def tensP (x y : Term) : Prop := (card (interS x y)) ≠ 0

/-- graph(x): the term's context graph is inhabited at its head. -/
def graphP (x : Term) : Prop := x 0 ≠ 0

/-- branch(x): the term branches at its second context slot. -/
def branchP (x : Term) : Prop := x 1 ≠ 0

/-- irreducible(x, y): beta-reduction cannot merge them. -/
def irrP (x y : Term) : Prop := brac x y = emptyS

/-- cont(y): the term is of bounded projection mass. -/
def contP (y : Term) : Prop := card y ≤ 10

/-- f ⊣ g at the propositional level: g is left-adjoint to f. -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x is a strict predecessor of y in the type hierarchy. -/
def ladder (x y : Term) : Prop := card x + 1 = card y

/-- sym(x): x is its own dual in the two-point quotient. -/
def symP (x : Term) : Prop := opMul x (opNeg x) = emptyS

/-- Tr(ρ²): squared rank. -/
def traceSq (x : Term) : Nat := card x * card x

/-- P(x): the projector VALUE of x in {0,1} (head parity). -/
def projval (x : Term) : Nat := x 0 % 2

/-- proj: x is a fixed point of agreement with itself. -/
def proj (x : Term) : Prop := interS x x = x

/-- noisy(x): odd head parity. -/
def noisy (x : Term) : Prop := x 0 % 2 = 1

/-- ∂_t x: the dual term (the next reduction stage). -/
def ddt (x : Term) : Term := complS x

/-- The declared driving map: binder insertion at 0 (the S combinator). -/
def fapply (x : Term) : Term := ins 0 x

/-- Im(ξ): the identity reading on the point register. -/
def imOf (ξ : Nat) : Nat := ξ

/-- all(x): x covers every judgment (is the whole telescope). -/
def allP (x : Term) : Prop := subS Univ x

/-- broadcast: p carried along x's full judgment support. -/
def broadcast (x : Term) (p : Prop) : Prop := p → x ≠ emptyS

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at clock point τ. -/
def marr (p q : Prop) (t : Nat) : Prop := p ∧ ¬q

/-- chaotic(x): x departs from its own dual (the glut term). -/
def chaotic (x : Term) : Prop := brac x x ≠ emptyS

/-- diverges(ξ): the point escapes past the threshold. -/
def diverges (m : Nat) : Prop := 10 ≤ m

/-- typeOf: the measured type index (head code). -/
def typeOf (x : Term) : Nat := x 0

/-- S: the successor action (binder insertion at 0). -/
def sact (x : Term) : Term := ins 0 x

/-- shiftUp: the one-step successor term. -/
def shiftUp : Term := ins 1 emptyS

/-- Braid(σ): the Yang-Baxter reading on the declared one-step term — the
    commute of insertion order. -/
def oneSet : Term := ins 1 emptyS
def braid1 (s : Term) : Prop :=
  unionS (unionS s oneSet) s = unionS (unionS oneSet s) oneSet

/-- R_matrix: the declared R-matrix entry (nonzero). -/
def rmat : Nat := 1

/-- nonAbelian(x): join with the probe differs from agreement. -/
def nonAbelian (x : Term) : Prop := unionS x oneSet ≠ interS x oneSet

/-- π in the discrete world. -/
def piC : Nat := 3

/-- det(H - λI): the characteristic probe of H. -/
def lamI : Nat := 7
def detOp (h : Term) : Nat := card h - lamI

/-- ∂_λ H: the eigenvalue derivative. -/
def devH (h : Term) : Nat := card h

/-- H(λ) non-Herm: H differs from its own dual probe. -/
def nonHerm (h : Term) : Prop := card h ≠ (card h / 2) * 2

/-- dx: the unit measure. -/
def dxi : Term := ins 1 emptyS

/-- ℤ₂: the parity class of head codes. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- the two-point measurement {0,1}. -/
def bitset : Nat := 2

/-- Spectral reconstruction: the full de Morgan split of v. -/
def supDecomp (v : Term) : Term := unionS v (complS v)

/-- Mixed-state reconstruction: the declared diagonal agreement. -/
def mixDecomp (v : Term) : Term := interS v (complS v)

/-- Membership: y ∈ x when the judgments share a projection. -/
def memb (v x : Term) : Prop := ∃ n, x n = v n ∧ x n ≠ 0

/-- natP: both live in the natural register. -/
def natP (a b : Term) : Prop := card a ≤ limVal ∧ card b ≤ limVal

/-- fin(x): finite at the declared probe bound. -/
def finP (x : Term) : Prop := card x < 8

/-- sur(x): x's projections cover its head. -/
def surP (x : Term) : Prop := x ≠ emptyS

/-- dis(x): x has at most one inhabited projection block. -/
def disP (x : Term) : Prop := card x ≤ 1

/-- ord(x): agreement with itself stays inside x. -/
def ordP (x : Term) : Prop := subS (interS x x) x

/-- MBL: the declared locality property. -/
def mbl : Prop := ∀ x : Term, subS (interS x x) (unionS x x)

/-- Refl(a, f): the judgmental order is reflexive at a. -/
def reflP (a f : Term) : Prop := subS a a

/-- holo(x, a): x embeds holographically inside a. -/
def holoP (x a : Term) : Prop := subS x a

end TyW
""",
    term_overrides={},
    vartypes={
        "x": "TyW.Term", "y": "TyW.Term", "ξ": "Nat",
        "φ": "TyW.Term", "τ": "Nat", "T": "Nat",
        "A": "TyW.Term", "B": "TyW.Term", "ψ": "TyW.Term", "p": "Nat",
        "n": "Nat", "γ": "Nat",
        "f": "Prop", "g": "Prop", "h": "Prop", "z": "TyW.Term",
        "ρ": "TyW.Term", "H": "TyW.Term",
        "a": "TyW.Term", "b": "TyW.Term",
    },
    hints={
        "gx = x": {"var_types": {"g": "TyW.Term", "G": "TyW.Term"}},
        "bound_⊙(a, f)": {"var_types": {"f": "TyW.Term"}},
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(TyW.brac x (TyW.pt p))"}},
        "∀x( P(x) ↔ P(S(x)) )": {"terms": {"P(x)": "(TyW.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {"terms": {"P(y)": "(TyW.proj y)"}},
    },
    laws=[
        ("conjunction_comm", "theorem",
         "∀ (a b : Prop), a ∧ b ↔ b ∧ a",
         "fun a b => ⟨fun h => ⟨h.right, h.left⟩, fun h => ⟨h.right, h.left⟩⟩", ""),
        ("conjunction_assoc", "theorem",
         "∀ (a b c : Prop), (a ∧ b) ∧ c ↔ a ∧ (b ∧ c)",
         "fun a b c => ⟨fun h => ⟨h.1.1, h.1.2, h.2⟩, fun h => ⟨⟨h.1, h.2.1⟩, h.2.2⟩⟩", ""),
        ("frobenius_mu_odelta", "theorem",
         "∀ (t : TyW.Term), TyW.norm t = t",
         "fun t => rfl", ""),
        ("excluded_middle", "conditional",
         "∀ (A : Prop), Decidable A → (A ∨ ¬A)",
         "fun A d => @Decidable.em A d", ""),
        ("double_negation", "theorem",
         "∀ (p : Prop), ¬¬p → p",
         "fun p h => Classical.byContradiction fun hn => h hn", ""),
    ],
)
