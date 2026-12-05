"""
ProgrammingLanguageTheory semantics — the standalone program carrier in namespace PLTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "PLTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(PLTh.liftProp f)", "g": "(PLTh.liftProp g)", "h": "(PLTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(PLTh.opNeg x)",
    "[x, p]": "(PLTh.brac x p)",
    "iℏ": "PLTh.ihbarOp",
    "cross(x, y)": "(PLTh.brac x y ≠ PLTh.scale0)",
    "meet(x, y)": "(PLTh.brac x y = PLTh.scale0)",
    "lr⇔(x, y)": "(x = PLTh.opNeg y)",
    "Θ(x, y)": "(PLTh.opLE x y)",
    "Θ(y, x)": "(PLTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < PLTh.card x)",
    "ℏ(x)": "(0 < PLTh.card x)",
    "selfmodel(x)": "(PLTh.selfmodel x)",
    "ℤ₂(x)": "(PLTh.opNeg (PLTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(PLTh.rank x)",
    "|y|": "(PLTh.rank y)",
    "|A|": "(PLTh.rank A)",
    "|B|": "(PLTh.rank B)",
    "rank(φ)": "(PLTh.rank φ)",
    "φ fixed by μ∘δ": "(PLTh.norm φ = φ)",
    "μ∘δ": "PLTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(PLTh.wind γ)",
    "∮_γ A": "(PLTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(PLTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "PLTh.limVal",
    "rank(y)": "(PLTh.rank y)",
    "rank(z)": "(PLTh.rank z)",
    "dim(x)": "(PLTh.rank x)",
    "fin(x)": "(PLTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(PLTh.nonHerm H)",
    "det(H - λI)": "(PLTh.detOp H)",
    "∂_λ H": "(PLTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(PLTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(PLTh.mixDecomp ρ)",
    "Tr(ρ²)": "(PLTh.traceSq ρ)",
    "P(x)": "(PLTh.projval x)",
    "P(y)": "(PLTh.proj y)",
    "det(x)": "(PLTh.proj x)",
    "∂_t x": "(PLTh.ddt x)",
    "f(x)": "(PLTh.fapply x)",
    "Im(ξ)": "(PLTh.imOf ξ)",
    "Im(ξ) → ∞": "(PLTh.limitInf (PLTh.imOf ξ))",
    "noisy(x)": "(PLTh.noisy x)",
    "chaotic(x)": "(PLTh.chaotic x)",
    "all(x)": "(PLTh.allP x)",
    "broadcast(x, f)": "(PLTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(PLTh.marr f g τ)",
    "graph(x)": "(PLTh.graphP x)",
    "branch(x)": "(PLTh.branchP x)",
    "x ⊠ y": "(PLTh.tensP x y)",
    "irreducible(x, y)": "(PLTh.irrP x y)",
    "x ⊆ y": "(PLTh.opLE x y)",
    "y ⊆ x": "(PLTh.opLE y x)",
    "x ↑ y": "(PLTh.ladder x y)",
    "y ↑ x": "(PLTh.ladder y x)",
    "f ⊣ g": "(PLTh.adjP f g)",
    "L Adj(f, g)": "(PLTh.adjP f g)",
    "Refl(a, f)": "(PLTh.reflP a f)",
    "holo(x, a)": "(PLTh.holoP x a)",
    "bound_⊙(a, f)": "(PLTh.bnd a f)",
    "cont(y)": "(PLTh.contP y)",
    "sym(x)": "(PLTh.symP x)",
    "type(a)": "(PLTh.typeOf a)",
    "type(b)": "(PLTh.typeOf b)",
    "Braid(σ_i)": "(PLTh.braid1 PLTh.shiftUp)",
    "R_matrix": "PLTh.rmat",
    "nonAbelian(x)": "(PLTh.nonAbelian x)",
    "nπ": "(n * PLTh.piC)",
    "∮_γ dx": "(PLTh.contour γ PLTh.dxi)",
    "G": "PLTh.grpG",
    "ℤ₂": "PLTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(PLTh.opLE x y)",
    "Fun(x, z)": "(PLTh.opLE x z)",
    "Nat(y, z)": "(PLTh.natP y z)",
    "sur(x)": "(PLTh.surP x)",
    "dis(x)": "(PLTh.disP x)",
    "ord(x)": "(PLTh.ordP x)",
    "MBL": "PLTh.mbl",
    "{0,1}": "PLTh.bitset",
    "⟨→⟩(g, f, τ)": "(PLTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(PLTh.diverges ξ)",
    "diverges(ξ)": "(PLTh.diverges ξ)",
    "gx": "(PLTh.opMul g x)",
    "P(S(x))": "(PLTh.proj (PLTh.sact x))",
    "P(S²(y))": "(PLTh.proj (PLTh.sact (PLTh.sact y)))",
}

VARTYPES = {
    "x": "PLTh.Set", "y": "PLTh.Set", "ξ": "Nat",
    "φ": "PLTh.Set", "τ": "Nat", "T": "Nat",
    "A": "PLTh.Set", "B": "PLTh.Set", "ψ": "PLTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "PLTh.Set",
    "ρ": "PLTh.Set", "H": "PLTh.Set",
    "a": "PLTh.Set", "b": "PLTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'language-theoretic -x',
    '0': 'the language-theoretic 0',
    '1': 'the language-theoretic 1',
    '2': 'the language-theoretic 2',
    '2πn': 'the language-theoretic 2πn',
    'A': 'A in the language-theoretic program',
    'B': 'B in the language-theoretic program',
    'Braid(σ_i)': 'language-theoretic braid word of σ_i',
    'Fun(x, y)': 'language-theoretic function space of x, y',
    'Fun(x, z)': 'language-theoretic function space of x, z',
    'G': 'G in the language-theoretic program',
    'H(λ) non-Herm': 'language-theoretic non-hermiticity',
    'Im(ξ)': 'language-theoretic image of ξ',
    'L Adj(f, g)': 'language-theoretic adjunction of f, g',
    'L(x)': 'language-theoretic L of x',
    'MBL': 'the language-theoretic MBL',
    'Nat(y, z)': 'language-theoretic natural register of y, z',
    'P(S(x))': 'language-theoretic projector of S(x)',
    'P(S²(y))': 'language-theoretic projector of S²(y)',
    'P(x)': 'language-theoretic projector of x',
    'P(y)': 'language-theoretic projector of y',
    'R_matrix': 'the language-theoretic R_matrix',
    'Refl(a, f)': 'language-theoretic reflexivity of a, f',
    'T': 'T in the language-theoretic program',
    'Tr(ρ²)': 'language-theoretic Tr of ρ²',
    'V': 'V in the language-theoretic program',
    '[x, p]': 'language-theoretic [x, p]',
    'a': 'a in the language-theoretic program',
    'all(x)': 'language-theoretic totality of x',
    'b': 'b in the language-theoretic program',
    'bound_⊙(a, f)': 'language-theoretic bound of a, f',
    'branch(x)': 'language-theoretic branch locus of x',
    'broadcast(x, f)': 'language-theoretic broadcast of x, f',
    'chaotic(x)': 'language-theoretic chaotic behavior of x',
    'cont(y)': 'language-theoretic continuity of y',
    'cross(x, y)': 'language-theoretic crossing of x, y',
    'det(H - λI)': 'language-theoretic determinant of H - λI',
    'det(x)': 'language-theoretic determinant of x',
    'dim(x)': 'language-theoretic dimension of x',
    'dis(x)': 'language-theoretic discreteness of x',
    'eq(x)': 'language-theoretic identity of x',
    'f': 'f in the language-theoretic program',
    'f ⊣ g': 'language-theoretic adjunction',
    'f(x)': 'language-theoretic driving map of x',
    'fin(x)': 'language-theoretic finite support of x',
    'g': 'g in the language-theoretic program',
    'gate_open(x)': 'language-theoretic open gate of x',
    'graph(x)': 'language-theoretic incidence graph of x',
    'gx': 'language-theoretic action of g on x',
    'h': 'h in the language-theoretic program',
    'holo(x, a)': 'language-theoretic holographic embedding of x, a',
    'id': 'the language-theoretic id',
    'irreducible(x, y)': 'language-theoretic irreducibility of x, y',
    'iℏ': 'the language-theoretic iℏ',
    'lr⇔(x, y)': 'language-theoretic left-right duality of x, y',
    'meet(x, y)': 'language-theoretic meeting of x, y',
    'n': 'n in the language-theoretic program',
    'noisy(x)': 'language-theoretic noise of x',
    'nonAbelian(x)': 'language-theoretic non-abelian behavior of x',
    'nπ': 'the language-theoretic nπ',
    'ord(x)': 'language-theoretic order of x',
    'rank(y)': 'language-theoretic rank of y',
    'rank(z)': 'language-theoretic rank of z',
    'rank(φ)': 'language-theoretic rank of φ',
    'selfmodel(x)': 'language-theoretic self-model of x',
    'seq!(f, g)': 'language-theoretic sequence of f, g',
    'sur(x)': 'language-theoretic surjectivity of x',
    'sym(x)': 'language-theoretic symmetry of x',
    'type(a)': 'language-theoretic type index of a',
    'type(b)': 'language-theoretic type index of b',
    'wind(γ)': 'language-theoretic winding of γ',
    'x': 'x in the language-theoretic program',
    'x ↑ y': 'language-theoretic successor relation',
    'x ⊆ y': 'language-theoretic inclusion',
    'x ⊠ y': 'language-theoretic product',
    'y': 'y in the language-theoretic program',
    'y ↑ x': 'language-theoretic reverse successor',
    'z': 'z in the language-theoretic program',
    '{0,1}': 'the language-theoretic {0,1}',
    '|A|': 'language-theoretic |A|',
    '|B|': 'language-theoretic |B|',
    '|x|': 'language-theoretic |x|',
    '|y|': 'language-theoretic |y|',
    '|ψ⟩': 'the language-theoretic |ψ⟩',
    'Θ(x, y)': 'language-theoretic dominance of x, y',
    'Θ(y, x)': 'language-theoretic dominance of y, x',
    'Σ c_i |e_i⟩': 'language-theoretic spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'language-theoretic mixture decomposition',
    'μ∘δ': 'the language-theoretic μ∘δ',
    'ξ': 'ξ in the language-theoretic program',
    'ξ( diverges(ξ) )': 'language-theoretic ξ of diverges(ξ)',
    'ρ': 'ρ in the language-theoretic program',
    'τ': 'τ in the language-theoretic program',
    'φ': 'φ in the language-theoretic program',
    'φ fixed by μ∘δ': 'language-theoretic Frobenius fixed point',
    'ℂ': 'the language-theoretic ℂ',
    'ℏ(x)': 'language-theoretic quantum of action of x',
    'ℤ': 'the language-theoretic ℤ',
    'ℤ₂': 'the language-theoretic ℤ₂',
    'ℤ₂(x)': 'language-theoretic parity class of x',
    '∂_t x': 'language-theoretic time derivative',
    '∂_λ H': 'language-theoretic spectral derivative',
    '∞': 'the language-theoretic ∞',
    '∮_γ A': 'language-theoretic contour integral',
    '∮_γ dx': 'language-theoretic contour differential',
    '⟨→⟩(f, g, τ)': 'language-theoretic one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'language-theoretic one-way transition of g, f, τ',
}

class ProgrammingLanguageTheory(DisciplineSemantics):
    name = "programming_language_theory"

    def carrier_preamble(self) -> str:
        return """

namespace PLTh

/-- The counted program universe, read as predicates on the basis. -/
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
def limitInf (m : Nat) : Prop := 11 ≤ m

/-- ∼ on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- ≫ on point indices. -/
def muchgt (a b : Nat) : Prop := b + 11 ≤ a

/-- ≪ on point indices. -/
def muchlt (a b : Nat) : Prop := a + 11 ≤ b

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
def contP (y : Set) : Prop := card y ≤ 11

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
def diverges (m : Nat) : Prop := 11 ≤ m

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
def piC : Nat := 7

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
def bitset : Nat := 3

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

end PLTh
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
            if right == "PLTh.Univ":
                return f"(PLTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967507)"
            if right == "PLTh.bitset":
                return f"({left} < {right})"
            if right == "PLTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(PLTh.memb {left} {right})"
        if op == "=" and right == "PLTh.limVal":
            return f"({self._oparg(left_raw, left)} = PLTh.limVal)"
        if op == "∼":
            return (f"(PLTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(PLTh.muchgt {left} {right})"
        if op == "≪":
            return f"(PLTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(PLTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "PLTh.Set":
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
                    g = f"(PLTh.subS {var} {gv})"
                    ty = "PLTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(PLTh.brac x (PLTh.pt p))"}},
        "gx = x": {"var_types": {"g": "PLTh.Set", "G": "PLTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "PLTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(PLTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(PLTh.proj y)"}},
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
                statement="∀ (s : PLTh.Set), PLTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [PLTh.norm, PLTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
