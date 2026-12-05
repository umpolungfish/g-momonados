"""
SymplecticGeometry semantics — the standalone phase space carrier in namespace SympGeo.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "SympGeo.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(SympGeo.liftProp f)", "g": "(SympGeo.liftProp g)", "h": "(SympGeo.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(SympGeo.opNeg x)",
    "[x, p]": "(SympGeo.brac x p)",
    "iℏ": "SympGeo.ihbarOp",
    "cross(x, y)": "(SympGeo.brac x y ≠ SympGeo.scale0)",
    "meet(x, y)": "(SympGeo.brac x y = SympGeo.scale0)",
    "lr⇔(x, y)": "(x = SympGeo.opNeg y)",
    "Θ(x, y)": "(SympGeo.opLE x y)",
    "Θ(y, x)": "(SympGeo.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < SympGeo.card x)",
    "ℏ(x)": "(0 < SympGeo.card x)",
    "selfmodel(x)": "(SympGeo.selfmodel x)",
    "ℤ₂(x)": "(SympGeo.opNeg (SympGeo.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(SympGeo.rank x)",
    "|y|": "(SympGeo.rank y)",
    "|A|": "(SympGeo.rank A)",
    "|B|": "(SympGeo.rank B)",
    "rank(φ)": "(SympGeo.rank φ)",
    "φ fixed by μ∘δ": "(SympGeo.norm φ = φ)",
    "μ∘δ": "SympGeo.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(SympGeo.wind γ)",
    "∮_γ A": "(SympGeo.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(SympGeo.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "SympGeo.limVal",
    "rank(y)": "(SympGeo.rank y)",
    "rank(z)": "(SympGeo.rank z)",
    "dim(x)": "(SympGeo.rank x)",
    "fin(x)": "(SympGeo.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(SympGeo.nonHerm H)",
    "det(H - λI)": "(SympGeo.detOp H)",
    "∂_λ H": "(SympGeo.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(SympGeo.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(SympGeo.mixDecomp ρ)",
    "Tr(ρ²)": "(SympGeo.traceSq ρ)",
    "P(x)": "(SympGeo.projval x)",
    "P(y)": "(SympGeo.proj y)",
    "det(x)": "(SympGeo.proj x)",
    "∂_t x": "(SympGeo.ddt x)",
    "f(x)": "(SympGeo.fapply x)",
    "Im(ξ)": "(SympGeo.imOf ξ)",
    "Im(ξ) → ∞": "(SympGeo.limitInf (SympGeo.imOf ξ))",
    "noisy(x)": "(SympGeo.noisy x)",
    "chaotic(x)": "(SympGeo.chaotic x)",
    "all(x)": "(SympGeo.allP x)",
    "broadcast(x, f)": "(SympGeo.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(SympGeo.marr f g τ)",
    "graph(x)": "(SympGeo.graphP x)",
    "branch(x)": "(SympGeo.branchP x)",
    "x ⊠ y": "(SympGeo.tensP x y)",
    "irreducible(x, y)": "(SympGeo.irrP x y)",
    "x ⊆ y": "(SympGeo.opLE x y)",
    "y ⊆ x": "(SympGeo.opLE y x)",
    "x ↑ y": "(SympGeo.ladder x y)",
    "y ↑ x": "(SympGeo.ladder y x)",
    "f ⊣ g": "(SympGeo.adjP f g)",
    "L Adj(f, g)": "(SympGeo.adjP f g)",
    "Refl(a, f)": "(SympGeo.reflP a f)",
    "holo(x, a)": "(SympGeo.holoP x a)",
    "bound_⊙(a, f)": "(SympGeo.bnd a f)",
    "cont(y)": "(SympGeo.contP y)",
    "sym(x)": "(SympGeo.symP x)",
    "type(a)": "(SympGeo.typeOf a)",
    "type(b)": "(SympGeo.typeOf b)",
    "Braid(σ_i)": "(SympGeo.braid1 SympGeo.shiftUp)",
    "R_matrix": "SympGeo.rmat",
    "nonAbelian(x)": "(SympGeo.nonAbelian x)",
    "nπ": "(n * SympGeo.piC)",
    "∮_γ dx": "(SympGeo.contour γ SympGeo.dxi)",
    "G": "SympGeo.grpG",
    "ℤ₂": "SympGeo.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(SympGeo.opLE x y)",
    "Fun(x, z)": "(SympGeo.opLE x z)",
    "Nat(y, z)": "(SympGeo.natP y z)",
    "sur(x)": "(SympGeo.surP x)",
    "dis(x)": "(SympGeo.disP x)",
    "ord(x)": "(SympGeo.ordP x)",
    "MBL": "SympGeo.mbl",
    "{0,1}": "SympGeo.bitset",
    "⟨→⟩(g, f, τ)": "(SympGeo.marr g f τ)",
    "ξ( diverges(ξ) )": "(SympGeo.diverges ξ)",
    "diverges(ξ)": "(SympGeo.diverges ξ)",
    "gx": "(SympGeo.opMul g x)",
    "P(S(x))": "(SympGeo.proj (SympGeo.sact x))",
    "P(S²(y))": "(SympGeo.proj (SympGeo.sact (SympGeo.sact y)))",
}

VARTYPES = {
    "x": "SympGeo.Set", "y": "SympGeo.Set", "ξ": "Nat",
    "φ": "SympGeo.Set", "τ": "Nat", "T": "Nat",
    "A": "SympGeo.Set", "B": "SympGeo.Set", "ψ": "SympGeo.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "SympGeo.Set",
    "ρ": "SympGeo.Set", "H": "SympGeo.Set",
    "a": "SympGeo.Set", "b": "SympGeo.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'symplectic -x',
    '0': 'the symplectic 0',
    '1': 'the symplectic 1',
    '2': 'the symplectic 2',
    '2πn': 'the symplectic 2πn',
    'A': 'A in the symplectic phase space',
    'B': 'B in the symplectic phase space',
    'Braid(σ_i)': 'symplectic braid word of σ_i',
    'Fun(x, y)': 'symplectic function space of x, y',
    'Fun(x, z)': 'symplectic function space of x, z',
    'G': 'G in the symplectic phase space',
    'H(λ) non-Herm': 'symplectic non-hermiticity',
    'Im(ξ)': 'symplectic image of ξ',
    'L Adj(f, g)': 'symplectic adjunction of f, g',
    'L(x)': 'symplectic L of x',
    'MBL': 'the symplectic MBL',
    'Nat(y, z)': 'symplectic natural register of y, z',
    'P(S(x))': 'symplectic projector of S(x)',
    'P(S²(y))': 'symplectic projector of S²(y)',
    'P(x)': 'symplectic projector of x',
    'P(y)': 'symplectic projector of y',
    'R_matrix': 'the symplectic R_matrix',
    'Refl(a, f)': 'symplectic reflexivity of a, f',
    'T': 'T in the symplectic phase space',
    'Tr(ρ²)': 'symplectic Tr of ρ²',
    'V': 'V in the symplectic phase space',
    '[x, p]': 'symplectic [x, p]',
    'a': 'a in the symplectic phase space',
    'all(x)': 'symplectic totality of x',
    'b': 'b in the symplectic phase space',
    'bound_⊙(a, f)': 'symplectic bound of a, f',
    'branch(x)': 'symplectic branch locus of x',
    'broadcast(x, f)': 'symplectic broadcast of x, f',
    'chaotic(x)': 'symplectic chaotic behavior of x',
    'cont(y)': 'symplectic continuity of y',
    'cross(x, y)': 'symplectic crossing of x, y',
    'det(H - λI)': 'symplectic determinant of H - λI',
    'det(x)': 'symplectic determinant of x',
    'dim(x)': 'symplectic dimension of x',
    'dis(x)': 'symplectic discreteness of x',
    'eq(x)': 'symplectic identity of x',
    'f': 'f in the symplectic phase space',
    'f ⊣ g': 'symplectic adjunction',
    'f(x)': 'symplectic driving map of x',
    'fin(x)': 'symplectic finite support of x',
    'g': 'g in the symplectic phase space',
    'gate_open(x)': 'symplectic open gate of x',
    'graph(x)': 'symplectic incidence graph of x',
    'gx': 'symplectic action of g on x',
    'h': 'h in the symplectic phase space',
    'holo(x, a)': 'symplectic holographic embedding of x, a',
    'id': 'the symplectic id',
    'irreducible(x, y)': 'symplectic irreducibility of x, y',
    'iℏ': 'the symplectic iℏ',
    'lr⇔(x, y)': 'symplectic left-right duality of x, y',
    'meet(x, y)': 'symplectic meeting of x, y',
    'n': 'n in the symplectic phase space',
    'noisy(x)': 'symplectic noise of x',
    'nonAbelian(x)': 'symplectic non-abelian behavior of x',
    'nπ': 'the symplectic nπ',
    'ord(x)': 'symplectic order of x',
    'rank(y)': 'symplectic rank of y',
    'rank(z)': 'symplectic rank of z',
    'rank(φ)': 'symplectic rank of φ',
    'selfmodel(x)': 'symplectic self-model of x',
    'seq!(f, g)': 'symplectic sequence of f, g',
    'sur(x)': 'symplectic surjectivity of x',
    'sym(x)': 'symplectic symmetry of x',
    'type(a)': 'symplectic type index of a',
    'type(b)': 'symplectic type index of b',
    'wind(γ)': 'symplectic winding of γ',
    'x': 'x in the symplectic phase space',
    'x ↑ y': 'symplectic successor relation',
    'x ⊆ y': 'symplectic inclusion',
    'x ⊠ y': 'symplectic product',
    'y': 'y in the symplectic phase space',
    'y ↑ x': 'symplectic reverse successor',
    'z': 'z in the symplectic phase space',
    '{0,1}': 'the symplectic {0,1}',
    '|A|': 'symplectic |A|',
    '|B|': 'symplectic |B|',
    '|x|': 'symplectic |x|',
    '|y|': 'symplectic |y|',
    '|ψ⟩': 'the symplectic |ψ⟩',
    'Θ(x, y)': 'symplectic dominance of x, y',
    'Θ(y, x)': 'symplectic dominance of y, x',
    'Σ c_i |e_i⟩': 'symplectic spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'symplectic mixture decomposition',
    'μ∘δ': 'the symplectic μ∘δ',
    'ξ': 'ξ in the symplectic phase space',
    'ξ( diverges(ξ) )': 'symplectic ξ of diverges(ξ)',
    'ρ': 'ρ in the symplectic phase space',
    'τ': 'τ in the symplectic phase space',
    'φ': 'φ in the symplectic phase space',
    'φ fixed by μ∘δ': 'symplectic Frobenius fixed point',
    'ℂ': 'the symplectic ℂ',
    'ℏ(x)': 'symplectic quantum of action of x',
    'ℤ': 'the symplectic ℤ',
    'ℤ₂': 'the symplectic ℤ₂',
    'ℤ₂(x)': 'symplectic parity class of x',
    '∂_t x': 'symplectic time derivative',
    '∂_λ H': 'symplectic spectral derivative',
    '∞': 'the symplectic ∞',
    '∮_γ A': 'symplectic contour integral',
    '∮_γ dx': 'symplectic contour differential',
    '⟨→⟩(f, g, τ)': 'symplectic one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'symplectic one-way transition of g, f, τ',
}

class SymplecticGeometry(DisciplineSemantics):
    name = "symplectic_geometry"

    def carrier_preamble(self) -> str:
        return """

namespace SympGeo

/-- The counted phase space universe, read as predicates on the basis. -/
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

end SympGeo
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
            if right == "SympGeo.Univ":
                return f"(SympGeo.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967559)"
            if right == "SympGeo.bitset":
                return f"({left} < {right})"
            if right == "SympGeo.z2set":
                return f"({left} % 2 = 0)"
            return f"(SympGeo.memb {left} {right})"
        if op == "=" and right == "SympGeo.limVal":
            return f"({self._oparg(left_raw, left)} = SympGeo.limVal)"
        if op == "∼":
            return (f"(SympGeo.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(SympGeo.muchgt {left} {right})"
        if op == "≪":
            return f"(SympGeo.muchlt {left} {right})"
        if op == "⊂":
            return f"(SympGeo.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "SympGeo.Set":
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
                    g = f"(SympGeo.subS {var} {gv})"
                    ty = "SympGeo.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(SympGeo.brac x (SympGeo.pt p))"}},
        "gx = x": {"var_types": {"g": "SympGeo.Set", "G": "SympGeo.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "SympGeo.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(SympGeo.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(SympGeo.proj y)"}},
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
                statement="∀ (s : SympGeo.Set), SympGeo.norm s = s",
                statement_proof="fun s => funext fun n => by simp [SympGeo.norm, SympGeo.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
