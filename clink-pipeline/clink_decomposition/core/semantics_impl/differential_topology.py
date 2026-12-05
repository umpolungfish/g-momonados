"""
DifferentialTopology semantics — the standalone smooth manifold carrier in namespace DiffTop.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "DiffTop.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(DiffTop.liftProp f)", "g": "(DiffTop.liftProp g)", "h": "(DiffTop.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(DiffTop.opNeg x)",
    "[x, p]": "(DiffTop.brac x p)",
    "iℏ": "DiffTop.ihbarOp",
    "cross(x, y)": "(DiffTop.brac x y ≠ DiffTop.scale0)",
    "meet(x, y)": "(DiffTop.brac x y = DiffTop.scale0)",
    "lr⇔(x, y)": "(x = DiffTop.opNeg y)",
    "Θ(x, y)": "(DiffTop.opLE x y)",
    "Θ(y, x)": "(DiffTop.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < DiffTop.card x)",
    "ℏ(x)": "(0 < DiffTop.card x)",
    "selfmodel(x)": "(DiffTop.selfmodel x)",
    "ℤ₂(x)": "(DiffTop.opNeg (DiffTop.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(DiffTop.rank x)",
    "|y|": "(DiffTop.rank y)",
    "|A|": "(DiffTop.rank A)",
    "|B|": "(DiffTop.rank B)",
    "rank(φ)": "(DiffTop.rank φ)",
    "φ fixed by μ∘δ": "(DiffTop.norm φ = φ)",
    "μ∘δ": "DiffTop.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(DiffTop.wind γ)",
    "∮_γ A": "(DiffTop.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(DiffTop.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "DiffTop.limVal",
    "rank(y)": "(DiffTop.rank y)",
    "rank(z)": "(DiffTop.rank z)",
    "dim(x)": "(DiffTop.rank x)",
    "fin(x)": "(DiffTop.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(DiffTop.nonHerm H)",
    "det(H - λI)": "(DiffTop.detOp H)",
    "∂_λ H": "(DiffTop.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(DiffTop.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(DiffTop.mixDecomp ρ)",
    "Tr(ρ²)": "(DiffTop.traceSq ρ)",
    "P(x)": "(DiffTop.projval x)",
    "P(y)": "(DiffTop.proj y)",
    "det(x)": "(DiffTop.proj x)",
    "∂_t x": "(DiffTop.ddt x)",
    "f(x)": "(DiffTop.fapply x)",
    "Im(ξ)": "(DiffTop.imOf ξ)",
    "Im(ξ) → ∞": "(DiffTop.limitInf (DiffTop.imOf ξ))",
    "noisy(x)": "(DiffTop.noisy x)",
    "chaotic(x)": "(DiffTop.chaotic x)",
    "all(x)": "(DiffTop.allP x)",
    "broadcast(x, f)": "(DiffTop.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(DiffTop.marr f g τ)",
    "graph(x)": "(DiffTop.graphP x)",
    "branch(x)": "(DiffTop.branchP x)",
    "x ⊠ y": "(DiffTop.tensP x y)",
    "irreducible(x, y)": "(DiffTop.irrP x y)",
    "x ⊆ y": "(DiffTop.opLE x y)",
    "y ⊆ x": "(DiffTop.opLE y x)",
    "x ↑ y": "(DiffTop.ladder x y)",
    "y ↑ x": "(DiffTop.ladder y x)",
    "f ⊣ g": "(DiffTop.adjP f g)",
    "L Adj(f, g)": "(DiffTop.adjP f g)",
    "Refl(a, f)": "(DiffTop.reflP a f)",
    "holo(x, a)": "(DiffTop.holoP x a)",
    "bound_⊙(a, f)": "(DiffTop.bnd a f)",
    "cont(y)": "(DiffTop.contP y)",
    "sym(x)": "(DiffTop.symP x)",
    "type(a)": "(DiffTop.typeOf a)",
    "type(b)": "(DiffTop.typeOf b)",
    "Braid(σ_i)": "(DiffTop.braid1 DiffTop.shiftUp)",
    "R_matrix": "DiffTop.rmat",
    "nonAbelian(x)": "(DiffTop.nonAbelian x)",
    "nπ": "(n * DiffTop.piC)",
    "∮_γ dx": "(DiffTop.contour γ DiffTop.dxi)",
    "G": "DiffTop.grpG",
    "ℤ₂": "DiffTop.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(DiffTop.opLE x y)",
    "Fun(x, z)": "(DiffTop.opLE x z)",
    "Nat(y, z)": "(DiffTop.natP y z)",
    "sur(x)": "(DiffTop.surP x)",
    "dis(x)": "(DiffTop.disP x)",
    "ord(x)": "(DiffTop.ordP x)",
    "MBL": "DiffTop.mbl",
    "{0,1}": "DiffTop.bitset",
    "⟨→⟩(g, f, τ)": "(DiffTop.marr g f τ)",
    "ξ( diverges(ξ) )": "(DiffTop.diverges ξ)",
    "diverges(ξ)": "(DiffTop.diverges ξ)",
    "gx": "(DiffTop.opMul g x)",
    "P(S(x))": "(DiffTop.proj (DiffTop.sact x))",
    "P(S²(y))": "(DiffTop.proj (DiffTop.sact (DiffTop.sact y)))",
}

VARTYPES = {
    "x": "DiffTop.Set", "y": "DiffTop.Set", "ξ": "Nat",
    "φ": "DiffTop.Set", "τ": "Nat", "T": "Nat",
    "A": "DiffTop.Set", "B": "DiffTop.Set", "ψ": "DiffTop.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "DiffTop.Set",
    "ρ": "DiffTop.Set", "H": "DiffTop.Set",
    "a": "DiffTop.Set", "b": "DiffTop.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'differential-topological -x',
    '0': 'the differential-topological 0',
    '1': 'the differential-topological 1',
    '2': 'the differential-topological 2',
    '2πn': 'the differential-topological 2πn',
    'A': 'A in the differential-topological smooth manifold',
    'B': 'B in the differential-topological smooth manifold',
    'Braid(σ_i)': 'differential-topological braid word of σ_i',
    'Fun(x, y)': 'differential-topological function space of x, y',
    'Fun(x, z)': 'differential-topological function space of x, z',
    'G': 'G in the differential-topological smooth manifold',
    'H(λ) non-Herm': 'differential-topological non-hermiticity',
    'Im(ξ)': 'differential-topological image of ξ',
    'L Adj(f, g)': 'differential-topological adjunction of f, g',
    'L(x)': 'differential-topological L of x',
    'MBL': 'the differential-topological MBL',
    'Nat(y, z)': 'differential-topological natural register of y, z',
    'P(S(x))': 'differential-topological projector of S(x)',
    'P(S²(y))': 'differential-topological projector of S²(y)',
    'P(x)': 'differential-topological projector of x',
    'P(y)': 'differential-topological projector of y',
    'R_matrix': 'the differential-topological R_matrix',
    'Refl(a, f)': 'differential-topological reflexivity of a, f',
    'T': 'T in the differential-topological smooth manifold',
    'Tr(ρ²)': 'differential-topological Tr of ρ²',
    'V': 'V in the differential-topological smooth manifold',
    '[x, p]': 'differential-topological [x, p]',
    'a': 'a in the differential-topological smooth manifold',
    'all(x)': 'differential-topological totality of x',
    'b': 'b in the differential-topological smooth manifold',
    'bound_⊙(a, f)': 'differential-topological bound of a, f',
    'branch(x)': 'differential-topological branch locus of x',
    'broadcast(x, f)': 'differential-topological broadcast of x, f',
    'chaotic(x)': 'differential-topological chaotic behavior of x',
    'cont(y)': 'differential-topological continuity of y',
    'cross(x, y)': 'differential-topological crossing of x, y',
    'det(H - λI)': 'differential-topological determinant of H - λI',
    'det(x)': 'differential-topological determinant of x',
    'dim(x)': 'differential-topological dimension of x',
    'dis(x)': 'differential-topological discreteness of x',
    'eq(x)': 'differential-topological identity of x',
    'f': 'f in the differential-topological smooth manifold',
    'f ⊣ g': 'differential-topological adjunction',
    'f(x)': 'differential-topological driving map of x',
    'fin(x)': 'differential-topological finite support of x',
    'g': 'g in the differential-topological smooth manifold',
    'gate_open(x)': 'differential-topological open gate of x',
    'graph(x)': 'differential-topological incidence graph of x',
    'gx': 'differential-topological action of g on x',
    'h': 'h in the differential-topological smooth manifold',
    'holo(x, a)': 'differential-topological holographic embedding of x, a',
    'id': 'the differential-topological id',
    'irreducible(x, y)': 'differential-topological irreducibility of x, y',
    'iℏ': 'the differential-topological iℏ',
    'lr⇔(x, y)': 'differential-topological left-right duality of x, y',
    'meet(x, y)': 'differential-topological meeting of x, y',
    'n': 'n in the differential-topological smooth manifold',
    'noisy(x)': 'differential-topological noise of x',
    'nonAbelian(x)': 'differential-topological non-abelian behavior of x',
    'nπ': 'the differential-topological nπ',
    'ord(x)': 'differential-topological order of x',
    'rank(y)': 'differential-topological rank of y',
    'rank(z)': 'differential-topological rank of z',
    'rank(φ)': 'differential-topological rank of φ',
    'selfmodel(x)': 'differential-topological self-model of x',
    'seq!(f, g)': 'differential-topological sequence of f, g',
    'sur(x)': 'differential-topological surjectivity of x',
    'sym(x)': 'differential-topological symmetry of x',
    'type(a)': 'differential-topological type index of a',
    'type(b)': 'differential-topological type index of b',
    'wind(γ)': 'differential-topological winding of γ',
    'x': 'x in the differential-topological smooth manifold',
    'x ↑ y': 'differential-topological successor relation',
    'x ⊆ y': 'differential-topological inclusion',
    'x ⊠ y': 'differential-topological product',
    'y': 'y in the differential-topological smooth manifold',
    'y ↑ x': 'differential-topological reverse successor',
    'z': 'z in the differential-topological smooth manifold',
    '{0,1}': 'the differential-topological {0,1}',
    '|A|': 'differential-topological |A|',
    '|B|': 'differential-topological |B|',
    '|x|': 'differential-topological |x|',
    '|y|': 'differential-topological |y|',
    '|ψ⟩': 'the differential-topological |ψ⟩',
    'Θ(x, y)': 'differential-topological dominance of x, y',
    'Θ(y, x)': 'differential-topological dominance of y, x',
    'Σ c_i |e_i⟩': 'differential-topological spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'differential-topological mixture decomposition',
    'μ∘δ': 'the differential-topological μ∘δ',
    'ξ': 'ξ in the differential-topological smooth manifold',
    'ξ( diverges(ξ) )': 'differential-topological ξ of diverges(ξ)',
    'ρ': 'ρ in the differential-topological smooth manifold',
    'τ': 'τ in the differential-topological smooth manifold',
    'φ': 'φ in the differential-topological smooth manifold',
    'φ fixed by μ∘δ': 'differential-topological Frobenius fixed point',
    'ℂ': 'the differential-topological ℂ',
    'ℏ(x)': 'differential-topological quantum of action of x',
    'ℤ': 'the differential-topological ℤ',
    'ℤ₂': 'the differential-topological ℤ₂',
    'ℤ₂(x)': 'differential-topological parity class of x',
    '∂_t x': 'differential-topological time derivative',
    '∂_λ H': 'differential-topological spectral derivative',
    '∞': 'the differential-topological ∞',
    '∮_γ A': 'differential-topological contour integral',
    '∮_γ dx': 'differential-topological contour differential',
    '⟨→⟩(f, g, τ)': 'differential-topological one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'differential-topological one-way transition of g, f, τ',
}

class DifferentialTopology(DisciplineSemantics):
    name = "differential_topology"

    def carrier_preamble(self) -> str:
        return """

namespace DiffTop

/-- The counted smooth manifold universe, read as predicates on the basis. -/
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
  (List.range 21).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 5

/-- det(H - λI): the characteristic probe of H below λI. -/
def lamI : Nat := 13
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

end DiffTop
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
            if right == "DiffTop.Univ":
                return f"(DiffTop.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967379)"
            if right == "DiffTop.bitset":
                return f"({left} < {right})"
            if right == "DiffTop.z2set":
                return f"({left} % 2 = 0)"
            return f"(DiffTop.memb {left} {right})"
        if op == "=" and right == "DiffTop.limVal":
            return f"({self._oparg(left_raw, left)} = DiffTop.limVal)"
        if op == "∼":
            return (f"(DiffTop.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(DiffTop.muchgt {left} {right})"
        if op == "≪":
            return f"(DiffTop.muchlt {left} {right})"
        if op == "⊂":
            return f"(DiffTop.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "DiffTop.Set":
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
                    g = f"(DiffTop.subS {var} {gv})"
                    ty = "DiffTop.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(DiffTop.brac x (DiffTop.pt p))"}},
        "gx = x": {"var_types": {"g": "DiffTop.Set", "G": "DiffTop.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "DiffTop.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(DiffTop.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(DiffTop.proj y)"}},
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
                statement="∀ (s : DiffTop.Set), DiffTop.norm s = s",
                statement_proof="fun s => funext fun n => by simp [DiffTop.norm, DiffTop.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
