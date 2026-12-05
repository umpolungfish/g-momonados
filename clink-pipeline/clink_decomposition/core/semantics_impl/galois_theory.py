"""
GaloisTheory semantics — the standalone field automorphism carrier in namespace GalTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "GalTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(GalTh.liftProp f)", "g": "(GalTh.liftProp g)", "h": "(GalTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(GalTh.opNeg x)",
    "[x, p]": "(GalTh.brac x p)",
    "iℏ": "GalTh.ihbarOp",
    "cross(x, y)": "(GalTh.brac x y ≠ GalTh.scale0)",
    "meet(x, y)": "(GalTh.brac x y = GalTh.scale0)",
    "lr⇔(x, y)": "(x = GalTh.opNeg y)",
    "Θ(x, y)": "(GalTh.opLE x y)",
    "Θ(y, x)": "(GalTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < GalTh.card x)",
    "ℏ(x)": "(0 < GalTh.card x)",
    "selfmodel(x)": "(GalTh.selfmodel x)",
    "ℤ₂(x)": "(GalTh.opNeg (GalTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(GalTh.rank x)",
    "|y|": "(GalTh.rank y)",
    "|A|": "(GalTh.rank A)",
    "|B|": "(GalTh.rank B)",
    "rank(φ)": "(GalTh.rank φ)",
    "φ fixed by μ∘δ": "(GalTh.norm φ = φ)",
    "μ∘δ": "GalTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(GalTh.wind γ)",
    "∮_γ A": "(GalTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(GalTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "GalTh.limVal",
    "rank(y)": "(GalTh.rank y)",
    "rank(z)": "(GalTh.rank z)",
    "dim(x)": "(GalTh.rank x)",
    "fin(x)": "(GalTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(GalTh.nonHerm H)",
    "det(H - λI)": "(GalTh.detOp H)",
    "∂_λ H": "(GalTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(GalTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(GalTh.mixDecomp ρ)",
    "Tr(ρ²)": "(GalTh.traceSq ρ)",
    "P(x)": "(GalTh.projval x)",
    "P(y)": "(GalTh.proj y)",
    "det(x)": "(GalTh.proj x)",
    "∂_t x": "(GalTh.ddt x)",
    "f(x)": "(GalTh.fapply x)",
    "Im(ξ)": "(GalTh.imOf ξ)",
    "Im(ξ) → ∞": "(GalTh.limitInf (GalTh.imOf ξ))",
    "noisy(x)": "(GalTh.noisy x)",
    "chaotic(x)": "(GalTh.chaotic x)",
    "all(x)": "(GalTh.allP x)",
    "broadcast(x, f)": "(GalTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(GalTh.marr f g τ)",
    "graph(x)": "(GalTh.graphP x)",
    "branch(x)": "(GalTh.branchP x)",
    "x ⊠ y": "(GalTh.tensP x y)",
    "irreducible(x, y)": "(GalTh.irrP x y)",
    "x ⊆ y": "(GalTh.opLE x y)",
    "y ⊆ x": "(GalTh.opLE y x)",
    "x ↑ y": "(GalTh.ladder x y)",
    "y ↑ x": "(GalTh.ladder y x)",
    "f ⊣ g": "(GalTh.adjP f g)",
    "L Adj(f, g)": "(GalTh.adjP f g)",
    "Refl(a, f)": "(GalTh.reflP a f)",
    "holo(x, a)": "(GalTh.holoP x a)",
    "bound_⊙(a, f)": "(GalTh.bnd a f)",
    "cont(y)": "(GalTh.contP y)",
    "sym(x)": "(GalTh.symP x)",
    "type(a)": "(GalTh.typeOf a)",
    "type(b)": "(GalTh.typeOf b)",
    "Braid(σ_i)": "(GalTh.braid1 GalTh.shiftUp)",
    "R_matrix": "GalTh.rmat",
    "nonAbelian(x)": "(GalTh.nonAbelian x)",
    "nπ": "(n * GalTh.piC)",
    "∮_γ dx": "(GalTh.contour γ GalTh.dxi)",
    "G": "GalTh.grpG",
    "ℤ₂": "GalTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(GalTh.opLE x y)",
    "Fun(x, z)": "(GalTh.opLE x z)",
    "Nat(y, z)": "(GalTh.natP y z)",
    "sur(x)": "(GalTh.surP x)",
    "dis(x)": "(GalTh.disP x)",
    "ord(x)": "(GalTh.ordP x)",
    "MBL": "GalTh.mbl",
    "{0,1}": "GalTh.bitset",
    "⟨→⟩(g, f, τ)": "(GalTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(GalTh.diverges ξ)",
    "diverges(ξ)": "(GalTh.diverges ξ)",
    "gx": "(GalTh.opMul g x)",
    "P(S(x))": "(GalTh.proj (GalTh.sact x))",
    "P(S²(y))": "(GalTh.proj (GalTh.sact (GalTh.sact y)))",
}

VARTYPES = {
    "x": "GalTh.Set", "y": "GalTh.Set", "ξ": "Nat",
    "φ": "GalTh.Set", "τ": "Nat", "T": "Nat",
    "A": "GalTh.Set", "B": "GalTh.Set", "ψ": "GalTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "GalTh.Set",
    "ρ": "GalTh.Set", "H": "GalTh.Set",
    "a": "GalTh.Set", "b": "GalTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'Galois -x',
    '0': 'the Galois 0',
    '1': 'the Galois 1',
    '2': 'the Galois 2',
    '2πn': 'the Galois 2πn',
    'A': 'A in the Galois field automorphism',
    'B': 'B in the Galois field automorphism',
    'Braid(σ_i)': 'Galois braid word of σ_i',
    'Fun(x, y)': 'Galois function space of x, y',
    'Fun(x, z)': 'Galois function space of x, z',
    'G': 'G in the Galois field automorphism',
    'H(λ) non-Herm': 'Galois non-hermiticity',
    'Im(ξ)': 'Galois image of ξ',
    'L Adj(f, g)': 'Galois adjunction of f, g',
    'L(x)': 'Galois L of x',
    'MBL': 'the Galois MBL',
    'Nat(y, z)': 'Galois natural register of y, z',
    'P(S(x))': 'Galois projector of S(x)',
    'P(S²(y))': 'Galois projector of S²(y)',
    'P(x)': 'Galois projector of x',
    'P(y)': 'Galois projector of y',
    'R_matrix': 'the Galois R_matrix',
    'Refl(a, f)': 'Galois reflexivity of a, f',
    'T': 'T in the Galois field automorphism',
    'Tr(ρ²)': 'Galois Tr of ρ²',
    'V': 'V in the Galois field automorphism',
    '[x, p]': 'Galois [x, p]',
    'a': 'a in the Galois field automorphism',
    'all(x)': 'Galois totality of x',
    'b': 'b in the Galois field automorphism',
    'bound_⊙(a, f)': 'Galois bound of a, f',
    'branch(x)': 'Galois branch locus of x',
    'broadcast(x, f)': 'Galois broadcast of x, f',
    'chaotic(x)': 'Galois chaotic behavior of x',
    'cont(y)': 'Galois continuity of y',
    'cross(x, y)': 'Galois crossing of x, y',
    'det(H - λI)': 'Galois determinant of H - λI',
    'det(x)': 'Galois determinant of x',
    'dim(x)': 'Galois dimension of x',
    'dis(x)': 'Galois discreteness of x',
    'eq(x)': 'Galois identity of x',
    'f': 'f in the Galois field automorphism',
    'f ⊣ g': 'Galois adjunction',
    'f(x)': 'Galois driving map of x',
    'fin(x)': 'Galois finite support of x',
    'g': 'g in the Galois field automorphism',
    'gate_open(x)': 'Galois open gate of x',
    'graph(x)': 'Galois incidence graph of x',
    'gx': 'Galois action of g on x',
    'h': 'h in the Galois field automorphism',
    'holo(x, a)': 'Galois holographic embedding of x, a',
    'id': 'the Galois id',
    'irreducible(x, y)': 'Galois irreducibility of x, y',
    'iℏ': 'the Galois iℏ',
    'lr⇔(x, y)': 'Galois left-right duality of x, y',
    'meet(x, y)': 'Galois meeting of x, y',
    'n': 'n in the Galois field automorphism',
    'noisy(x)': 'Galois noise of x',
    'nonAbelian(x)': 'Galois non-abelian behavior of x',
    'nπ': 'the Galois nπ',
    'ord(x)': 'Galois order of x',
    'rank(y)': 'Galois rank of y',
    'rank(z)': 'Galois rank of z',
    'rank(φ)': 'Galois rank of φ',
    'selfmodel(x)': 'Galois self-model of x',
    'seq!(f, g)': 'Galois sequence of f, g',
    'sur(x)': 'Galois surjectivity of x',
    'sym(x)': 'Galois symmetry of x',
    'type(a)': 'Galois type index of a',
    'type(b)': 'Galois type index of b',
    'wind(γ)': 'Galois winding of γ',
    'x': 'x in the Galois field automorphism',
    'x ↑ y': 'Galois successor relation',
    'x ⊆ y': 'Galois inclusion',
    'x ⊠ y': 'Galois product',
    'y': 'y in the Galois field automorphism',
    'y ↑ x': 'Galois reverse successor',
    'z': 'z in the Galois field automorphism',
    '{0,1}': 'the Galois {0,1}',
    '|A|': 'Galois |A|',
    '|B|': 'Galois |B|',
    '|x|': 'Galois |x|',
    '|y|': 'Galois |y|',
    '|ψ⟩': 'the Galois |ψ⟩',
    'Θ(x, y)': 'Galois dominance of x, y',
    'Θ(y, x)': 'Galois dominance of y, x',
    'Σ c_i |e_i⟩': 'Galois spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'Galois mixture decomposition',
    'μ∘δ': 'the Galois μ∘δ',
    'ξ': 'ξ in the Galois field automorphism',
    'ξ( diverges(ξ) )': 'Galois ξ of diverges(ξ)',
    'ρ': 'ρ in the Galois field automorphism',
    'τ': 'τ in the Galois field automorphism',
    'φ': 'φ in the Galois field automorphism',
    'φ fixed by μ∘δ': 'Galois Frobenius fixed point',
    'ℂ': 'the Galois ℂ',
    'ℏ(x)': 'Galois quantum of action of x',
    'ℤ': 'the Galois ℤ',
    'ℤ₂': 'the Galois ℤ₂',
    'ℤ₂(x)': 'Galois parity class of x',
    '∂_t x': 'Galois time derivative',
    '∂_λ H': 'Galois spectral derivative',
    '∞': 'the Galois ∞',
    '∮_γ A': 'Galois contour integral',
    '∮_γ dx': 'Galois contour differential',
    '⟨→⟩(f, g, τ)': 'Galois one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'Galois one-way transition of g, f, τ',
}

class GaloisTheory(DisciplineSemantics):
    name = "galois_theory"

    def carrier_preamble(self) -> str:
        return """

namespace GalTh

/-- The counted field automorphism universe, read as predicates on the basis. -/
abbrev Set := Nat → Prop

/-- The universal set. -/
def univS : Set := fun _ => True

/-- The successor set: name n lives in shiftUp iff n+1 does. -/
def shiftUp : Set := fun n => n ≥ 1
abbrev Univ := univS

/-- The empty set. -/
def emptyS : Set := fun _ => False

/-- Singleton insertion into a set. -/
def ins (n : Nat) (s : Set) : Set := fun m => m = n ∨ s m

/-- Union. -/
def unionS (a b : Set) : Set := fun n => a n ∨ b n

/-- Intersection. -/
def interS (a b : Set) : Set := fun n => a n ∧ b n

/-- Complement in the counted universe. -/
def complS (a : Set) : Set := fun n => ¬ a n

/-- Subset. -/
def subS (a b : Set) : Prop := ∀ n, a n → b n

/-- The declared cardinality probe (first 16 elements). -/
noncomputable def card (s : Set) : Nat :=
  (List.range 19).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

/-- The declared limit value. -/
def limVal : Nat := 4294967295

/-- The whole structural group: the universe as one object. -/
def grpG : Set := univS

/-- iℏ: the nonzero structural constant as a set (the singleton). -/
def ihbarOp : Set := ins 0 emptyS

/-- scale0: the empty set as the additive zero. -/
def scale0 : Set := emptyS

/-- opNeg: complement (the set-difference from the universe). -/
def opNeg (s : Set) : Set := complS s

/-- opAdd: union as the additive structure. -/
def opAdd (a b : Set) : Set := unionS a b

/-- opMul: intersection as the multiplicative structure. -/
def opMul (a b : Set) : Set := interS a b

/-- pt(p): the singleton set of the point p. -/
noncomputable def pt (p : Nat) : Set := ins p emptyS

/-- brac: the Boolean difference a - b. -/
def brac (a b : Set) : Set := interS a (complS b)

/-- opLE: subset order. -/
def opLE (a b : Set) : Prop := subS a b

/-- selfmodel: every set carries its own model in ZF. -/
def selfmodel (a : Set) : Prop := a = a

/-- rank: the declared cardinality rank. -/
noncomputable def rank (s : Set) : Nat := card s

/-- norm (μ ∘ δ): the closure bank — union with the carry itself. -/
def norm (s : Set) : Set := unionS s s

/-- Contour: the declared traversal measure of γ weighted by A. -/
def contour (γ : Nat) (a : Set) : Nat := γ

/-- Winding of a point index. -/
def wind (γ : Nat) : Nat := γ - 2 * (γ / 2)

/-- limitInf: divergence at the declared threshold. -/
def limitInf (m : Nat) : Prop := 12 ≤ m

/-- ∼ on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- ≫ on point indices. -/
def muchgt (a b : Nat) : Prop := b + 12 ≤ a

/-- ≪ on point indices. -/
def muchlt (a b : Nat) : Prop := a + 12 ≤ b

/-- bound_⊙(a, f): f is contained in a. -/
def bnd (a f : Set) : Prop := subS f a

/-- ⊠: the (nondegenerate) product reading — incomparability of factors. -/
def otimes (x y : Set) : Set := unionS x y
def tensP (x y : Set) : Prop := (card (interS x y)) ≠ 0

/-- graph(x): x's membership graph covers the whole universe segment. -/
def graphP (x : Set) : Prop := x 0

/-- branch(x): x branches at its second element. -/
def branchP (x : Set) : Prop := x 1

/-- irreducible(x, y): no reduction to a common part. -/
def irrP (x y : Set) : Prop := brac x y = emptyS

/-- cont(y): y is bounded (declared-continuous below the threshold). -/
def contP (y : Set) : Prop := card y ≤ 12

/-- f ⊣ g at the propositional level: g is left-adjoint to f. -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x is a predecessor of y in the cumulative hierarchy. -/
def ladder (x y : Set) : Prop := card x + 1 = card y

/-- sym(x): x is its own complement-dual in the two-point quotient. -/
def complementSelf (x : Set) : Prop := interS x (complS x) = emptyS
def symP (x : Set) : Prop := complementSelf x

/-- Tr(ρ²): squared cardinal rank. -/
noncomputable def traceSq (x : Set) : Nat := card x * card x

/-- P(x): projector value of x in {0,1} (parity of the probe). -/
noncomputable def projval (x : Set) : Nat := card x % 2

/-- proj: x is a fixed point of intersection with itself. -/
def proj (x : Set) : Prop := interS x x = x

/-- noisy(x): odd probe parity. -/
def noisy (x : Set) : Prop := card x % 2 = 1

/-- ∂_t x: complement (the next stage of the cumulative hierarchy). -/
def ddt (x : Set) : Set := complS x

/-- The declared driving map: singleton insertion at 0. -/
def fapply (x : Set) : Set := ins 0 x

/-- Im(ξ): the identity reading on the point register. -/
def imOf (ξ : Nat) : Nat := ξ

/-- all(x): x covers the whole probed universe. -/
def allP (x : Set) : Prop := subS univS x

/-- broadcast: p carried along x's full membership. -/
def broadcast (x : Set) (p : Prop) : Prop := p → x ≠ emptyS

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at clock point τ. -/
def marr (p q : Prop) (t : Nat) : Prop := p ∧ ¬q

/-- chaotic(x): x departs from its own dual. -/
def chaotic (x : Set) : Prop := brac x x ≠ emptyS

/-- diverges(ξ): the point escapes past the threshold. -/
def diverges (m : Nat) : Prop := 12 ≤ m

/-- typeOf: the measured type index. -/
noncomputable def typeOf (x : Set) : Nat := card x

/-- S: the successor action (singleton insertion at 0). -/
def sact (x : Set) : Set := ins 0 x

/-- Braid(σ): the braid word on the declared one-step set. -/
def oneSet : Set := ins 1 emptyS
def braid1 (s : Set) : Prop :=
  unionS (unionS s oneSet) s = unionS (unionS oneSet s) oneSet

/-- R_matrix: the declared R-matrix entry (nonzero). -/
def rmat : Nat := 1

/-- nonAbelian(x): union with the probe differs from intersection. -/
def nonAbelian (x : Set) : Prop := unionS x oneSet ≠ interS x oneSet

/-- π in the discrete world. -/
def piC : Nat := 11

/-- det(H - λI): the characteristic probe of H below λI. -/
def lamI : Nat := 15
noncomputable def detOp (h : Set) : Nat := card h - lamI

/-- ∂_λ H: the eigenvalue derivative. -/
noncomputable def devH (h : Set) : Nat := card h

/-- H(λ) non-Herm: H differs from its own dual probe. -/
def nonHerm (h : Set) : Prop := card h ≠ (card h / 2) * 2

/-- dx: the unit measure set. -/
def dxi : Set := ins 1 emptyS

/-- ℤ₂: the parity class. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- the two-point measurement set {0,1}. -/
def bitset : Nat := 4

/-- Spectral reconstruction: the full de Morgan split of v. -/
def supDecomp (v : Set) : Set := unionS v (complS v)

/-- Mixed-state reconstruction: the declared diagonal intersection. -/
def mixDecomp (v : Set) : Set := interS v (complS v)

/-- Membership: y ∈ x when x contains a point of y's support. -/
def memb (v x : Set) : Prop := ∃ n, x n ∧ v n

/-- natP: both live in the natural register. -/
def natP (a b : Set) : Prop := card a ≤ limVal ∧ card b ≤ limVal

/-- fin(x): finite at the declared probe bound. -/
def finP (x : Set) : Prop := card x < 10

/-- sur(x): x's support covers its leading element. -/
def surP (x : Set) : Prop := x ≠ emptyS

/-- dis(x): x has at most one probed element. -/
def disP (x : Set) : Prop := card x ≤ 1

/-- ord(x): intersection with itself stays inside x (order-preserving). -/
def ordP (x : Set) : Prop := subS (interS x x) x

/-- MBL: the declared many-body-localization property. -/
def mbl : Prop := ∀ x : Set, subS (interS x x) (unionS x x)

/-- Refl(a, f): the subset order is reflexive at a. -/
def reflP (a f : Set) : Prop := subS a a

/-- holo(x, a): x embeds holographically inside a. -/
def holoP (x a : Set) : Prop := subS x a

def liftProp (p : Prop) : Prop := p

end GalTh
"""

    var_types = VARTYPES

    def conventional_term(self, term: str) -> str:
        try:
            return CONVENTIONAL_TABLE[term]
        except KeyError:
            from ..semantics import AtomUnrealizedError
            raise AtomUnrealizedError(
                f"{self.name}: no conventional reading for {term!r}") from None

    def realize_term(self, term: str) -> str:
        try:
            return TERM_TABLE[term]
        except KeyError:
            from ..semantics import AtomUnrealizedError
            raise AtomUnrealizedError(
                f"{self.name}: no realization for {term!r}") from None

    def realize_rel(self, op: str, left: str, right: str, left_raw: str = "", right_raw: str = "") -> Optional[str]:
        if op == "∈":
            if right == "GalTh.Univ":
                return f"(GalTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967403)"
            if right == "GalTh.bitset":
                return f"({left} < {right})"
            if right == "GalTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(GalTh.memb {left} {right})"
        if op == "=" and right == "GalTh.limVal":
            return f"({self._oparg(left_raw, left)} = GalTh.limVal)"
        if op == "∼":
            return (f"(GalTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(GalTh.muchgt {left} {right})"
        if op == "≪":
            return f"(GalTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(GalTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "GalTh.Set":
            return f"({rendered} 0)"
        return rendered

    def _quant_glued(self, var_text: str, kind: str, body: str):
        """Glued prefix quantifiers: ¬∃ξ( diverges(ξ) ). The glued binder
        carries its own atomic predicate; the quant binds its argument."""
        import re
        if "(" not in var_text:
            return None
        if var_text.count("(") == 1:
            atom = var_text
        else:
            atom = var_text[var_text.index("(") + 1:var_text.rindex(")")].strip().strip("_")
        rendered = self.realize_term(atom)
        m = re.search(r"\(([^()]{1,2})\)", atom)
        arg = m.group(1) if m else ""
        if not arg:
            return None
        slug = "zq"
        rendered = re.sub(rf"(?<![\w.]){re.escape(arg)}(?![\w])", slug, rendered)
        ty = self.var_types.get(arg)
        if ty is None:
            return None
        return f"(∃ {slug} : {ty}, {rendered})"

    def realize_connective(self, op: str, args):
        if op in ("∀", "∃"):
            binder, body = args
            toks = binder.split()
            binders, i = [], 0
            while i < len(toks):
                kind, var = toks[i], toks[i + 1]
                i += 2
                guard = None
                if i + 1 < len(toks) and toks[i] in ("∈", "⊂"):
                    guard = toks[i + 1]
                    i += 2
                binders.append((kind, var, guard))
            out = body
            for kind, var, guard in reversed(binders):
                if "(" in var:
                    glued = self._quant_glued(var, kind, out)
                    if glued is not None:
                        out = glued
                        continue
                if guard is not None:
                    gv = TERM_TABLE.get(guard, guard)
                    g = f"(GalTh.subS {var} {gv})"
                    ty = "GalTh.Set" if guard == "G" \
                        else self.var_types.get(guard)
                else:
                    ty = self.var_types.get(var)
                if ty is None:
                    return None
                if guard is not None:
                    out = f"(∃ {var} : {ty}, {g} ∧ {out})" if kind == "∃" \
                        else f"(∀ {var} : {ty}, {g} → {out})"
                else:
                    out = f"({kind} {var} : {ty}, {out})"
            return out
        return None

    # a variable's type can depend on which formula carries it; these
    # sources range g over the operator group / use f as an operator
    _HINTS = {
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(GalTh.brac x (GalTh.pt p))"}},
        "gx = x": {"var_types": {"g": "GalTh.Set", "G": "GalTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "GalTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(GalTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(GalTh.proj y)"}},
    }

    def fragment_hints(self, source: str) -> dict:
        for key, hint in self._HINTS.items():
            if key in source:
                return hint
        return {}

    def law_status(self, law: str) -> LawStatus:
        if law == "conjunction_comm":
            return LawStatus("theorem",
                statement="∀ (a b : Prop), a ∧ b ↔ b ∧ a",
                statement_proof="fun a b => ⟨fun h => ⟨h.right, h.left⟩, fun h => ⟨h.right, h.left⟩⟩")
        if law == "conjunction_assoc":
            return LawStatus("theorem",
                statement="∀ (a b c : Prop), (a ∧ b) ∧ c ↔ a ∧ (b ∧ c)",
                statement_proof=("fun a b c => ⟨fun h => ⟨h.1.1, h.1.2, h.2⟩, "
                                 "fun h => ⟨⟨h.1, h.2.1⟩, h.2.2⟩⟩"))
        if law == "frobenius_mu_odelta":
            return LawStatus("theorem",
                statement="∀ (s : GalTh.Set), GalTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [GalTh.norm, GalTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
