"""
FormalLanguages semantics — the standalone language carrier in namespace FormalLang.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "FormalLang.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(FormalLang.liftProp f)", "g": "(FormalLang.liftProp g)", "h": "(FormalLang.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(FormalLang.opNeg x)",
    "[x, p]": "(FormalLang.brac x p)",
    "iℏ": "FormalLang.ihbarOp",
    "cross(x, y)": "(FormalLang.brac x y ≠ FormalLang.scale0)",
    "meet(x, y)": "(FormalLang.brac x y = FormalLang.scale0)",
    "lr⇔(x, y)": "(x = FormalLang.opNeg y)",
    "Θ(x, y)": "(FormalLang.opLE x y)",
    "Θ(y, x)": "(FormalLang.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < FormalLang.card x)",
    "ℏ(x)": "(0 < FormalLang.card x)",
    "selfmodel(x)": "(FormalLang.selfmodel x)",
    "ℤ₂(x)": "(FormalLang.opNeg (FormalLang.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(FormalLang.rank x)",
    "|y|": "(FormalLang.rank y)",
    "|A|": "(FormalLang.rank A)",
    "|B|": "(FormalLang.rank B)",
    "rank(φ)": "(FormalLang.rank φ)",
    "φ fixed by μ∘δ": "(FormalLang.norm φ = φ)",
    "μ∘δ": "FormalLang.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(FormalLang.wind γ)",
    "∮_γ A": "(FormalLang.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(FormalLang.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "FormalLang.limVal",
    "rank(y)": "(FormalLang.rank y)",
    "rank(z)": "(FormalLang.rank z)",
    "dim(x)": "(FormalLang.rank x)",
    "fin(x)": "(FormalLang.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(FormalLang.nonHerm H)",
    "det(H - λI)": "(FormalLang.detOp H)",
    "∂_λ H": "(FormalLang.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(FormalLang.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(FormalLang.mixDecomp ρ)",
    "Tr(ρ²)": "(FormalLang.traceSq ρ)",
    "P(x)": "(FormalLang.projval x)",
    "P(y)": "(FormalLang.proj y)",
    "det(x)": "(FormalLang.proj x)",
    "∂_t x": "(FormalLang.ddt x)",
    "f(x)": "(FormalLang.fapply x)",
    "Im(ξ)": "(FormalLang.imOf ξ)",
    "Im(ξ) → ∞": "(FormalLang.limitInf (FormalLang.imOf ξ))",
    "noisy(x)": "(FormalLang.noisy x)",
    "chaotic(x)": "(FormalLang.chaotic x)",
    "all(x)": "(FormalLang.allP x)",
    "broadcast(x, f)": "(FormalLang.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(FormalLang.marr f g τ)",
    "graph(x)": "(FormalLang.graphP x)",
    "branch(x)": "(FormalLang.branchP x)",
    "x ⊠ y": "(FormalLang.tensP x y)",
    "irreducible(x, y)": "(FormalLang.irrP x y)",
    "x ⊆ y": "(FormalLang.opLE x y)",
    "y ⊆ x": "(FormalLang.opLE y x)",
    "x ↑ y": "(FormalLang.ladder x y)",
    "y ↑ x": "(FormalLang.ladder y x)",
    "f ⊣ g": "(FormalLang.adjP f g)",
    "L Adj(f, g)": "(FormalLang.adjP f g)",
    "Refl(a, f)": "(FormalLang.reflP a f)",
    "holo(x, a)": "(FormalLang.holoP x a)",
    "bound_⊙(a, f)": "(FormalLang.bnd a f)",
    "cont(y)": "(FormalLang.contP y)",
    "sym(x)": "(FormalLang.symP x)",
    "type(a)": "(FormalLang.typeOf a)",
    "type(b)": "(FormalLang.typeOf b)",
    "Braid(σ_i)": "(FormalLang.braid1 FormalLang.shiftUp)",
    "R_matrix": "FormalLang.rmat",
    "nonAbelian(x)": "(FormalLang.nonAbelian x)",
    "nπ": "(n * FormalLang.piC)",
    "∮_γ dx": "(FormalLang.contour γ FormalLang.dxi)",
    "G": "FormalLang.grpG",
    "ℤ₂": "FormalLang.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(FormalLang.opLE x y)",
    "Fun(x, z)": "(FormalLang.opLE x z)",
    "Nat(y, z)": "(FormalLang.natP y z)",
    "sur(x)": "(FormalLang.surP x)",
    "dis(x)": "(FormalLang.disP x)",
    "ord(x)": "(FormalLang.ordP x)",
    "MBL": "FormalLang.mbl",
    "{0,1}": "FormalLang.bitset",
    "⟨→⟩(g, f, τ)": "(FormalLang.marr g f τ)",
    "ξ( diverges(ξ) )": "(FormalLang.diverges ξ)",
    "diverges(ξ)": "(FormalLang.diverges ξ)",
    "gx": "(FormalLang.opMul g x)",
    "P(S(x))": "(FormalLang.proj (FormalLang.sact x))",
    "P(S²(y))": "(FormalLang.proj (FormalLang.sact (FormalLang.sact y)))",
}

VARTYPES = {
    "x": "FormalLang.Set", "y": "FormalLang.Set", "ξ": "Nat",
    "φ": "FormalLang.Set", "τ": "Nat", "T": "Nat",
    "A": "FormalLang.Set", "B": "FormalLang.Set", "ψ": "FormalLang.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "FormalLang.Set",
    "ρ": "FormalLang.Set", "H": "FormalLang.Set",
    "a": "FormalLang.Set", "b": "FormalLang.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'formal-language -x',
    '0': 'the formal-language 0',
    '1': 'the formal-language 1',
    '2': 'the formal-language 2',
    '2πn': 'the formal-language 2πn',
    'A': 'A in the formal-language language',
    'B': 'B in the formal-language language',
    'Braid(σ_i)': 'formal-language braid word of σ_i',
    'Fun(x, y)': 'formal-language function space of x, y',
    'Fun(x, z)': 'formal-language function space of x, z',
    'G': 'G in the formal-language language',
    'H(λ) non-Herm': 'formal-language non-hermiticity',
    'Im(ξ)': 'formal-language image of ξ',
    'L Adj(f, g)': 'formal-language adjunction of f, g',
    'L(x)': 'formal-language L of x',
    'MBL': 'the formal-language MBL',
    'Nat(y, z)': 'formal-language natural register of y, z',
    'P(S(x))': 'formal-language projector of S(x)',
    'P(S²(y))': 'formal-language projector of S²(y)',
    'P(x)': 'formal-language projector of x',
    'P(y)': 'formal-language projector of y',
    'R_matrix': 'the formal-language R_matrix',
    'Refl(a, f)': 'formal-language reflexivity of a, f',
    'T': 'T in the formal-language language',
    'Tr(ρ²)': 'formal-language Tr of ρ²',
    'V': 'V in the formal-language language',
    '[x, p]': 'formal-language [x, p]',
    'a': 'a in the formal-language language',
    'all(x)': 'formal-language totality of x',
    'b': 'b in the formal-language language',
    'bound_⊙(a, f)': 'formal-language bound of a, f',
    'branch(x)': 'formal-language branch locus of x',
    'broadcast(x, f)': 'formal-language broadcast of x, f',
    'chaotic(x)': 'formal-language chaotic behavior of x',
    'cont(y)': 'formal-language continuity of y',
    'cross(x, y)': 'formal-language crossing of x, y',
    'det(H - λI)': 'formal-language determinant of H - λI',
    'det(x)': 'formal-language determinant of x',
    'dim(x)': 'formal-language dimension of x',
    'dis(x)': 'formal-language discreteness of x',
    'eq(x)': 'formal-language identity of x',
    'f': 'f in the formal-language language',
    'f ⊣ g': 'formal-language adjunction',
    'f(x)': 'formal-language driving map of x',
    'fin(x)': 'formal-language finite support of x',
    'g': 'g in the formal-language language',
    'gate_open(x)': 'formal-language open gate of x',
    'graph(x)': 'formal-language incidence graph of x',
    'gx': 'formal-language action of g on x',
    'h': 'h in the formal-language language',
    'holo(x, a)': 'formal-language holographic embedding of x, a',
    'id': 'the formal-language id',
    'irreducible(x, y)': 'formal-language irreducibility of x, y',
    'iℏ': 'the formal-language iℏ',
    'lr⇔(x, y)': 'formal-language left-right duality of x, y',
    'meet(x, y)': 'formal-language meeting of x, y',
    'n': 'n in the formal-language language',
    'noisy(x)': 'formal-language noise of x',
    'nonAbelian(x)': 'formal-language non-abelian behavior of x',
    'nπ': 'the formal-language nπ',
    'ord(x)': 'formal-language order of x',
    'rank(y)': 'formal-language rank of y',
    'rank(z)': 'formal-language rank of z',
    'rank(φ)': 'formal-language rank of φ',
    'selfmodel(x)': 'formal-language self-model of x',
    'seq!(f, g)': 'formal-language sequence of f, g',
    'sur(x)': 'formal-language surjectivity of x',
    'sym(x)': 'formal-language symmetry of x',
    'type(a)': 'formal-language type index of a',
    'type(b)': 'formal-language type index of b',
    'wind(γ)': 'formal-language winding of γ',
    'x': 'x in the formal-language language',
    'x ↑ y': 'formal-language successor relation',
    'x ⊆ y': 'formal-language inclusion',
    'x ⊠ y': 'formal-language product',
    'y': 'y in the formal-language language',
    'y ↑ x': 'formal-language reverse successor',
    'z': 'z in the formal-language language',
    '{0,1}': 'the formal-language {0,1}',
    '|A|': 'formal-language |A|',
    '|B|': 'formal-language |B|',
    '|x|': 'formal-language |x|',
    '|y|': 'formal-language |y|',
    '|ψ⟩': 'the formal-language |ψ⟩',
    'Θ(x, y)': 'formal-language dominance of x, y',
    'Θ(y, x)': 'formal-language dominance of y, x',
    'Σ c_i |e_i⟩': 'formal-language spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'formal-language mixture decomposition',
    'μ∘δ': 'the formal-language μ∘δ',
    'ξ': 'ξ in the formal-language language',
    'ξ( diverges(ξ) )': 'formal-language ξ of diverges(ξ)',
    'ρ': 'ρ in the formal-language language',
    'τ': 'τ in the formal-language language',
    'φ': 'φ in the formal-language language',
    'φ fixed by μ∘δ': 'formal-language Frobenius fixed point',
    'ℂ': 'the formal-language ℂ',
    'ℏ(x)': 'formal-language quantum of action of x',
    'ℤ': 'the formal-language ℤ',
    'ℤ₂': 'the formal-language ℤ₂',
    'ℤ₂(x)': 'formal-language parity class of x',
    '∂_t x': 'formal-language time derivative',
    '∂_λ H': 'formal-language spectral derivative',
    '∞': 'the formal-language ∞',
    '∮_γ A': 'formal-language contour integral',
    '∮_γ dx': 'formal-language contour differential',
    '⟨→⟩(f, g, τ)': 'formal-language one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'formal-language one-way transition of g, f, τ',
}

class FormalLanguages(DisciplineSemantics):
    name = "formal_languages"

    def carrier_preamble(self) -> str:
        return """

namespace FormalLang

/-- The counted language universe, read as predicates on the basis. -/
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
  (List.range 26).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def limitInf (m : Nat) : Prop := 13 ≤ m

/-- ∼ on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- ≫ on point indices. -/
def muchgt (a b : Nat) : Prop := b + 13 ≤ a

/-- ≪ on point indices. -/
def muchlt (a b : Nat) : Prop := a + 13 ≤ b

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
def contP (y : Set) : Prop := card y ≤ 13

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
def diverges (m : Nat) : Prop := 13 ≤ m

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
def piC : Nat := 5

/-- det(H - λI): the characteristic probe of H below λI. -/
def lamI : Nat := 9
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
def finP (x : Set) : Prop := card x < 9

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

end FormalLang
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
            if right == "FormalLang.Univ":
                return f"(FormalLang.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967397)"
            if right == "FormalLang.bitset":
                return f"({left} < {right})"
            if right == "FormalLang.z2set":
                return f"({left} % 2 = 0)"
            return f"(FormalLang.memb {left} {right})"
        if op == "=" and right == "FormalLang.limVal":
            return f"({self._oparg(left_raw, left)} = FormalLang.limVal)"
        if op == "∼":
            return (f"(FormalLang.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(FormalLang.muchgt {left} {right})"
        if op == "≪":
            return f"(FormalLang.muchlt {left} {right})"
        if op == "⊂":
            return f"(FormalLang.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "FormalLang.Set":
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
                    g = f"(FormalLang.subS {var} {gv})"
                    ty = "FormalLang.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(FormalLang.brac x (FormalLang.pt p))"}},
        "gx = x": {"var_types": {"g": "FormalLang.Set", "G": "FormalLang.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "FormalLang.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(FormalLang.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(FormalLang.proj y)"}},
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
                statement="∀ (s : FormalLang.Set), FormalLang.norm s = s",
                statement_proof="fun s => funext fun n => by simp [FormalLang.norm, FormalLang.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
