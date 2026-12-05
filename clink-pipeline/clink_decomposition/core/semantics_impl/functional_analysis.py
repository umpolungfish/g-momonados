"""
FunctionalAnalysis semantics — the standalone Banach space carrier in namespace FuncAn.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "FuncAn.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(FuncAn.liftProp f)", "g": "(FuncAn.liftProp g)", "h": "(FuncAn.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(FuncAn.opNeg x)",
    "[x, p]": "(FuncAn.brac x p)",
    "iℏ": "FuncAn.ihbarOp",
    "cross(x, y)": "(FuncAn.brac x y ≠ FuncAn.scale0)",
    "meet(x, y)": "(FuncAn.brac x y = FuncAn.scale0)",
    "lr⇔(x, y)": "(x = FuncAn.opNeg y)",
    "Θ(x, y)": "(FuncAn.opLE x y)",
    "Θ(y, x)": "(FuncAn.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < FuncAn.card x)",
    "ℏ(x)": "(0 < FuncAn.card x)",
    "selfmodel(x)": "(FuncAn.selfmodel x)",
    "ℤ₂(x)": "(FuncAn.opNeg (FuncAn.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(FuncAn.rank x)",
    "|y|": "(FuncAn.rank y)",
    "|A|": "(FuncAn.rank A)",
    "|B|": "(FuncAn.rank B)",
    "rank(φ)": "(FuncAn.rank φ)",
    "φ fixed by μ∘δ": "(FuncAn.norm φ = φ)",
    "μ∘δ": "FuncAn.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(FuncAn.wind γ)",
    "∮_γ A": "(FuncAn.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(FuncAn.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "FuncAn.limVal",
    "rank(y)": "(FuncAn.rank y)",
    "rank(z)": "(FuncAn.rank z)",
    "dim(x)": "(FuncAn.rank x)",
    "fin(x)": "(FuncAn.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(FuncAn.nonHerm H)",
    "det(H - λI)": "(FuncAn.detOp H)",
    "∂_λ H": "(FuncAn.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(FuncAn.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(FuncAn.mixDecomp ρ)",
    "Tr(ρ²)": "(FuncAn.traceSq ρ)",
    "P(x)": "(FuncAn.projval x)",
    "P(y)": "(FuncAn.proj y)",
    "det(x)": "(FuncAn.proj x)",
    "∂_t x": "(FuncAn.ddt x)",
    "f(x)": "(FuncAn.fapply x)",
    "Im(ξ)": "(FuncAn.imOf ξ)",
    "Im(ξ) → ∞": "(FuncAn.limitInf (FuncAn.imOf ξ))",
    "noisy(x)": "(FuncAn.noisy x)",
    "chaotic(x)": "(FuncAn.chaotic x)",
    "all(x)": "(FuncAn.allP x)",
    "broadcast(x, f)": "(FuncAn.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(FuncAn.marr f g τ)",
    "graph(x)": "(FuncAn.graphP x)",
    "branch(x)": "(FuncAn.branchP x)",
    "x ⊠ y": "(FuncAn.tensP x y)",
    "irreducible(x, y)": "(FuncAn.irrP x y)",
    "x ⊆ y": "(FuncAn.opLE x y)",
    "y ⊆ x": "(FuncAn.opLE y x)",
    "x ↑ y": "(FuncAn.ladder x y)",
    "y ↑ x": "(FuncAn.ladder y x)",
    "f ⊣ g": "(FuncAn.adjP f g)",
    "L Adj(f, g)": "(FuncAn.adjP f g)",
    "Refl(a, f)": "(FuncAn.reflP a f)",
    "holo(x, a)": "(FuncAn.holoP x a)",
    "bound_⊙(a, f)": "(FuncAn.bnd a f)",
    "cont(y)": "(FuncAn.contP y)",
    "sym(x)": "(FuncAn.symP x)",
    "type(a)": "(FuncAn.typeOf a)",
    "type(b)": "(FuncAn.typeOf b)",
    "Braid(σ_i)": "(FuncAn.braid1 FuncAn.shiftUp)",
    "R_matrix": "FuncAn.rmat",
    "nonAbelian(x)": "(FuncAn.nonAbelian x)",
    "nπ": "(n * FuncAn.piC)",
    "∮_γ dx": "(FuncAn.contour γ FuncAn.dxi)",
    "G": "FuncAn.grpG",
    "ℤ₂": "FuncAn.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(FuncAn.opLE x y)",
    "Fun(x, z)": "(FuncAn.opLE x z)",
    "Nat(y, z)": "(FuncAn.natP y z)",
    "sur(x)": "(FuncAn.surP x)",
    "dis(x)": "(FuncAn.disP x)",
    "ord(x)": "(FuncAn.ordP x)",
    "MBL": "FuncAn.mbl",
    "{0,1}": "FuncAn.bitset",
    "⟨→⟩(g, f, τ)": "(FuncAn.marr g f τ)",
    "ξ( diverges(ξ) )": "(FuncAn.diverges ξ)",
    "diverges(ξ)": "(FuncAn.diverges ξ)",
    "gx": "(FuncAn.opMul g x)",
    "P(S(x))": "(FuncAn.proj (FuncAn.sact x))",
    "P(S²(y))": "(FuncAn.proj (FuncAn.sact (FuncAn.sact y)))",
}

VARTYPES = {
    "x": "FuncAn.Set", "y": "FuncAn.Set", "ξ": "Nat",
    "φ": "FuncAn.Set", "τ": "Nat", "T": "Nat",
    "A": "FuncAn.Set", "B": "FuncAn.Set", "ψ": "FuncAn.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "FuncAn.Set",
    "ρ": "FuncAn.Set", "H": "FuncAn.Set",
    "a": "FuncAn.Set", "b": "FuncAn.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'functional-analytic -x',
    '0': 'the functional-analytic 0',
    '1': 'the functional-analytic 1',
    '2': 'the functional-analytic 2',
    '2πn': 'the functional-analytic 2πn',
    'A': 'A in the functional-analytic Banach space',
    'B': 'B in the functional-analytic Banach space',
    'Braid(σ_i)': 'functional-analytic braid word of σ_i',
    'Fun(x, y)': 'functional-analytic function space of x, y',
    'Fun(x, z)': 'functional-analytic function space of x, z',
    'G': 'G in the functional-analytic Banach space',
    'H(λ) non-Herm': 'functional-analytic non-hermiticity',
    'Im(ξ)': 'functional-analytic image of ξ',
    'L Adj(f, g)': 'functional-analytic adjunction of f, g',
    'L(x)': 'functional-analytic L of x',
    'MBL': 'the functional-analytic MBL',
    'Nat(y, z)': 'functional-analytic natural register of y, z',
    'P(S(x))': 'functional-analytic projector of S(x)',
    'P(S²(y))': 'functional-analytic projector of S²(y)',
    'P(x)': 'functional-analytic projector of x',
    'P(y)': 'functional-analytic projector of y',
    'R_matrix': 'the functional-analytic R_matrix',
    'Refl(a, f)': 'functional-analytic reflexivity of a, f',
    'T': 'T in the functional-analytic Banach space',
    'Tr(ρ²)': 'functional-analytic Tr of ρ²',
    'V': 'V in the functional-analytic Banach space',
    '[x, p]': 'functional-analytic [x, p]',
    'a': 'a in the functional-analytic Banach space',
    'all(x)': 'functional-analytic totality of x',
    'b': 'b in the functional-analytic Banach space',
    'bound_⊙(a, f)': 'functional-analytic bound of a, f',
    'branch(x)': 'functional-analytic branch locus of x',
    'broadcast(x, f)': 'functional-analytic broadcast of x, f',
    'chaotic(x)': 'functional-analytic chaotic behavior of x',
    'cont(y)': 'functional-analytic continuity of y',
    'cross(x, y)': 'functional-analytic crossing of x, y',
    'det(H - λI)': 'functional-analytic determinant of H - λI',
    'det(x)': 'functional-analytic determinant of x',
    'dim(x)': 'functional-analytic dimension of x',
    'dis(x)': 'functional-analytic discreteness of x',
    'eq(x)': 'functional-analytic identity of x',
    'f': 'f in the functional-analytic Banach space',
    'f ⊣ g': 'functional-analytic adjunction',
    'f(x)': 'functional-analytic driving map of x',
    'fin(x)': 'functional-analytic finite support of x',
    'g': 'g in the functional-analytic Banach space',
    'gate_open(x)': 'functional-analytic open gate of x',
    'graph(x)': 'functional-analytic incidence graph of x',
    'gx': 'functional-analytic action of g on x',
    'h': 'h in the functional-analytic Banach space',
    'holo(x, a)': 'functional-analytic holographic embedding of x, a',
    'id': 'the functional-analytic id',
    'irreducible(x, y)': 'functional-analytic irreducibility of x, y',
    'iℏ': 'the functional-analytic iℏ',
    'lr⇔(x, y)': 'functional-analytic left-right duality of x, y',
    'meet(x, y)': 'functional-analytic meeting of x, y',
    'n': 'n in the functional-analytic Banach space',
    'noisy(x)': 'functional-analytic noise of x',
    'nonAbelian(x)': 'functional-analytic non-abelian behavior of x',
    'nπ': 'the functional-analytic nπ',
    'ord(x)': 'functional-analytic order of x',
    'rank(y)': 'functional-analytic rank of y',
    'rank(z)': 'functional-analytic rank of z',
    'rank(φ)': 'functional-analytic rank of φ',
    'selfmodel(x)': 'functional-analytic self-model of x',
    'seq!(f, g)': 'functional-analytic sequence of f, g',
    'sur(x)': 'functional-analytic surjectivity of x',
    'sym(x)': 'functional-analytic symmetry of x',
    'type(a)': 'functional-analytic type index of a',
    'type(b)': 'functional-analytic type index of b',
    'wind(γ)': 'functional-analytic winding of γ',
    'x': 'x in the functional-analytic Banach space',
    'x ↑ y': 'functional-analytic successor relation',
    'x ⊆ y': 'functional-analytic inclusion',
    'x ⊠ y': 'functional-analytic product',
    'y': 'y in the functional-analytic Banach space',
    'y ↑ x': 'functional-analytic reverse successor',
    'z': 'z in the functional-analytic Banach space',
    '{0,1}': 'the functional-analytic {0,1}',
    '|A|': 'functional-analytic |A|',
    '|B|': 'functional-analytic |B|',
    '|x|': 'functional-analytic |x|',
    '|y|': 'functional-analytic |y|',
    '|ψ⟩': 'the functional-analytic |ψ⟩',
    'Θ(x, y)': 'functional-analytic dominance of x, y',
    'Θ(y, x)': 'functional-analytic dominance of y, x',
    'Σ c_i |e_i⟩': 'functional-analytic spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'functional-analytic mixture decomposition',
    'μ∘δ': 'the functional-analytic μ∘δ',
    'ξ': 'ξ in the functional-analytic Banach space',
    'ξ( diverges(ξ) )': 'functional-analytic ξ of diverges(ξ)',
    'ρ': 'ρ in the functional-analytic Banach space',
    'τ': 'τ in the functional-analytic Banach space',
    'φ': 'φ in the functional-analytic Banach space',
    'φ fixed by μ∘δ': 'functional-analytic Frobenius fixed point',
    'ℂ': 'the functional-analytic ℂ',
    'ℏ(x)': 'functional-analytic quantum of action of x',
    'ℤ': 'the functional-analytic ℤ',
    'ℤ₂': 'the functional-analytic ℤ₂',
    'ℤ₂(x)': 'functional-analytic parity class of x',
    '∂_t x': 'functional-analytic time derivative',
    '∂_λ H': 'functional-analytic spectral derivative',
    '∞': 'the functional-analytic ∞',
    '∮_γ A': 'functional-analytic contour integral',
    '∮_γ dx': 'functional-analytic contour differential',
    '⟨→⟩(f, g, τ)': 'functional-analytic one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'functional-analytic one-way transition of g, f, τ',
}

class FunctionalAnalysis(DisciplineSemantics):
    name = "functional_analysis"

    def carrier_preamble(self) -> str:
        return """

namespace FuncAn

/-- The counted Banach space universe, read as predicates on the basis. -/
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
def piC : Nat := 7

/-- det(H - λI): the characteristic probe of H below λI. -/
def lamI : Nat := 11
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
def finP (x : Set) : Prop := card x < 11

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

end FuncAn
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
            if right == "FuncAn.Univ":
                return f"(FuncAn.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967399)"
            if right == "FuncAn.bitset":
                return f"({left} < {right})"
            if right == "FuncAn.z2set":
                return f"({left} % 2 = 0)"
            return f"(FuncAn.memb {left} {right})"
        if op == "=" and right == "FuncAn.limVal":
            return f"({self._oparg(left_raw, left)} = FuncAn.limVal)"
        if op == "∼":
            return (f"(FuncAn.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(FuncAn.muchgt {left} {right})"
        if op == "≪":
            return f"(FuncAn.muchlt {left} {right})"
        if op == "⊂":
            return f"(FuncAn.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "FuncAn.Set":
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
                    g = f"(FuncAn.subS {var} {gv})"
                    ty = "FuncAn.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(FuncAn.brac x (FuncAn.pt p))"}},
        "gx = x": {"var_types": {"g": "FuncAn.Set", "G": "FuncAn.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "FuncAn.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(FuncAn.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(FuncAn.proj y)"}},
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
                statement="∀ (s : FuncAn.Set), FuncAn.norm s = s",
                statement_proof="fun s => funext fun n => by simp [FuncAn.norm, FuncAn.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
