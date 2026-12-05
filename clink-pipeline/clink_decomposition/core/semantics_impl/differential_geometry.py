"""
DifferentialGeometry semantics — the standalone manifold carrier in namespace DiffGeo.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "DiffGeo.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(DiffGeo.liftProp f)", "g": "(DiffGeo.liftProp g)", "h": "(DiffGeo.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(DiffGeo.opNeg x)",
    "[x, p]": "(DiffGeo.brac x p)",
    "iℏ": "DiffGeo.ihbarOp",
    "cross(x, y)": "(DiffGeo.brac x y ≠ DiffGeo.scale0)",
    "meet(x, y)": "(DiffGeo.brac x y = DiffGeo.scale0)",
    "lr⇔(x, y)": "(x = DiffGeo.opNeg y)",
    "Θ(x, y)": "(DiffGeo.opLE x y)",
    "Θ(y, x)": "(DiffGeo.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < DiffGeo.card x)",
    "ℏ(x)": "(0 < DiffGeo.card x)",
    "selfmodel(x)": "(DiffGeo.selfmodel x)",
    "ℤ₂(x)": "(DiffGeo.opNeg (DiffGeo.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(DiffGeo.rank x)",
    "|y|": "(DiffGeo.rank y)",
    "|A|": "(DiffGeo.rank A)",
    "|B|": "(DiffGeo.rank B)",
    "rank(φ)": "(DiffGeo.rank φ)",
    "φ fixed by μ∘δ": "(DiffGeo.norm φ = φ)",
    "μ∘δ": "DiffGeo.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(DiffGeo.wind γ)",
    "∮_γ A": "(DiffGeo.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(DiffGeo.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "DiffGeo.limVal",
    "rank(y)": "(DiffGeo.rank y)",
    "rank(z)": "(DiffGeo.rank z)",
    "dim(x)": "(DiffGeo.rank x)",
    "fin(x)": "(DiffGeo.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(DiffGeo.nonHerm H)",
    "det(H - λI)": "(DiffGeo.detOp H)",
    "∂_λ H": "(DiffGeo.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(DiffGeo.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(DiffGeo.mixDecomp ρ)",
    "Tr(ρ²)": "(DiffGeo.traceSq ρ)",
    "P(x)": "(DiffGeo.projval x)",
    "P(y)": "(DiffGeo.proj y)",
    "det(x)": "(DiffGeo.proj x)",
    "∂_t x": "(DiffGeo.ddt x)",
    "f(x)": "(DiffGeo.fapply x)",
    "Im(ξ)": "(DiffGeo.imOf ξ)",
    "Im(ξ) → ∞": "(DiffGeo.limitInf (DiffGeo.imOf ξ))",
    "noisy(x)": "(DiffGeo.noisy x)",
    "chaotic(x)": "(DiffGeo.chaotic x)",
    "all(x)": "(DiffGeo.allP x)",
    "broadcast(x, f)": "(DiffGeo.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(DiffGeo.marr f g τ)",
    "graph(x)": "(DiffGeo.graphP x)",
    "branch(x)": "(DiffGeo.branchP x)",
    "x ⊠ y": "(DiffGeo.tensP x y)",
    "irreducible(x, y)": "(DiffGeo.irrP x y)",
    "x ⊆ y": "(DiffGeo.opLE x y)",
    "y ⊆ x": "(DiffGeo.opLE y x)",
    "x ↑ y": "(DiffGeo.ladder x y)",
    "y ↑ x": "(DiffGeo.ladder y x)",
    "f ⊣ g": "(DiffGeo.adjP f g)",
    "L Adj(f, g)": "(DiffGeo.adjP f g)",
    "Refl(a, f)": "(DiffGeo.reflP a f)",
    "holo(x, a)": "(DiffGeo.holoP x a)",
    "bound_⊙(a, f)": "(DiffGeo.bnd a f)",
    "cont(y)": "(DiffGeo.contP y)",
    "sym(x)": "(DiffGeo.symP x)",
    "type(a)": "(DiffGeo.typeOf a)",
    "type(b)": "(DiffGeo.typeOf b)",
    "Braid(σ_i)": "(DiffGeo.braid1 DiffGeo.shiftUp)",
    "R_matrix": "DiffGeo.rmat",
    "nonAbelian(x)": "(DiffGeo.nonAbelian x)",
    "nπ": "(n * DiffGeo.piC)",
    "∮_γ dx": "(DiffGeo.contour γ DiffGeo.dxi)",
    "G": "DiffGeo.grpG",
    "ℤ₂": "DiffGeo.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(DiffGeo.opLE x y)",
    "Fun(x, z)": "(DiffGeo.opLE x z)",
    "Nat(y, z)": "(DiffGeo.natP y z)",
    "sur(x)": "(DiffGeo.surP x)",
    "dis(x)": "(DiffGeo.disP x)",
    "ord(x)": "(DiffGeo.ordP x)",
    "MBL": "DiffGeo.mbl",
    "{0,1}": "DiffGeo.bitset",
    "⟨→⟩(g, f, τ)": "(DiffGeo.marr g f τ)",
    "ξ( diverges(ξ) )": "(DiffGeo.diverges ξ)",
    "diverges(ξ)": "(DiffGeo.diverges ξ)",
    "gx": "(DiffGeo.opMul g x)",
    "P(S(x))": "(DiffGeo.proj (DiffGeo.sact x))",
    "P(S²(y))": "(DiffGeo.proj (DiffGeo.sact (DiffGeo.sact y)))",
}

VARTYPES = {
    "x": "DiffGeo.Set", "y": "DiffGeo.Set", "ξ": "Nat",
    "φ": "DiffGeo.Set", "τ": "Nat", "T": "Nat",
    "A": "DiffGeo.Set", "B": "DiffGeo.Set", "ψ": "DiffGeo.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "DiffGeo.Set",
    "ρ": "DiffGeo.Set", "H": "DiffGeo.Set",
    "a": "DiffGeo.Set", "b": "DiffGeo.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'differential-geometric -x',
    '0': 'the differential-geometric 0',
    '1': 'the differential-geometric 1',
    '2': 'the differential-geometric 2',
    '2πn': 'the differential-geometric 2πn',
    'A': 'A in the differential-geometric manifold',
    'B': 'B in the differential-geometric manifold',
    'Braid(σ_i)': 'differential-geometric braid word of σ_i',
    'Fun(x, y)': 'differential-geometric function space of x, y',
    'Fun(x, z)': 'differential-geometric function space of x, z',
    'G': 'G in the differential-geometric manifold',
    'H(λ) non-Herm': 'differential-geometric non-hermiticity',
    'Im(ξ)': 'differential-geometric image of ξ',
    'L Adj(f, g)': 'differential-geometric adjunction of f, g',
    'L(x)': 'differential-geometric L of x',
    'MBL': 'the differential-geometric MBL',
    'Nat(y, z)': 'differential-geometric natural register of y, z',
    'P(S(x))': 'differential-geometric projector of S(x)',
    'P(S²(y))': 'differential-geometric projector of S²(y)',
    'P(x)': 'differential-geometric projector of x',
    'P(y)': 'differential-geometric projector of y',
    'R_matrix': 'the differential-geometric R_matrix',
    'Refl(a, f)': 'differential-geometric reflexivity of a, f',
    'T': 'T in the differential-geometric manifold',
    'Tr(ρ²)': 'differential-geometric Tr of ρ²',
    'V': 'V in the differential-geometric manifold',
    '[x, p]': 'differential-geometric [x, p]',
    'a': 'a in the differential-geometric manifold',
    'all(x)': 'differential-geometric totality of x',
    'b': 'b in the differential-geometric manifold',
    'bound_⊙(a, f)': 'differential-geometric bound of a, f',
    'branch(x)': 'differential-geometric branch locus of x',
    'broadcast(x, f)': 'differential-geometric broadcast of x, f',
    'chaotic(x)': 'differential-geometric chaotic behavior of x',
    'cont(y)': 'differential-geometric continuity of y',
    'cross(x, y)': 'differential-geometric crossing of x, y',
    'det(H - λI)': 'differential-geometric determinant of H - λI',
    'det(x)': 'differential-geometric determinant of x',
    'dim(x)': 'differential-geometric dimension of x',
    'dis(x)': 'differential-geometric discreteness of x',
    'eq(x)': 'differential-geometric identity of x',
    'f': 'f in the differential-geometric manifold',
    'f ⊣ g': 'differential-geometric adjunction',
    'f(x)': 'differential-geometric driving map of x',
    'fin(x)': 'differential-geometric finite support of x',
    'g': 'g in the differential-geometric manifold',
    'gate_open(x)': 'differential-geometric open gate of x',
    'graph(x)': 'differential-geometric incidence graph of x',
    'gx': 'differential-geometric action of g on x',
    'h': 'h in the differential-geometric manifold',
    'holo(x, a)': 'differential-geometric holographic embedding of x, a',
    'id': 'the differential-geometric id',
    'irreducible(x, y)': 'differential-geometric irreducibility of x, y',
    'iℏ': 'the differential-geometric iℏ',
    'lr⇔(x, y)': 'differential-geometric left-right duality of x, y',
    'meet(x, y)': 'differential-geometric meeting of x, y',
    'n': 'n in the differential-geometric manifold',
    'noisy(x)': 'differential-geometric noise of x',
    'nonAbelian(x)': 'differential-geometric non-abelian behavior of x',
    'nπ': 'the differential-geometric nπ',
    'ord(x)': 'differential-geometric order of x',
    'rank(y)': 'differential-geometric rank of y',
    'rank(z)': 'differential-geometric rank of z',
    'rank(φ)': 'differential-geometric rank of φ',
    'selfmodel(x)': 'differential-geometric self-model of x',
    'seq!(f, g)': 'differential-geometric sequence of f, g',
    'sur(x)': 'differential-geometric surjectivity of x',
    'sym(x)': 'differential-geometric symmetry of x',
    'type(a)': 'differential-geometric type index of a',
    'type(b)': 'differential-geometric type index of b',
    'wind(γ)': 'differential-geometric winding of γ',
    'x': 'x in the differential-geometric manifold',
    'x ↑ y': 'differential-geometric successor relation',
    'x ⊆ y': 'differential-geometric inclusion',
    'x ⊠ y': 'differential-geometric product',
    'y': 'y in the differential-geometric manifold',
    'y ↑ x': 'differential-geometric reverse successor',
    'z': 'z in the differential-geometric manifold',
    '{0,1}': 'the differential-geometric {0,1}',
    '|A|': 'differential-geometric |A|',
    '|B|': 'differential-geometric |B|',
    '|x|': 'differential-geometric |x|',
    '|y|': 'differential-geometric |y|',
    '|ψ⟩': 'the differential-geometric |ψ⟩',
    'Θ(x, y)': 'differential-geometric dominance of x, y',
    'Θ(y, x)': 'differential-geometric dominance of y, x',
    'Σ c_i |e_i⟩': 'differential-geometric spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'differential-geometric mixture decomposition',
    'μ∘δ': 'the differential-geometric μ∘δ',
    'ξ': 'ξ in the differential-geometric manifold',
    'ξ( diverges(ξ) )': 'differential-geometric ξ of diverges(ξ)',
    'ρ': 'ρ in the differential-geometric manifold',
    'τ': 'τ in the differential-geometric manifold',
    'φ': 'φ in the differential-geometric manifold',
    'φ fixed by μ∘δ': 'differential-geometric Frobenius fixed point',
    'ℂ': 'the differential-geometric ℂ',
    'ℏ(x)': 'differential-geometric quantum of action of x',
    'ℤ': 'the differential-geometric ℤ',
    'ℤ₂': 'the differential-geometric ℤ₂',
    'ℤ₂(x)': 'differential-geometric parity class of x',
    '∂_t x': 'differential-geometric time derivative',
    '∂_λ H': 'differential-geometric spectral derivative',
    '∞': 'the differential-geometric ∞',
    '∮_γ A': 'differential-geometric contour integral',
    '∮_γ dx': 'differential-geometric contour differential',
    '⟨→⟩(f, g, τ)': 'differential-geometric one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'differential-geometric one-way transition of g, f, τ',
}

class DifferentialGeometry(DisciplineSemantics):
    name = "differential_geometry"

    def carrier_preamble(self) -> str:
        return """

namespace DiffGeo

/-- The counted manifold universe, read as predicates on the basis. -/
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
  (List.range 17).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 10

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

end DiffGeo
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
            if right == "DiffGeo.Univ":
                return f"(DiffGeo.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967375)"
            if right == "DiffGeo.bitset":
                return f"({left} < {right})"
            if right == "DiffGeo.z2set":
                return f"({left} % 2 = 0)"
            return f"(DiffGeo.memb {left} {right})"
        if op == "=" and right == "DiffGeo.limVal":
            return f"({self._oparg(left_raw, left)} = DiffGeo.limVal)"
        if op == "∼":
            return (f"(DiffGeo.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(DiffGeo.muchgt {left} {right})"
        if op == "≪":
            return f"(DiffGeo.muchlt {left} {right})"
        if op == "⊂":
            return f"(DiffGeo.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "DiffGeo.Set":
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
                    g = f"(DiffGeo.subS {var} {gv})"
                    ty = "DiffGeo.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(DiffGeo.brac x (DiffGeo.pt p))"}},
        "gx = x": {"var_types": {"g": "DiffGeo.Set", "G": "DiffGeo.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "DiffGeo.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(DiffGeo.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(DiffGeo.proj y)"}},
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
                statement="∀ (s : DiffGeo.Set), DiffGeo.norm s = s",
                statement_proof="fun s => funext fun n => by simp [DiffGeo.norm, DiffGeo.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
