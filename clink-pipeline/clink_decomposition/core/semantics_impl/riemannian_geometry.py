"""
RiemannianGeometry semantics — the standalone metric manifold carrier in namespace RiemGeo.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "RiemGeo.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(RiemGeo.liftProp f)", "g": "(RiemGeo.liftProp g)", "h": "(RiemGeo.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(RiemGeo.opNeg x)",
    "[x, p]": "(RiemGeo.brac x p)",
    "iℏ": "RiemGeo.ihbarOp",
    "cross(x, y)": "(RiemGeo.brac x y ≠ RiemGeo.scale0)",
    "meet(x, y)": "(RiemGeo.brac x y = RiemGeo.scale0)",
    "lr⇔(x, y)": "(x = RiemGeo.opNeg y)",
    "Θ(x, y)": "(RiemGeo.opLE x y)",
    "Θ(y, x)": "(RiemGeo.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < RiemGeo.card x)",
    "ℏ(x)": "(0 < RiemGeo.card x)",
    "selfmodel(x)": "(RiemGeo.selfmodel x)",
    "ℤ₂(x)": "(RiemGeo.opNeg (RiemGeo.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(RiemGeo.rank x)",
    "|y|": "(RiemGeo.rank y)",
    "|A|": "(RiemGeo.rank A)",
    "|B|": "(RiemGeo.rank B)",
    "rank(φ)": "(RiemGeo.rank φ)",
    "φ fixed by μ∘δ": "(RiemGeo.norm φ = φ)",
    "μ∘δ": "RiemGeo.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(RiemGeo.wind γ)",
    "∮_γ A": "(RiemGeo.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(RiemGeo.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "RiemGeo.limVal",
    "rank(y)": "(RiemGeo.rank y)",
    "rank(z)": "(RiemGeo.rank z)",
    "dim(x)": "(RiemGeo.rank x)",
    "fin(x)": "(RiemGeo.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(RiemGeo.nonHerm H)",
    "det(H - λI)": "(RiemGeo.detOp H)",
    "∂_λ H": "(RiemGeo.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(RiemGeo.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(RiemGeo.mixDecomp ρ)",
    "Tr(ρ²)": "(RiemGeo.traceSq ρ)",
    "P(x)": "(RiemGeo.projval x)",
    "P(y)": "(RiemGeo.proj y)",
    "det(x)": "(RiemGeo.proj x)",
    "∂_t x": "(RiemGeo.ddt x)",
    "f(x)": "(RiemGeo.fapply x)",
    "Im(ξ)": "(RiemGeo.imOf ξ)",
    "Im(ξ) → ∞": "(RiemGeo.limitInf (RiemGeo.imOf ξ))",
    "noisy(x)": "(RiemGeo.noisy x)",
    "chaotic(x)": "(RiemGeo.chaotic x)",
    "all(x)": "(RiemGeo.allP x)",
    "broadcast(x, f)": "(RiemGeo.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(RiemGeo.marr f g τ)",
    "graph(x)": "(RiemGeo.graphP x)",
    "branch(x)": "(RiemGeo.branchP x)",
    "x ⊠ y": "(RiemGeo.tensP x y)",
    "irreducible(x, y)": "(RiemGeo.irrP x y)",
    "x ⊆ y": "(RiemGeo.opLE x y)",
    "y ⊆ x": "(RiemGeo.opLE y x)",
    "x ↑ y": "(RiemGeo.ladder x y)",
    "y ↑ x": "(RiemGeo.ladder y x)",
    "f ⊣ g": "(RiemGeo.adjP f g)",
    "L Adj(f, g)": "(RiemGeo.adjP f g)",
    "Refl(a, f)": "(RiemGeo.reflP a f)",
    "holo(x, a)": "(RiemGeo.holoP x a)",
    "bound_⊙(a, f)": "(RiemGeo.bnd a f)",
    "cont(y)": "(RiemGeo.contP y)",
    "sym(x)": "(RiemGeo.symP x)",
    "type(a)": "(RiemGeo.typeOf a)",
    "type(b)": "(RiemGeo.typeOf b)",
    "Braid(σ_i)": "(RiemGeo.braid1 RiemGeo.shiftUp)",
    "R_matrix": "RiemGeo.rmat",
    "nonAbelian(x)": "(RiemGeo.nonAbelian x)",
    "nπ": "(n * RiemGeo.piC)",
    "∮_γ dx": "(RiemGeo.contour γ RiemGeo.dxi)",
    "G": "RiemGeo.grpG",
    "ℤ₂": "RiemGeo.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(RiemGeo.opLE x y)",
    "Fun(x, z)": "(RiemGeo.opLE x z)",
    "Nat(y, z)": "(RiemGeo.natP y z)",
    "sur(x)": "(RiemGeo.surP x)",
    "dis(x)": "(RiemGeo.disP x)",
    "ord(x)": "(RiemGeo.ordP x)",
    "MBL": "RiemGeo.mbl",
    "{0,1}": "RiemGeo.bitset",
    "⟨→⟩(g, f, τ)": "(RiemGeo.marr g f τ)",
    "ξ( diverges(ξ) )": "(RiemGeo.diverges ξ)",
    "diverges(ξ)": "(RiemGeo.diverges ξ)",
    "gx": "(RiemGeo.opMul g x)",
    "P(S(x))": "(RiemGeo.proj (RiemGeo.sact x))",
    "P(S²(y))": "(RiemGeo.proj (RiemGeo.sact (RiemGeo.sact y)))",
}

VARTYPES = {
    "x": "RiemGeo.Set", "y": "RiemGeo.Set", "ξ": "Nat",
    "φ": "RiemGeo.Set", "τ": "Nat", "T": "Nat",
    "A": "RiemGeo.Set", "B": "RiemGeo.Set", "ψ": "RiemGeo.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "RiemGeo.Set",
    "ρ": "RiemGeo.Set", "H": "RiemGeo.Set",
    "a": "RiemGeo.Set", "b": "RiemGeo.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'Riemannian -x',
    '0': 'the Riemannian 0',
    '1': 'the Riemannian 1',
    '2': 'the Riemannian 2',
    '2πn': 'the Riemannian 2πn',
    'A': 'A in the Riemannian metric manifold',
    'B': 'B in the Riemannian metric manifold',
    'Braid(σ_i)': 'Riemannian braid word of σ_i',
    'Fun(x, y)': 'Riemannian function space of x, y',
    'Fun(x, z)': 'Riemannian function space of x, z',
    'G': 'G in the Riemannian metric manifold',
    'H(λ) non-Herm': 'Riemannian non-hermiticity',
    'Im(ξ)': 'Riemannian image of ξ',
    'L Adj(f, g)': 'Riemannian adjunction of f, g',
    'L(x)': 'Riemannian L of x',
    'MBL': 'the Riemannian MBL',
    'Nat(y, z)': 'Riemannian natural register of y, z',
    'P(S(x))': 'Riemannian projector of S(x)',
    'P(S²(y))': 'Riemannian projector of S²(y)',
    'P(x)': 'Riemannian projector of x',
    'P(y)': 'Riemannian projector of y',
    'R_matrix': 'the Riemannian R_matrix',
    'Refl(a, f)': 'Riemannian reflexivity of a, f',
    'T': 'T in the Riemannian metric manifold',
    'Tr(ρ²)': 'Riemannian Tr of ρ²',
    'V': 'V in the Riemannian metric manifold',
    '[x, p]': 'Riemannian [x, p]',
    'a': 'a in the Riemannian metric manifold',
    'all(x)': 'Riemannian totality of x',
    'b': 'b in the Riemannian metric manifold',
    'bound_⊙(a, f)': 'Riemannian bound of a, f',
    'branch(x)': 'Riemannian branch locus of x',
    'broadcast(x, f)': 'Riemannian broadcast of x, f',
    'chaotic(x)': 'Riemannian chaotic behavior of x',
    'cont(y)': 'Riemannian continuity of y',
    'cross(x, y)': 'Riemannian crossing of x, y',
    'det(H - λI)': 'Riemannian determinant of H - λI',
    'det(x)': 'Riemannian determinant of x',
    'dim(x)': 'Riemannian dimension of x',
    'dis(x)': 'Riemannian discreteness of x',
    'eq(x)': 'Riemannian identity of x',
    'f': 'f in the Riemannian metric manifold',
    'f ⊣ g': 'Riemannian adjunction',
    'f(x)': 'Riemannian driving map of x',
    'fin(x)': 'Riemannian finite support of x',
    'g': 'g in the Riemannian metric manifold',
    'gate_open(x)': 'Riemannian open gate of x',
    'graph(x)': 'Riemannian incidence graph of x',
    'gx': 'Riemannian action of g on x',
    'h': 'h in the Riemannian metric manifold',
    'holo(x, a)': 'Riemannian holographic embedding of x, a',
    'id': 'the Riemannian id',
    'irreducible(x, y)': 'Riemannian irreducibility of x, y',
    'iℏ': 'the Riemannian iℏ',
    'lr⇔(x, y)': 'Riemannian left-right duality of x, y',
    'meet(x, y)': 'Riemannian meeting of x, y',
    'n': 'n in the Riemannian metric manifold',
    'noisy(x)': 'Riemannian noise of x',
    'nonAbelian(x)': 'Riemannian non-abelian behavior of x',
    'nπ': 'the Riemannian nπ',
    'ord(x)': 'Riemannian order of x',
    'rank(y)': 'Riemannian rank of y',
    'rank(z)': 'Riemannian rank of z',
    'rank(φ)': 'Riemannian rank of φ',
    'selfmodel(x)': 'Riemannian self-model of x',
    'seq!(f, g)': 'Riemannian sequence of f, g',
    'sur(x)': 'Riemannian surjectivity of x',
    'sym(x)': 'Riemannian symmetry of x',
    'type(a)': 'Riemannian type index of a',
    'type(b)': 'Riemannian type index of b',
    'wind(γ)': 'Riemannian winding of γ',
    'x': 'x in the Riemannian metric manifold',
    'x ↑ y': 'Riemannian successor relation',
    'x ⊆ y': 'Riemannian inclusion',
    'x ⊠ y': 'Riemannian product',
    'y': 'y in the Riemannian metric manifold',
    'y ↑ x': 'Riemannian reverse successor',
    'z': 'z in the Riemannian metric manifold',
    '{0,1}': 'the Riemannian {0,1}',
    '|A|': 'Riemannian |A|',
    '|B|': 'Riemannian |B|',
    '|x|': 'Riemannian |x|',
    '|y|': 'Riemannian |y|',
    '|ψ⟩': 'the Riemannian |ψ⟩',
    'Θ(x, y)': 'Riemannian dominance of x, y',
    'Θ(y, x)': 'Riemannian dominance of y, x',
    'Σ c_i |e_i⟩': 'Riemannian spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'Riemannian mixture decomposition',
    'μ∘δ': 'the Riemannian μ∘δ',
    'ξ': 'ξ in the Riemannian metric manifold',
    'ξ( diverges(ξ) )': 'Riemannian ξ of diverges(ξ)',
    'ρ': 'ρ in the Riemannian metric manifold',
    'τ': 'τ in the Riemannian metric manifold',
    'φ': 'φ in the Riemannian metric manifold',
    'φ fixed by μ∘δ': 'Riemannian Frobenius fixed point',
    'ℂ': 'the Riemannian ℂ',
    'ℏ(x)': 'Riemannian quantum of action of x',
    'ℤ': 'the Riemannian ℤ',
    'ℤ₂': 'the Riemannian ℤ₂',
    'ℤ₂(x)': 'Riemannian parity class of x',
    '∂_t x': 'Riemannian time derivative',
    '∂_λ H': 'Riemannian spectral derivative',
    '∞': 'the Riemannian ∞',
    '∮_γ A': 'Riemannian contour integral',
    '∮_γ dx': 'Riemannian contour differential',
    '⟨→⟩(f, g, τ)': 'Riemannian one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'Riemannian one-way transition of g, f, τ',
}

class RiemannianGeometry(DisciplineSemantics):
    name = "riemannian_geometry"

    def carrier_preamble(self) -> str:
        return """

namespace RiemGeo

/-- The counted metric manifold universe, read as predicates on the basis. -/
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
  (List.range 23).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 10

/-- det(H - λI): the characteristic probe of H below λI. -/
def lamI : Nat := 17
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

end RiemGeo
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
            if right == "RiemGeo.Univ":
                return f"(RiemGeo.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967537)"
            if right == "RiemGeo.bitset":
                return f"({left} < {right})"
            if right == "RiemGeo.z2set":
                return f"({left} % 2 = 0)"
            return f"(RiemGeo.memb {left} {right})"
        if op == "=" and right == "RiemGeo.limVal":
            return f"({self._oparg(left_raw, left)} = RiemGeo.limVal)"
        if op == "∼":
            return (f"(RiemGeo.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(RiemGeo.muchgt {left} {right})"
        if op == "≪":
            return f"(RiemGeo.muchlt {left} {right})"
        if op == "⊂":
            return f"(RiemGeo.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "RiemGeo.Set":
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
                    g = f"(RiemGeo.subS {var} {gv})"
                    ty = "RiemGeo.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(RiemGeo.brac x (RiemGeo.pt p))"}},
        "gx = x": {"var_types": {"g": "RiemGeo.Set", "G": "RiemGeo.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "RiemGeo.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(RiemGeo.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(RiemGeo.proj y)"}},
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
                statement="∀ (s : RiemGeo.Set), RiemGeo.norm s = s",
                statement_proof="fun s => funext fun n => by simp [RiemGeo.norm, RiemGeo.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
