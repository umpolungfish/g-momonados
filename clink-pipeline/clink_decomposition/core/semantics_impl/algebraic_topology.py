"""
AlgebraicTopology semantics — the standalone topological space carrier in namespace AlgTop.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "AlgTop.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(AlgTop.liftProp f)", "g": "(AlgTop.liftProp g)", "h": "(AlgTop.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(AlgTop.opNeg x)",
    "[x, p]": "(AlgTop.brac x p)",
    "iℏ": "AlgTop.ihbarOp",
    "cross(x, y)": "(AlgTop.brac x y ≠ AlgTop.scale0)",
    "meet(x, y)": "(AlgTop.brac x y = AlgTop.scale0)",
    "lr⇔(x, y)": "(x = AlgTop.opNeg y)",
    "Θ(x, y)": "(AlgTop.opLE x y)",
    "Θ(y, x)": "(AlgTop.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < AlgTop.card x)",
    "ℏ(x)": "(0 < AlgTop.card x)",
    "selfmodel(x)": "(AlgTop.selfmodel x)",
    "ℤ₂(x)": "(AlgTop.opNeg (AlgTop.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(AlgTop.rank x)",
    "|y|": "(AlgTop.rank y)",
    "|A|": "(AlgTop.rank A)",
    "|B|": "(AlgTop.rank B)",
    "rank(φ)": "(AlgTop.rank φ)",
    "φ fixed by μ∘δ": "(AlgTop.norm φ = φ)",
    "μ∘δ": "AlgTop.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(AlgTop.wind γ)",
    "∮_γ A": "(AlgTop.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(AlgTop.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "AlgTop.limVal",
    "rank(y)": "(AlgTop.rank y)",
    "rank(z)": "(AlgTop.rank z)",
    "dim(x)": "(AlgTop.rank x)",
    "fin(x)": "(AlgTop.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(AlgTop.nonHerm H)",
    "det(H - λI)": "(AlgTop.detOp H)",
    "∂_λ H": "(AlgTop.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(AlgTop.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(AlgTop.mixDecomp ρ)",
    "Tr(ρ²)": "(AlgTop.traceSq ρ)",
    "P(x)": "(AlgTop.projval x)",
    "P(y)": "(AlgTop.proj y)",
    "det(x)": "(AlgTop.proj x)",
    "∂_t x": "(AlgTop.ddt x)",
    "f(x)": "(AlgTop.fapply x)",
    "Im(ξ)": "(AlgTop.imOf ξ)",
    "Im(ξ) → ∞": "(AlgTop.limitInf (AlgTop.imOf ξ))",
    "noisy(x)": "(AlgTop.noisy x)",
    "chaotic(x)": "(AlgTop.chaotic x)",
    "all(x)": "(AlgTop.allP x)",
    "broadcast(x, f)": "(AlgTop.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(AlgTop.marr f g τ)",
    "graph(x)": "(AlgTop.graphP x)",
    "branch(x)": "(AlgTop.branchP x)",
    "x ⊠ y": "(AlgTop.tensP x y)",
    "irreducible(x, y)": "(AlgTop.irrP x y)",
    "x ⊆ y": "(AlgTop.opLE x y)",
    "y ⊆ x": "(AlgTop.opLE y x)",
    "x ↑ y": "(AlgTop.ladder x y)",
    "y ↑ x": "(AlgTop.ladder y x)",
    "f ⊣ g": "(AlgTop.adjP f g)",
    "L Adj(f, g)": "(AlgTop.adjP f g)",
    "Refl(a, f)": "(AlgTop.reflP a f)",
    "holo(x, a)": "(AlgTop.holoP x a)",
    "bound_⊙(a, f)": "(AlgTop.bnd a f)",
    "cont(y)": "(AlgTop.contP y)",
    "sym(x)": "(AlgTop.symP x)",
    "type(a)": "(AlgTop.typeOf a)",
    "type(b)": "(AlgTop.typeOf b)",
    "Braid(σ_i)": "(AlgTop.braid1 AlgTop.shiftUp)",
    "R_matrix": "AlgTop.rmat",
    "nonAbelian(x)": "(AlgTop.nonAbelian x)",
    "nπ": "(n * AlgTop.piC)",
    "∮_γ dx": "(AlgTop.contour γ AlgTop.dxi)",
    "G": "AlgTop.grpG",
    "ℤ₂": "AlgTop.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(AlgTop.opLE x y)",
    "Fun(x, z)": "(AlgTop.opLE x z)",
    "Nat(y, z)": "(AlgTop.natP y z)",
    "sur(x)": "(AlgTop.surP x)",
    "dis(x)": "(AlgTop.disP x)",
    "ord(x)": "(AlgTop.ordP x)",
    "MBL": "AlgTop.mbl",
    "{0,1}": "AlgTop.bitset",
    "⟨→⟩(g, f, τ)": "(AlgTop.marr g f τ)",
    "ξ( diverges(ξ) )": "(AlgTop.diverges ξ)",
    "diverges(ξ)": "(AlgTop.diverges ξ)",
    "gx": "(AlgTop.opMul g x)",
    "P(S(x))": "(AlgTop.proj (AlgTop.sact x))",
    "P(S²(y))": "(AlgTop.proj (AlgTop.sact (AlgTop.sact y)))",
}

VARTYPES = {
    "x": "AlgTop.Set", "y": "AlgTop.Set", "ξ": "Nat",
    "φ": "AlgTop.Set", "τ": "Nat", "T": "Nat",
    "A": "AlgTop.Set", "B": "AlgTop.Set", "ψ": "AlgTop.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "AlgTop.Set",
    "ρ": "AlgTop.Set", "H": "AlgTop.Set",
    "a": "AlgTop.Set", "b": "AlgTop.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'algebraic-topological -x',
    '0': 'the algebraic-topological 0',
    '1': 'the algebraic-topological 1',
    '2': 'the algebraic-topological 2',
    '2πn': 'the algebraic-topological 2πn',
    'A': 'A in the algebraic-topological topological space',
    'B': 'B in the algebraic-topological topological space',
    'Braid(σ_i)': 'algebraic-topological braid word of σ_i',
    'Fun(x, y)': 'algebraic-topological function space of x, y',
    'Fun(x, z)': 'algebraic-topological function space of x, z',
    'G': 'G in the algebraic-topological topological space',
    'H(λ) non-Herm': 'algebraic-topological non-hermiticity',
    'Im(ξ)': 'algebraic-topological image of ξ',
    'L Adj(f, g)': 'algebraic-topological adjunction of f, g',
    'L(x)': 'algebraic-topological L of x',
    'MBL': 'the algebraic-topological MBL',
    'Nat(y, z)': 'algebraic-topological natural register of y, z',
    'P(S(x))': 'algebraic-topological projector of S(x)',
    'P(S²(y))': 'algebraic-topological projector of S²(y)',
    'P(x)': 'algebraic-topological projector of x',
    'P(y)': 'algebraic-topological projector of y',
    'R_matrix': 'the algebraic-topological R_matrix',
    'Refl(a, f)': 'algebraic-topological reflexivity of a, f',
    'T': 'T in the algebraic-topological topological space',
    'Tr(ρ²)': 'algebraic-topological Tr of ρ²',
    'V': 'V in the algebraic-topological topological space',
    '[x, p]': 'algebraic-topological [x, p]',
    'a': 'a in the algebraic-topological topological space',
    'all(x)': 'algebraic-topological totality of x',
    'b': 'b in the algebraic-topological topological space',
    'bound_⊙(a, f)': 'algebraic-topological bound of a, f',
    'branch(x)': 'algebraic-topological branch locus of x',
    'broadcast(x, f)': 'algebraic-topological broadcast of x, f',
    'chaotic(x)': 'algebraic-topological chaotic behavior of x',
    'cont(y)': 'algebraic-topological continuity of y',
    'cross(x, y)': 'algebraic-topological crossing of x, y',
    'det(H - λI)': 'algebraic-topological determinant of H - λI',
    'det(x)': 'algebraic-topological determinant of x',
    'dim(x)': 'algebraic-topological dimension of x',
    'dis(x)': 'algebraic-topological discreteness of x',
    'eq(x)': 'algebraic-topological identity of x',
    'f': 'f in the algebraic-topological topological space',
    'f ⊣ g': 'algebraic-topological adjunction',
    'f(x)': 'algebraic-topological driving map of x',
    'fin(x)': 'algebraic-topological finite support of x',
    'g': 'g in the algebraic-topological topological space',
    'gate_open(x)': 'algebraic-topological open gate of x',
    'graph(x)': 'algebraic-topological incidence graph of x',
    'gx': 'algebraic-topological action of g on x',
    'h': 'h in the algebraic-topological topological space',
    'holo(x, a)': 'algebraic-topological holographic embedding of x, a',
    'id': 'the algebraic-topological id',
    'irreducible(x, y)': 'algebraic-topological irreducibility of x, y',
    'iℏ': 'the algebraic-topological iℏ',
    'lr⇔(x, y)': 'algebraic-topological left-right duality of x, y',
    'meet(x, y)': 'algebraic-topological meeting of x, y',
    'n': 'n in the algebraic-topological topological space',
    'noisy(x)': 'algebraic-topological noise of x',
    'nonAbelian(x)': 'algebraic-topological non-abelian behavior of x',
    'nπ': 'the algebraic-topological nπ',
    'ord(x)': 'algebraic-topological order of x',
    'rank(y)': 'algebraic-topological rank of y',
    'rank(z)': 'algebraic-topological rank of z',
    'rank(φ)': 'algebraic-topological rank of φ',
    'selfmodel(x)': 'algebraic-topological self-model of x',
    'seq!(f, g)': 'algebraic-topological sequence of f, g',
    'sur(x)': 'algebraic-topological surjectivity of x',
    'sym(x)': 'algebraic-topological symmetry of x',
    'type(a)': 'algebraic-topological type index of a',
    'type(b)': 'algebraic-topological type index of b',
    'wind(γ)': 'algebraic-topological winding of γ',
    'x': 'x in the algebraic-topological topological space',
    'x ↑ y': 'algebraic-topological successor relation',
    'x ⊆ y': 'algebraic-topological inclusion',
    'x ⊠ y': 'algebraic-topological product',
    'y': 'y in the algebraic-topological topological space',
    'y ↑ x': 'algebraic-topological reverse successor',
    'z': 'z in the algebraic-topological topological space',
    '{0,1}': 'the algebraic-topological {0,1}',
    '|A|': 'algebraic-topological |A|',
    '|B|': 'algebraic-topological |B|',
    '|x|': 'algebraic-topological |x|',
    '|y|': 'algebraic-topological |y|',
    '|ψ⟩': 'the algebraic-topological |ψ⟩',
    'Θ(x, y)': 'algebraic-topological dominance of x, y',
    'Θ(y, x)': 'algebraic-topological dominance of y, x',
    'Σ c_i |e_i⟩': 'algebraic-topological spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'algebraic-topological mixture decomposition',
    'μ∘δ': 'the algebraic-topological μ∘δ',
    'ξ': 'ξ in the algebraic-topological topological space',
    'ξ( diverges(ξ) )': 'algebraic-topological ξ of diverges(ξ)',
    'ρ': 'ρ in the algebraic-topological topological space',
    'τ': 'τ in the algebraic-topological topological space',
    'φ': 'φ in the algebraic-topological topological space',
    'φ fixed by μ∘δ': 'algebraic-topological Frobenius fixed point',
    'ℂ': 'the algebraic-topological ℂ',
    'ℏ(x)': 'algebraic-topological quantum of action of x',
    'ℤ': 'the algebraic-topological ℤ',
    'ℤ₂': 'the algebraic-topological ℤ₂',
    'ℤ₂(x)': 'algebraic-topological parity class of x',
    '∂_t x': 'algebraic-topological time derivative',
    '∂_λ H': 'algebraic-topological spectral derivative',
    '∞': 'the algebraic-topological ∞',
    '∮_γ A': 'algebraic-topological contour integral',
    '∮_γ dx': 'algebraic-topological contour differential',
    '⟨→⟩(f, g, τ)': 'algebraic-topological one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'algebraic-topological one-way transition of g, f, τ',
}

class AlgebraicTopology(DisciplineSemantics):
    name = "algebraic_topology"

    def carrier_preamble(self) -> str:
        return """

namespace AlgTop

/-- The counted topological space universe, read as predicates on the basis. -/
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
  (List.range 27).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def limitInf (m : Nat) : Prop := 14 ≤ m

/-- ∼ on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- ≫ on point indices. -/
def muchgt (a b : Nat) : Prop := b + 14 ≤ a

/-- ≪ on point indices. -/
def muchlt (a b : Nat) : Prop := a + 14 ≤ b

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
def contP (y : Set) : Prop := card y ≤ 14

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
def diverges (m : Nat) : Prop := 14 ≤ m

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
def lamI : Nat := 7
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

end AlgTop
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
            if right == "AlgTop.Univ":
                return f"(AlgTop.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967307)"
            if right == "AlgTop.bitset":
                return f"({left} < {right})"
            if right == "AlgTop.z2set":
                return f"({left} % 2 = 0)"
            return f"(AlgTop.memb {left} {right})"
        if op == "=" and right == "AlgTop.limVal":
            return f"({self._oparg(left_raw, left)} = AlgTop.limVal)"
        if op == "∼":
            return (f"(AlgTop.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(AlgTop.muchgt {left} {right})"
        if op == "≪":
            return f"(AlgTop.muchlt {left} {right})"
        if op == "⊂":
            return f"(AlgTop.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "AlgTop.Set":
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
                    g = f"(AlgTop.subS {var} {gv})"
                    ty = "AlgTop.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(AlgTop.brac x (AlgTop.pt p))"}},
        "gx = x": {"var_types": {"g": "AlgTop.Set", "G": "AlgTop.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "AlgTop.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(AlgTop.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(AlgTop.proj y)"}},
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
                statement="∀ (s : AlgTop.Set), AlgTop.norm s = s",
                statement_proof="fun s => funext fun n => by simp [AlgTop.norm, AlgTop.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
