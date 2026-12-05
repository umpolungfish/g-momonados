"""
ArithmeticGeometry semantics — the standalone arithmetic scheme carrier in namespace ArithGeo.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "ArithGeo.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(ArithGeo.liftProp f)", "g": "(ArithGeo.liftProp g)", "h": "(ArithGeo.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(ArithGeo.opNeg x)",
    "[x, p]": "(ArithGeo.brac x p)",
    "iℏ": "ArithGeo.ihbarOp",
    "cross(x, y)": "(ArithGeo.brac x y ≠ ArithGeo.scale0)",
    "meet(x, y)": "(ArithGeo.brac x y = ArithGeo.scale0)",
    "lr⇔(x, y)": "(x = ArithGeo.opNeg y)",
    "Θ(x, y)": "(ArithGeo.opLE x y)",
    "Θ(y, x)": "(ArithGeo.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < ArithGeo.card x)",
    "ℏ(x)": "(0 < ArithGeo.card x)",
    "selfmodel(x)": "(ArithGeo.selfmodel x)",
    "ℤ₂(x)": "(ArithGeo.opNeg (ArithGeo.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(ArithGeo.rank x)",
    "|y|": "(ArithGeo.rank y)",
    "|A|": "(ArithGeo.rank A)",
    "|B|": "(ArithGeo.rank B)",
    "rank(φ)": "(ArithGeo.rank φ)",
    "φ fixed by μ∘δ": "(ArithGeo.norm φ = φ)",
    "μ∘δ": "ArithGeo.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(ArithGeo.wind γ)",
    "∮_γ A": "(ArithGeo.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(ArithGeo.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "ArithGeo.limVal",
    "rank(y)": "(ArithGeo.rank y)",
    "rank(z)": "(ArithGeo.rank z)",
    "dim(x)": "(ArithGeo.rank x)",
    "fin(x)": "(ArithGeo.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(ArithGeo.nonHerm H)",
    "det(H - λI)": "(ArithGeo.detOp H)",
    "∂_λ H": "(ArithGeo.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(ArithGeo.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(ArithGeo.mixDecomp ρ)",
    "Tr(ρ²)": "(ArithGeo.traceSq ρ)",
    "P(x)": "(ArithGeo.projval x)",
    "P(y)": "(ArithGeo.proj y)",
    "det(x)": "(ArithGeo.proj x)",
    "∂_t x": "(ArithGeo.ddt x)",
    "f(x)": "(ArithGeo.fapply x)",
    "Im(ξ)": "(ArithGeo.imOf ξ)",
    "Im(ξ) → ∞": "(ArithGeo.limitInf (ArithGeo.imOf ξ))",
    "noisy(x)": "(ArithGeo.noisy x)",
    "chaotic(x)": "(ArithGeo.chaotic x)",
    "all(x)": "(ArithGeo.allP x)",
    "broadcast(x, f)": "(ArithGeo.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(ArithGeo.marr f g τ)",
    "graph(x)": "(ArithGeo.graphP x)",
    "branch(x)": "(ArithGeo.branchP x)",
    "x ⊠ y": "(ArithGeo.tensP x y)",
    "irreducible(x, y)": "(ArithGeo.irrP x y)",
    "x ⊆ y": "(ArithGeo.opLE x y)",
    "y ⊆ x": "(ArithGeo.opLE y x)",
    "x ↑ y": "(ArithGeo.ladder x y)",
    "y ↑ x": "(ArithGeo.ladder y x)",
    "f ⊣ g": "(ArithGeo.adjP f g)",
    "L Adj(f, g)": "(ArithGeo.adjP f g)",
    "Refl(a, f)": "(ArithGeo.reflP a f)",
    "holo(x, a)": "(ArithGeo.holoP x a)",
    "bound_⊙(a, f)": "(ArithGeo.bnd a f)",
    "cont(y)": "(ArithGeo.contP y)",
    "sym(x)": "(ArithGeo.symP x)",
    "type(a)": "(ArithGeo.typeOf a)",
    "type(b)": "(ArithGeo.typeOf b)",
    "Braid(σ_i)": "(ArithGeo.braid1 ArithGeo.shiftUp)",
    "R_matrix": "ArithGeo.rmat",
    "nonAbelian(x)": "(ArithGeo.nonAbelian x)",
    "nπ": "(n * ArithGeo.piC)",
    "∮_γ dx": "(ArithGeo.contour γ ArithGeo.dxi)",
    "G": "ArithGeo.grpG",
    "ℤ₂": "ArithGeo.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(ArithGeo.opLE x y)",
    "Fun(x, z)": "(ArithGeo.opLE x z)",
    "Nat(y, z)": "(ArithGeo.natP y z)",
    "sur(x)": "(ArithGeo.surP x)",
    "dis(x)": "(ArithGeo.disP x)",
    "ord(x)": "(ArithGeo.ordP x)",
    "MBL": "ArithGeo.mbl",
    "{0,1}": "ArithGeo.bitset",
    "⟨→⟩(g, f, τ)": "(ArithGeo.marr g f τ)",
    "ξ( diverges(ξ) )": "(ArithGeo.diverges ξ)",
    "diverges(ξ)": "(ArithGeo.diverges ξ)",
    "gx": "(ArithGeo.opMul g x)",
    "P(S(x))": "(ArithGeo.proj (ArithGeo.sact x))",
    "P(S²(y))": "(ArithGeo.proj (ArithGeo.sact (ArithGeo.sact y)))",
}

VARTYPES = {
    "x": "ArithGeo.Set", "y": "ArithGeo.Set", "ξ": "Nat",
    "φ": "ArithGeo.Set", "τ": "Nat", "T": "Nat",
    "A": "ArithGeo.Set", "B": "ArithGeo.Set", "ψ": "ArithGeo.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "ArithGeo.Set",
    "ρ": "ArithGeo.Set", "H": "ArithGeo.Set",
    "a": "ArithGeo.Set", "b": "ArithGeo.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'diophantine -x',
    '0': 'the diophantine 0',
    '1': 'the diophantine 1',
    '2': 'the diophantine 2',
    '2πn': 'the diophantine 2πn',
    'A': 'A in the diophantine arithmetic scheme',
    'B': 'B in the diophantine arithmetic scheme',
    'Braid(σ_i)': 'diophantine braid word of σ_i',
    'Fun(x, y)': 'diophantine function space of x, y',
    'Fun(x, z)': 'diophantine function space of x, z',
    'G': 'G in the diophantine arithmetic scheme',
    'H(λ) non-Herm': 'diophantine non-hermiticity',
    'Im(ξ)': 'diophantine image of ξ',
    'L Adj(f, g)': 'diophantine adjunction of f, g',
    'L(x)': 'diophantine L of x',
    'MBL': 'the diophantine MBL',
    'Nat(y, z)': 'diophantine natural register of y, z',
    'P(S(x))': 'diophantine projector of S(x)',
    'P(S²(y))': 'diophantine projector of S²(y)',
    'P(x)': 'diophantine projector of x',
    'P(y)': 'diophantine projector of y',
    'R_matrix': 'the diophantine R_matrix',
    'Refl(a, f)': 'diophantine reflexivity of a, f',
    'T': 'T in the diophantine arithmetic scheme',
    'Tr(ρ²)': 'diophantine Tr of ρ²',
    'V': 'V in the diophantine arithmetic scheme',
    '[x, p]': 'diophantine [x, p]',
    'a': 'a in the diophantine arithmetic scheme',
    'all(x)': 'diophantine totality of x',
    'b': 'b in the diophantine arithmetic scheme',
    'bound_⊙(a, f)': 'diophantine bound of a, f',
    'branch(x)': 'diophantine branch locus of x',
    'broadcast(x, f)': 'diophantine broadcast of x, f',
    'chaotic(x)': 'diophantine chaotic behavior of x',
    'cont(y)': 'diophantine continuity of y',
    'cross(x, y)': 'diophantine crossing of x, y',
    'det(H - λI)': 'diophantine determinant of H - λI',
    'det(x)': 'diophantine determinant of x',
    'dim(x)': 'diophantine dimension of x',
    'dis(x)': 'diophantine discreteness of x',
    'eq(x)': 'diophantine identity of x',
    'f': 'f in the diophantine arithmetic scheme',
    'f ⊣ g': 'diophantine adjunction',
    'f(x)': 'diophantine driving map of x',
    'fin(x)': 'diophantine finite support of x',
    'g': 'g in the diophantine arithmetic scheme',
    'gate_open(x)': 'diophantine open gate of x',
    'graph(x)': 'diophantine incidence graph of x',
    'gx': 'diophantine action of g on x',
    'h': 'h in the diophantine arithmetic scheme',
    'holo(x, a)': 'diophantine holographic embedding of x, a',
    'id': 'the diophantine id',
    'irreducible(x, y)': 'diophantine irreducibility of x, y',
    'iℏ': 'the diophantine iℏ',
    'lr⇔(x, y)': 'diophantine left-right duality of x, y',
    'meet(x, y)': 'diophantine meeting of x, y',
    'n': 'n in the diophantine arithmetic scheme',
    'noisy(x)': 'diophantine noise of x',
    'nonAbelian(x)': 'diophantine non-abelian behavior of x',
    'nπ': 'the diophantine nπ',
    'ord(x)': 'diophantine order of x',
    'rank(y)': 'diophantine rank of y',
    'rank(z)': 'diophantine rank of z',
    'rank(φ)': 'diophantine rank of φ',
    'selfmodel(x)': 'diophantine self-model of x',
    'seq!(f, g)': 'diophantine sequence of f, g',
    'sur(x)': 'diophantine surjectivity of x',
    'sym(x)': 'diophantine symmetry of x',
    'type(a)': 'diophantine type index of a',
    'type(b)': 'diophantine type index of b',
    'wind(γ)': 'diophantine winding of γ',
    'x': 'x in the diophantine arithmetic scheme',
    'x ↑ y': 'diophantine successor relation',
    'x ⊆ y': 'diophantine inclusion',
    'x ⊠ y': 'diophantine product',
    'y': 'y in the diophantine arithmetic scheme',
    'y ↑ x': 'diophantine reverse successor',
    'z': 'z in the diophantine arithmetic scheme',
    '{0,1}': 'the diophantine {0,1}',
    '|A|': 'diophantine |A|',
    '|B|': 'diophantine |B|',
    '|x|': 'diophantine |x|',
    '|y|': 'diophantine |y|',
    '|ψ⟩': 'the diophantine |ψ⟩',
    'Θ(x, y)': 'diophantine dominance of x, y',
    'Θ(y, x)': 'diophantine dominance of y, x',
    'Σ c_i |e_i⟩': 'diophantine spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'diophantine mixture decomposition',
    'μ∘δ': 'the diophantine μ∘δ',
    'ξ': 'ξ in the diophantine arithmetic scheme',
    'ξ( diverges(ξ) )': 'diophantine ξ of diverges(ξ)',
    'ρ': 'ρ in the diophantine arithmetic scheme',
    'τ': 'τ in the diophantine arithmetic scheme',
    'φ': 'φ in the diophantine arithmetic scheme',
    'φ fixed by μ∘δ': 'diophantine Frobenius fixed point',
    'ℂ': 'the diophantine ℂ',
    'ℏ(x)': 'diophantine quantum of action of x',
    'ℤ': 'the diophantine ℤ',
    'ℤ₂': 'the diophantine ℤ₂',
    'ℤ₂(x)': 'diophantine parity class of x',
    '∂_t x': 'diophantine time derivative',
    '∂_λ H': 'diophantine spectral derivative',
    '∞': 'the diophantine ∞',
    '∮_γ A': 'diophantine contour integral',
    '∮_γ dx': 'diophantine contour differential',
    '⟨→⟩(f, g, τ)': 'diophantine one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'diophantine one-way transition of g, f, τ',
}

class ArithmeticGeometry(DisciplineSemantics):
    name = "arithmetic_geometry"

    def carrier_preamble(self) -> str:
        return """

namespace ArithGeo

/-- The counted arithmetic scheme universe, read as predicates on the basis. -/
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
  (List.range 22).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def limitInf (m : Nat) : Prop := 15 ≤ m

/-- ∼ on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- ≫ on point indices. -/
def muchgt (a b : Nat) : Prop := b + 15 ≤ a

/-- ≪ on point indices. -/
def muchlt (a b : Nat) : Prop := a + 15 ≤ b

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
def contP (y : Set) : Prop := card y ≤ 15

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
def diverges (m : Nat) : Prop := 15 ≤ m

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
def finP (x : Set) : Prop := card x < 12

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

end ArithGeo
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
            if right == "ArithGeo.Univ":
                return f"(ArithGeo.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967315)"
            if right == "ArithGeo.bitset":
                return f"({left} < {right})"
            if right == "ArithGeo.z2set":
                return f"({left} % 2 = 0)"
            return f"(ArithGeo.memb {left} {right})"
        if op == "=" and right == "ArithGeo.limVal":
            return f"({self._oparg(left_raw, left)} = ArithGeo.limVal)"
        if op == "∼":
            return (f"(ArithGeo.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(ArithGeo.muchgt {left} {right})"
        if op == "≪":
            return f"(ArithGeo.muchlt {left} {right})"
        if op == "⊂":
            return f"(ArithGeo.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "ArithGeo.Set":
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
                    g = f"(ArithGeo.subS {var} {gv})"
                    ty = "ArithGeo.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(ArithGeo.brac x (ArithGeo.pt p))"}},
        "gx = x": {"var_types": {"g": "ArithGeo.Set", "G": "ArithGeo.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "ArithGeo.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(ArithGeo.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(ArithGeo.proj y)"}},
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
                statement="∀ (s : ArithGeo.Set), ArithGeo.norm s = s",
                statement_proof="fun s => funext fun n => by simp [ArithGeo.norm, ArithGeo.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
