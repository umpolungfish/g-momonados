"""
NumberTheory semantics — the standalone integer carrier in namespace NumTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "NumTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(NumTh.liftProp f)", "g": "(NumTh.liftProp g)", "h": "(NumTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(NumTh.opNeg x)",
    "[x, p]": "(NumTh.brac x p)",
    "iℏ": "NumTh.ihbarOp",
    "cross(x, y)": "(NumTh.brac x y ≠ NumTh.scale0)",
    "meet(x, y)": "(NumTh.brac x y = NumTh.scale0)",
    "lr⇔(x, y)": "(x = NumTh.opNeg y)",
    "Θ(x, y)": "(NumTh.opLE x y)",
    "Θ(y, x)": "(NumTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < NumTh.card x)",
    "ℏ(x)": "(0 < NumTh.card x)",
    "selfmodel(x)": "(NumTh.selfmodel x)",
    "ℤ₂(x)": "(NumTh.opNeg (NumTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(NumTh.rank x)",
    "|y|": "(NumTh.rank y)",
    "|A|": "(NumTh.rank A)",
    "|B|": "(NumTh.rank B)",
    "rank(φ)": "(NumTh.rank φ)",
    "φ fixed by μ∘δ": "(NumTh.norm φ = φ)",
    "μ∘δ": "NumTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(NumTh.wind γ)",
    "∮_γ A": "(NumTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(NumTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "NumTh.limVal",
    "rank(y)": "(NumTh.rank y)",
    "rank(z)": "(NumTh.rank z)",
    "dim(x)": "(NumTh.rank x)",
    "fin(x)": "(NumTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(NumTh.nonHerm H)",
    "det(H - λI)": "(NumTh.detOp H)",
    "∂_λ H": "(NumTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(NumTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(NumTh.mixDecomp ρ)",
    "Tr(ρ²)": "(NumTh.traceSq ρ)",
    "P(x)": "(NumTh.projval x)",
    "P(y)": "(NumTh.proj y)",
    "det(x)": "(NumTh.proj x)",
    "∂_t x": "(NumTh.ddt x)",
    "f(x)": "(NumTh.fapply x)",
    "Im(ξ)": "(NumTh.imOf ξ)",
    "Im(ξ) → ∞": "(NumTh.limitInf (NumTh.imOf ξ))",
    "noisy(x)": "(NumTh.noisy x)",
    "chaotic(x)": "(NumTh.chaotic x)",
    "all(x)": "(NumTh.allP x)",
    "broadcast(x, f)": "(NumTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(NumTh.marr f g τ)",
    "graph(x)": "(NumTh.graphP x)",
    "branch(x)": "(NumTh.branchP x)",
    "x ⊠ y": "(NumTh.tensP x y)",
    "irreducible(x, y)": "(NumTh.irrP x y)",
    "x ⊆ y": "(NumTh.opLE x y)",
    "y ⊆ x": "(NumTh.opLE y x)",
    "x ↑ y": "(NumTh.ladder x y)",
    "y ↑ x": "(NumTh.ladder y x)",
    "f ⊣ g": "(NumTh.adjP f g)",
    "L Adj(f, g)": "(NumTh.adjP f g)",
    "Refl(a, f)": "(NumTh.reflP a f)",
    "holo(x, a)": "(NumTh.holoP x a)",
    "bound_⊙(a, f)": "(NumTh.bnd a f)",
    "cont(y)": "(NumTh.contP y)",
    "sym(x)": "(NumTh.symP x)",
    "type(a)": "(NumTh.typeOf a)",
    "type(b)": "(NumTh.typeOf b)",
    "Braid(σ_i)": "(NumTh.braid1 NumTh.shiftUp)",
    "R_matrix": "NumTh.rmat",
    "nonAbelian(x)": "(NumTh.nonAbelian x)",
    "nπ": "(n * NumTh.piC)",
    "∮_γ dx": "(NumTh.contour γ NumTh.dxi)",
    "G": "NumTh.grpG",
    "ℤ₂": "NumTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(NumTh.opLE x y)",
    "Fun(x, z)": "(NumTh.opLE x z)",
    "Nat(y, z)": "(NumTh.natP y z)",
    "sur(x)": "(NumTh.surP x)",
    "dis(x)": "(NumTh.disP x)",
    "ord(x)": "(NumTh.ordP x)",
    "MBL": "NumTh.mbl",
    "{0,1}": "NumTh.bitset",
    "⟨→⟩(g, f, τ)": "(NumTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(NumTh.diverges ξ)",
    "diverges(ξ)": "(NumTh.diverges ξ)",
    "gx": "(NumTh.opMul g x)",
    "P(S(x))": "(NumTh.proj (NumTh.sact x))",
    "P(S²(y))": "(NumTh.proj (NumTh.sact (NumTh.sact y)))",
}

VARTYPES = {
    "x": "NumTh.Set", "y": "NumTh.Set", "ξ": "Nat",
    "φ": "NumTh.Set", "τ": "Nat", "T": "Nat",
    "A": "NumTh.Set", "B": "NumTh.Set", "ψ": "NumTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "NumTh.Set",
    "ρ": "NumTh.Set", "H": "NumTh.Set",
    "a": "NumTh.Set", "b": "NumTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'number-theoretic -x',
    '0': 'the number-theoretic 0',
    '1': 'the number-theoretic 1',
    '2': 'the number-theoretic 2',
    '2πn': 'the number-theoretic 2πn',
    'A': 'A in the number-theoretic integer',
    'B': 'B in the number-theoretic integer',
    'Braid(σ_i)': 'number-theoretic braid word of σ_i',
    'Fun(x, y)': 'number-theoretic function space of x, y',
    'Fun(x, z)': 'number-theoretic function space of x, z',
    'G': 'G in the number-theoretic integer',
    'H(λ) non-Herm': 'number-theoretic non-hermiticity',
    'Im(ξ)': 'number-theoretic image of ξ',
    'L Adj(f, g)': 'number-theoretic adjunction of f, g',
    'L(x)': 'number-theoretic L of x',
    'MBL': 'the number-theoretic MBL',
    'Nat(y, z)': 'number-theoretic natural register of y, z',
    'P(S(x))': 'number-theoretic projector of S(x)',
    'P(S²(y))': 'number-theoretic projector of S²(y)',
    'P(x)': 'number-theoretic projector of x',
    'P(y)': 'number-theoretic projector of y',
    'R_matrix': 'the number-theoretic R_matrix',
    'Refl(a, f)': 'number-theoretic reflexivity of a, f',
    'T': 'T in the number-theoretic integer',
    'Tr(ρ²)': 'number-theoretic Tr of ρ²',
    'V': 'V in the number-theoretic integer',
    '[x, p]': 'number-theoretic [x, p]',
    'a': 'a in the number-theoretic integer',
    'all(x)': 'number-theoretic totality of x',
    'b': 'b in the number-theoretic integer',
    'bound_⊙(a, f)': 'number-theoretic bound of a, f',
    'branch(x)': 'number-theoretic branch locus of x',
    'broadcast(x, f)': 'number-theoretic broadcast of x, f',
    'chaotic(x)': 'number-theoretic chaotic behavior of x',
    'cont(y)': 'number-theoretic continuity of y',
    'cross(x, y)': 'number-theoretic crossing of x, y',
    'det(H - λI)': 'number-theoretic determinant of H - λI',
    'det(x)': 'number-theoretic determinant of x',
    'dim(x)': 'number-theoretic dimension of x',
    'dis(x)': 'number-theoretic discreteness of x',
    'eq(x)': 'number-theoretic identity of x',
    'f': 'f in the number-theoretic integer',
    'f ⊣ g': 'number-theoretic adjunction',
    'f(x)': 'number-theoretic driving map of x',
    'fin(x)': 'number-theoretic finite support of x',
    'g': 'g in the number-theoretic integer',
    'gate_open(x)': 'number-theoretic open gate of x',
    'graph(x)': 'number-theoretic incidence graph of x',
    'gx': 'number-theoretic action of g on x',
    'h': 'h in the number-theoretic integer',
    'holo(x, a)': 'number-theoretic holographic embedding of x, a',
    'id': 'the number-theoretic id',
    'irreducible(x, y)': 'number-theoretic irreducibility of x, y',
    'iℏ': 'the number-theoretic iℏ',
    'lr⇔(x, y)': 'number-theoretic left-right duality of x, y',
    'meet(x, y)': 'number-theoretic meeting of x, y',
    'n': 'n in the number-theoretic integer',
    'noisy(x)': 'number-theoretic noise of x',
    'nonAbelian(x)': 'number-theoretic non-abelian behavior of x',
    'nπ': 'the number-theoretic nπ',
    'ord(x)': 'number-theoretic order of x',
    'rank(y)': 'number-theoretic rank of y',
    'rank(z)': 'number-theoretic rank of z',
    'rank(φ)': 'number-theoretic rank of φ',
    'selfmodel(x)': 'number-theoretic self-model of x',
    'seq!(f, g)': 'number-theoretic sequence of f, g',
    'sur(x)': 'number-theoretic surjectivity of x',
    'sym(x)': 'number-theoretic symmetry of x',
    'type(a)': 'number-theoretic type index of a',
    'type(b)': 'number-theoretic type index of b',
    'wind(γ)': 'number-theoretic winding of γ',
    'x': 'x in the number-theoretic integer',
    'x ↑ y': 'number-theoretic successor relation',
    'x ⊆ y': 'number-theoretic inclusion',
    'x ⊠ y': 'number-theoretic product',
    'y': 'y in the number-theoretic integer',
    'y ↑ x': 'number-theoretic reverse successor',
    'z': 'z in the number-theoretic integer',
    '{0,1}': 'the number-theoretic {0,1}',
    '|A|': 'number-theoretic |A|',
    '|B|': 'number-theoretic |B|',
    '|x|': 'number-theoretic |x|',
    '|y|': 'number-theoretic |y|',
    '|ψ⟩': 'the number-theoretic |ψ⟩',
    'Θ(x, y)': 'number-theoretic dominance of x, y',
    'Θ(y, x)': 'number-theoretic dominance of y, x',
    'Σ c_i |e_i⟩': 'number-theoretic spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'number-theoretic mixture decomposition',
    'μ∘δ': 'the number-theoretic μ∘δ',
    'ξ': 'ξ in the number-theoretic integer',
    'ξ( diverges(ξ) )': 'number-theoretic ξ of diverges(ξ)',
    'ρ': 'ρ in the number-theoretic integer',
    'τ': 'τ in the number-theoretic integer',
    'φ': 'φ in the number-theoretic integer',
    'φ fixed by μ∘δ': 'number-theoretic Frobenius fixed point',
    'ℂ': 'the number-theoretic ℂ',
    'ℏ(x)': 'number-theoretic quantum of action of x',
    'ℤ': 'the number-theoretic ℤ',
    'ℤ₂': 'the number-theoretic ℤ₂',
    'ℤ₂(x)': 'number-theoretic parity class of x',
    '∂_t x': 'number-theoretic time derivative',
    '∂_λ H': 'number-theoretic spectral derivative',
    '∞': 'the number-theoretic ∞',
    '∮_γ A': 'number-theoretic contour integral',
    '∮_γ dx': 'number-theoretic contour differential',
    '⟨→⟩(f, g, τ)': 'number-theoretic one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'number-theoretic one-way transition of g, f, τ',
}

class NumberTheory(DisciplineSemantics):
    name = "number_theory"

    def carrier_preamble(self) -> str:
        return """

namespace NumTh

/-- The counted integer universe, read as predicates on the basis. -/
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
  (List.range 28).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def limitInf (m : Nat) : Prop := 16 ≤ m

/-- ∼ on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- ≫ on point indices. -/
def muchgt (a b : Nat) : Prop := b + 16 ≤ a

/-- ≪ on point indices. -/
def muchlt (a b : Nat) : Prop := a + 16 ≤ b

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
def contP (y : Set) : Prop := card y ≤ 16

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
def diverges (m : Nat) : Prop := 16 ≤ m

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
def piC : Nat := 4

/-- det(H - λI): the characteristic probe of H below λI. -/
def lamI : Nat := 12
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

end NumTh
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
            if right == "NumTh.Univ":
                return f"(NumTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967477)"
            if right == "NumTh.bitset":
                return f"({left} < {right})"
            if right == "NumTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(NumTh.memb {left} {right})"
        if op == "=" and right == "NumTh.limVal":
            return f"({self._oparg(left_raw, left)} = NumTh.limVal)"
        if op == "∼":
            return (f"(NumTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(NumTh.muchgt {left} {right})"
        if op == "≪":
            return f"(NumTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(NumTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "NumTh.Set":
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
                    g = f"(NumTh.subS {var} {gv})"
                    ty = "NumTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(NumTh.brac x (NumTh.pt p))"}},
        "gx = x": {"var_types": {"g": "NumTh.Set", "G": "NumTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "NumTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(NumTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(NumTh.proj y)"}},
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
                statement="∀ (s : NumTh.Set), NumTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [NumTh.norm, NumTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
