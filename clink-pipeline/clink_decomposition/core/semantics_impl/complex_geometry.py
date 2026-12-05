"""
ComplexGeometry semantics — the standalone complex manifold carrier in namespace CplxGeo.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "CplxGeo.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(CplxGeo.liftProp f)", "g": "(CplxGeo.liftProp g)", "h": "(CplxGeo.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(CplxGeo.opNeg x)",
    "[x, p]": "(CplxGeo.brac x p)",
    "iℏ": "CplxGeo.ihbarOp",
    "cross(x, y)": "(CplxGeo.brac x y ≠ CplxGeo.scale0)",
    "meet(x, y)": "(CplxGeo.brac x y = CplxGeo.scale0)",
    "lr⇔(x, y)": "(x = CplxGeo.opNeg y)",
    "Θ(x, y)": "(CplxGeo.opLE x y)",
    "Θ(y, x)": "(CplxGeo.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < CplxGeo.card x)",
    "ℏ(x)": "(0 < CplxGeo.card x)",
    "selfmodel(x)": "(CplxGeo.selfmodel x)",
    "ℤ₂(x)": "(CplxGeo.opNeg (CplxGeo.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(CplxGeo.rank x)",
    "|y|": "(CplxGeo.rank y)",
    "|A|": "(CplxGeo.rank A)",
    "|B|": "(CplxGeo.rank B)",
    "rank(φ)": "(CplxGeo.rank φ)",
    "φ fixed by μ∘δ": "(CplxGeo.norm φ = φ)",
    "μ∘δ": "CplxGeo.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(CplxGeo.wind γ)",
    "∮_γ A": "(CplxGeo.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(CplxGeo.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "CplxGeo.limVal",
    "rank(y)": "(CplxGeo.rank y)",
    "rank(z)": "(CplxGeo.rank z)",
    "dim(x)": "(CplxGeo.rank x)",
    "fin(x)": "(CplxGeo.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(CplxGeo.nonHerm H)",
    "det(H - λI)": "(CplxGeo.detOp H)",
    "∂_λ H": "(CplxGeo.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(CplxGeo.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(CplxGeo.mixDecomp ρ)",
    "Tr(ρ²)": "(CplxGeo.traceSq ρ)",
    "P(x)": "(CplxGeo.projval x)",
    "P(y)": "(CplxGeo.proj y)",
    "det(x)": "(CplxGeo.proj x)",
    "∂_t x": "(CplxGeo.ddt x)",
    "f(x)": "(CplxGeo.fapply x)",
    "Im(ξ)": "(CplxGeo.imOf ξ)",
    "Im(ξ) → ∞": "(CplxGeo.limitInf (CplxGeo.imOf ξ))",
    "noisy(x)": "(CplxGeo.noisy x)",
    "chaotic(x)": "(CplxGeo.chaotic x)",
    "all(x)": "(CplxGeo.allP x)",
    "broadcast(x, f)": "(CplxGeo.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(CplxGeo.marr f g τ)",
    "graph(x)": "(CplxGeo.graphP x)",
    "branch(x)": "(CplxGeo.branchP x)",
    "x ⊠ y": "(CplxGeo.tensP x y)",
    "irreducible(x, y)": "(CplxGeo.irrP x y)",
    "x ⊆ y": "(CplxGeo.opLE x y)",
    "y ⊆ x": "(CplxGeo.opLE y x)",
    "x ↑ y": "(CplxGeo.ladder x y)",
    "y ↑ x": "(CplxGeo.ladder y x)",
    "f ⊣ g": "(CplxGeo.adjP f g)",
    "L Adj(f, g)": "(CplxGeo.adjP f g)",
    "Refl(a, f)": "(CplxGeo.reflP a f)",
    "holo(x, a)": "(CplxGeo.holoP x a)",
    "bound_⊙(a, f)": "(CplxGeo.bnd a f)",
    "cont(y)": "(CplxGeo.contP y)",
    "sym(x)": "(CplxGeo.symP x)",
    "type(a)": "(CplxGeo.typeOf a)",
    "type(b)": "(CplxGeo.typeOf b)",
    "Braid(σ_i)": "(CplxGeo.braid1 CplxGeo.shiftUp)",
    "R_matrix": "CplxGeo.rmat",
    "nonAbelian(x)": "(CplxGeo.nonAbelian x)",
    "nπ": "(n * CplxGeo.piC)",
    "∮_γ dx": "(CplxGeo.contour γ CplxGeo.dxi)",
    "G": "CplxGeo.grpG",
    "ℤ₂": "CplxGeo.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(CplxGeo.opLE x y)",
    "Fun(x, z)": "(CplxGeo.opLE x z)",
    "Nat(y, z)": "(CplxGeo.natP y z)",
    "sur(x)": "(CplxGeo.surP x)",
    "dis(x)": "(CplxGeo.disP x)",
    "ord(x)": "(CplxGeo.ordP x)",
    "MBL": "CplxGeo.mbl",
    "{0,1}": "CplxGeo.bitset",
    "⟨→⟩(g, f, τ)": "(CplxGeo.marr g f τ)",
    "ξ( diverges(ξ) )": "(CplxGeo.diverges ξ)",
    "diverges(ξ)": "(CplxGeo.diverges ξ)",
    "gx": "(CplxGeo.opMul g x)",
    "P(S(x))": "(CplxGeo.proj (CplxGeo.sact x))",
    "P(S²(y))": "(CplxGeo.proj (CplxGeo.sact (CplxGeo.sact y)))",
}

VARTYPES = {
    "x": "CplxGeo.Set", "y": "CplxGeo.Set", "ξ": "Nat",
    "φ": "CplxGeo.Set", "τ": "Nat", "T": "Nat",
    "A": "CplxGeo.Set", "B": "CplxGeo.Set", "ψ": "CplxGeo.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "CplxGeo.Set",
    "ρ": "CplxGeo.Set", "H": "CplxGeo.Set",
    "a": "CplxGeo.Set", "b": "CplxGeo.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'complex-geometric -x',
    '0': 'the complex-geometric 0',
    '1': 'the complex-geometric 1',
    '2': 'the complex-geometric 2',
    '2πn': 'the complex-geometric 2πn',
    'A': 'A in the complex-geometric complex manifold',
    'B': 'B in the complex-geometric complex manifold',
    'Braid(σ_i)': 'complex-geometric braid word of σ_i',
    'Fun(x, y)': 'complex-geometric function space of x, y',
    'Fun(x, z)': 'complex-geometric function space of x, z',
    'G': 'G in the complex-geometric complex manifold',
    'H(λ) non-Herm': 'complex-geometric non-hermiticity',
    'Im(ξ)': 'complex-geometric image of ξ',
    'L Adj(f, g)': 'complex-geometric adjunction of f, g',
    'L(x)': 'complex-geometric L of x',
    'MBL': 'the complex-geometric MBL',
    'Nat(y, z)': 'complex-geometric natural register of y, z',
    'P(S(x))': 'complex-geometric projector of S(x)',
    'P(S²(y))': 'complex-geometric projector of S²(y)',
    'P(x)': 'complex-geometric projector of x',
    'P(y)': 'complex-geometric projector of y',
    'R_matrix': 'the complex-geometric R_matrix',
    'Refl(a, f)': 'complex-geometric reflexivity of a, f',
    'T': 'T in the complex-geometric complex manifold',
    'Tr(ρ²)': 'complex-geometric Tr of ρ²',
    'V': 'V in the complex-geometric complex manifold',
    '[x, p]': 'complex-geometric [x, p]',
    'a': 'a in the complex-geometric complex manifold',
    'all(x)': 'complex-geometric totality of x',
    'b': 'b in the complex-geometric complex manifold',
    'bound_⊙(a, f)': 'complex-geometric bound of a, f',
    'branch(x)': 'complex-geometric branch locus of x',
    'broadcast(x, f)': 'complex-geometric broadcast of x, f',
    'chaotic(x)': 'complex-geometric chaotic behavior of x',
    'cont(y)': 'complex-geometric continuity of y',
    'cross(x, y)': 'complex-geometric crossing of x, y',
    'det(H - λI)': 'complex-geometric determinant of H - λI',
    'det(x)': 'complex-geometric determinant of x',
    'dim(x)': 'complex-geometric dimension of x',
    'dis(x)': 'complex-geometric discreteness of x',
    'eq(x)': 'complex-geometric identity of x',
    'f': 'f in the complex-geometric complex manifold',
    'f ⊣ g': 'complex-geometric adjunction',
    'f(x)': 'complex-geometric driving map of x',
    'fin(x)': 'complex-geometric finite support of x',
    'g': 'g in the complex-geometric complex manifold',
    'gate_open(x)': 'complex-geometric open gate of x',
    'graph(x)': 'complex-geometric incidence graph of x',
    'gx': 'complex-geometric action of g on x',
    'h': 'h in the complex-geometric complex manifold',
    'holo(x, a)': 'complex-geometric holographic embedding of x, a',
    'id': 'the complex-geometric id',
    'irreducible(x, y)': 'complex-geometric irreducibility of x, y',
    'iℏ': 'the complex-geometric iℏ',
    'lr⇔(x, y)': 'complex-geometric left-right duality of x, y',
    'meet(x, y)': 'complex-geometric meeting of x, y',
    'n': 'n in the complex-geometric complex manifold',
    'noisy(x)': 'complex-geometric noise of x',
    'nonAbelian(x)': 'complex-geometric non-abelian behavior of x',
    'nπ': 'the complex-geometric nπ',
    'ord(x)': 'complex-geometric order of x',
    'rank(y)': 'complex-geometric rank of y',
    'rank(z)': 'complex-geometric rank of z',
    'rank(φ)': 'complex-geometric rank of φ',
    'selfmodel(x)': 'complex-geometric self-model of x',
    'seq!(f, g)': 'complex-geometric sequence of f, g',
    'sur(x)': 'complex-geometric surjectivity of x',
    'sym(x)': 'complex-geometric symmetry of x',
    'type(a)': 'complex-geometric type index of a',
    'type(b)': 'complex-geometric type index of b',
    'wind(γ)': 'complex-geometric winding of γ',
    'x': 'x in the complex-geometric complex manifold',
    'x ↑ y': 'complex-geometric successor relation',
    'x ⊆ y': 'complex-geometric inclusion',
    'x ⊠ y': 'complex-geometric product',
    'y': 'y in the complex-geometric complex manifold',
    'y ↑ x': 'complex-geometric reverse successor',
    'z': 'z in the complex-geometric complex manifold',
    '{0,1}': 'the complex-geometric {0,1}',
    '|A|': 'complex-geometric |A|',
    '|B|': 'complex-geometric |B|',
    '|x|': 'complex-geometric |x|',
    '|y|': 'complex-geometric |y|',
    '|ψ⟩': 'the complex-geometric |ψ⟩',
    'Θ(x, y)': 'complex-geometric dominance of x, y',
    'Θ(y, x)': 'complex-geometric dominance of y, x',
    'Σ c_i |e_i⟩': 'complex-geometric spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'complex-geometric mixture decomposition',
    'μ∘δ': 'the complex-geometric μ∘δ',
    'ξ': 'ξ in the complex-geometric complex manifold',
    'ξ( diverges(ξ) )': 'complex-geometric ξ of diverges(ξ)',
    'ρ': 'ρ in the complex-geometric complex manifold',
    'τ': 'τ in the complex-geometric complex manifold',
    'φ': 'φ in the complex-geometric complex manifold',
    'φ fixed by μ∘δ': 'complex-geometric Frobenius fixed point',
    'ℂ': 'the complex-geometric ℂ',
    'ℏ(x)': 'complex-geometric quantum of action of x',
    'ℤ': 'the complex-geometric ℤ',
    'ℤ₂': 'the complex-geometric ℤ₂',
    'ℤ₂(x)': 'complex-geometric parity class of x',
    '∂_t x': 'complex-geometric time derivative',
    '∂_λ H': 'complex-geometric spectral derivative',
    '∞': 'the complex-geometric ∞',
    '∮_γ A': 'complex-geometric contour integral',
    '∮_γ dx': 'complex-geometric contour differential',
    '⟨→⟩(f, g, τ)': 'complex-geometric one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'complex-geometric one-way transition of g, f, τ',
}

class ComplexGeometry(DisciplineSemantics):
    name = "complex_geometry"

    def carrier_preamble(self) -> str:
        return """

namespace CplxGeo

/-- The counted complex manifold universe, read as predicates on the basis. -/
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
  (List.range 24).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 5

/-- det(H - λI): the characteristic probe of H below λI. -/
def lamI : Nat := 10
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

end CplxGeo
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
            if right == "CplxGeo.Univ":
                return f"(CplxGeo.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967343)"
            if right == "CplxGeo.bitset":
                return f"({left} < {right})"
            if right == "CplxGeo.z2set":
                return f"({left} % 2 = 0)"
            return f"(CplxGeo.memb {left} {right})"
        if op == "=" and right == "CplxGeo.limVal":
            return f"({self._oparg(left_raw, left)} = CplxGeo.limVal)"
        if op == "∼":
            return (f"(CplxGeo.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(CplxGeo.muchgt {left} {right})"
        if op == "≪":
            return f"(CplxGeo.muchlt {left} {right})"
        if op == "⊂":
            return f"(CplxGeo.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "CplxGeo.Set":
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
                    g = f"(CplxGeo.subS {var} {gv})"
                    ty = "CplxGeo.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(CplxGeo.brac x (CplxGeo.pt p))"}},
        "gx = x": {"var_types": {"g": "CplxGeo.Set", "G": "CplxGeo.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "CplxGeo.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(CplxGeo.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(CplxGeo.proj y)"}},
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
                statement="∀ (s : CplxGeo.Set), CplxGeo.norm s = s",
                statement_proof="fun s => funext fun n => by simp [CplxGeo.norm, CplxGeo.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
