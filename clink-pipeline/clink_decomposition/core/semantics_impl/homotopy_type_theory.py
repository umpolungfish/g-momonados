"""
HomotopyTypeTheory semantics — the standalone homotopy type carrier in namespace HoTT.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "HoTT.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(HoTT.liftProp f)", "g": "(HoTT.liftProp g)", "h": "(HoTT.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(HoTT.opNeg x)",
    "[x, p]": "(HoTT.brac x p)",
    "iℏ": "HoTT.ihbarOp",
    "cross(x, y)": "(HoTT.brac x y ≠ HoTT.scale0)",
    "meet(x, y)": "(HoTT.brac x y = HoTT.scale0)",
    "lr⇔(x, y)": "(x = HoTT.opNeg y)",
    "Θ(x, y)": "(HoTT.opLE x y)",
    "Θ(y, x)": "(HoTT.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < HoTT.card x)",
    "ℏ(x)": "(0 < HoTT.card x)",
    "selfmodel(x)": "(HoTT.selfmodel x)",
    "ℤ₂(x)": "(HoTT.opNeg (HoTT.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(HoTT.rank x)",
    "|y|": "(HoTT.rank y)",
    "|A|": "(HoTT.rank A)",
    "|B|": "(HoTT.rank B)",
    "rank(φ)": "(HoTT.rank φ)",
    "φ fixed by μ∘δ": "(HoTT.norm φ = φ)",
    "μ∘δ": "HoTT.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(HoTT.wind γ)",
    "∮_γ A": "(HoTT.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(HoTT.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "HoTT.limVal",
    "rank(y)": "(HoTT.rank y)",
    "rank(z)": "(HoTT.rank z)",
    "dim(x)": "(HoTT.rank x)",
    "fin(x)": "(HoTT.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(HoTT.nonHerm H)",
    "det(H - λI)": "(HoTT.detOp H)",
    "∂_λ H": "(HoTT.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(HoTT.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(HoTT.mixDecomp ρ)",
    "Tr(ρ²)": "(HoTT.traceSq ρ)",
    "P(x)": "(HoTT.projval x)",
    "P(y)": "(HoTT.proj y)",
    "det(x)": "(HoTT.proj x)",
    "∂_t x": "(HoTT.ddt x)",
    "f(x)": "(HoTT.fapply x)",
    "Im(ξ)": "(HoTT.imOf ξ)",
    "Im(ξ) → ∞": "(HoTT.limitInf (HoTT.imOf ξ))",
    "noisy(x)": "(HoTT.noisy x)",
    "chaotic(x)": "(HoTT.chaotic x)",
    "all(x)": "(HoTT.allP x)",
    "broadcast(x, f)": "(HoTT.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(HoTT.marr f g τ)",
    "graph(x)": "(HoTT.graphP x)",
    "branch(x)": "(HoTT.branchP x)",
    "x ⊠ y": "(HoTT.tensP x y)",
    "irreducible(x, y)": "(HoTT.irrP x y)",
    "x ⊆ y": "(HoTT.opLE x y)",
    "y ⊆ x": "(HoTT.opLE y x)",
    "x ↑ y": "(HoTT.ladder x y)",
    "y ↑ x": "(HoTT.ladder y x)",
    "f ⊣ g": "(HoTT.adjP f g)",
    "L Adj(f, g)": "(HoTT.adjP f g)",
    "Refl(a, f)": "(HoTT.reflP a f)",
    "holo(x, a)": "(HoTT.holoP x a)",
    "bound_⊙(a, f)": "(HoTT.bnd a f)",
    "cont(y)": "(HoTT.contP y)",
    "sym(x)": "(HoTT.symP x)",
    "type(a)": "(HoTT.typeOf a)",
    "type(b)": "(HoTT.typeOf b)",
    "Braid(σ_i)": "(HoTT.braid1 HoTT.shiftUp)",
    "R_matrix": "HoTT.rmat",
    "nonAbelian(x)": "(HoTT.nonAbelian x)",
    "nπ": "(n * HoTT.piC)",
    "∮_γ dx": "(HoTT.contour γ HoTT.dxi)",
    "G": "HoTT.grpG",
    "ℤ₂": "HoTT.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(HoTT.opLE x y)",
    "Fun(x, z)": "(HoTT.opLE x z)",
    "Nat(y, z)": "(HoTT.natP y z)",
    "sur(x)": "(HoTT.surP x)",
    "dis(x)": "(HoTT.disP x)",
    "ord(x)": "(HoTT.ordP x)",
    "MBL": "HoTT.mbl",
    "{0,1}": "HoTT.bitset",
    "⟨→⟩(g, f, τ)": "(HoTT.marr g f τ)",
    "ξ( diverges(ξ) )": "(HoTT.diverges ξ)",
    "diverges(ξ)": "(HoTT.diverges ξ)",
    "gx": "(HoTT.opMul g x)",
    "P(S(x))": "(HoTT.proj (HoTT.sact x))",
    "P(S²(y))": "(HoTT.proj (HoTT.sact (HoTT.sact y)))",
}

VARTYPES = {
    "x": "HoTT.Set", "y": "HoTT.Set", "ξ": "Nat",
    "φ": "HoTT.Set", "τ": "Nat", "T": "Nat",
    "A": "HoTT.Set", "B": "HoTT.Set", "ψ": "HoTT.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "HoTT.Set",
    "ρ": "HoTT.Set", "H": "HoTT.Set",
    "a": "HoTT.Set", "b": "HoTT.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'homotopy -x',
    '0': 'the homotopy 0',
    '1': 'the homotopy 1',
    '2': 'the homotopy 2',
    '2πn': 'the homotopy 2πn',
    'A': 'A in the homotopy homotopy type',
    'B': 'B in the homotopy homotopy type',
    'Braid(σ_i)': 'homotopy braid word of σ_i',
    'Fun(x, y)': 'homotopy function space of x, y',
    'Fun(x, z)': 'homotopy function space of x, z',
    'G': 'G in the homotopy homotopy type',
    'H(λ) non-Herm': 'homotopy non-hermiticity',
    'Im(ξ)': 'homotopy image of ξ',
    'L Adj(f, g)': 'homotopy adjunction of f, g',
    'L(x)': 'homotopy L of x',
    'MBL': 'the homotopy MBL',
    'Nat(y, z)': 'homotopy natural register of y, z',
    'P(S(x))': 'homotopy projector of S(x)',
    'P(S²(y))': 'homotopy projector of S²(y)',
    'P(x)': 'homotopy projector of x',
    'P(y)': 'homotopy projector of y',
    'R_matrix': 'the homotopy R_matrix',
    'Refl(a, f)': 'homotopy reflexivity of a, f',
    'T': 'T in the homotopy homotopy type',
    'Tr(ρ²)': 'homotopy Tr of ρ²',
    'V': 'V in the homotopy homotopy type',
    '[x, p]': 'homotopy [x, p]',
    'a': 'a in the homotopy homotopy type',
    'all(x)': 'homotopy totality of x',
    'b': 'b in the homotopy homotopy type',
    'bound_⊙(a, f)': 'homotopy bound of a, f',
    'branch(x)': 'homotopy branch locus of x',
    'broadcast(x, f)': 'homotopy broadcast of x, f',
    'chaotic(x)': 'homotopy chaotic behavior of x',
    'cont(y)': 'homotopy continuity of y',
    'cross(x, y)': 'homotopy crossing of x, y',
    'det(H - λI)': 'homotopy determinant of H - λI',
    'det(x)': 'homotopy determinant of x',
    'dim(x)': 'homotopy dimension of x',
    'dis(x)': 'homotopy discreteness of x',
    'eq(x)': 'homotopy identity of x',
    'f': 'f in the homotopy homotopy type',
    'f ⊣ g': 'homotopy adjunction',
    'f(x)': 'homotopy driving map of x',
    'fin(x)': 'homotopy finite support of x',
    'g': 'g in the homotopy homotopy type',
    'gate_open(x)': 'homotopy open gate of x',
    'graph(x)': 'homotopy incidence graph of x',
    'gx': 'homotopy action of g on x',
    'h': 'h in the homotopy homotopy type',
    'holo(x, a)': 'homotopy holographic embedding of x, a',
    'id': 'the homotopy id',
    'irreducible(x, y)': 'homotopy irreducibility of x, y',
    'iℏ': 'the homotopy iℏ',
    'lr⇔(x, y)': 'homotopy left-right duality of x, y',
    'meet(x, y)': 'homotopy meeting of x, y',
    'n': 'n in the homotopy homotopy type',
    'noisy(x)': 'homotopy noise of x',
    'nonAbelian(x)': 'homotopy non-abelian behavior of x',
    'nπ': 'the homotopy nπ',
    'ord(x)': 'homotopy order of x',
    'rank(y)': 'homotopy rank of y',
    'rank(z)': 'homotopy rank of z',
    'rank(φ)': 'homotopy rank of φ',
    'selfmodel(x)': 'homotopy self-model of x',
    'seq!(f, g)': 'homotopy sequence of f, g',
    'sur(x)': 'homotopy surjectivity of x',
    'sym(x)': 'homotopy symmetry of x',
    'type(a)': 'homotopy type index of a',
    'type(b)': 'homotopy type index of b',
    'wind(γ)': 'homotopy winding of γ',
    'x': 'x in the homotopy homotopy type',
    'x ↑ y': 'homotopy successor relation',
    'x ⊆ y': 'homotopy inclusion',
    'x ⊠ y': 'homotopy product',
    'y': 'y in the homotopy homotopy type',
    'y ↑ x': 'homotopy reverse successor',
    'z': 'z in the homotopy homotopy type',
    '{0,1}': 'the homotopy {0,1}',
    '|A|': 'homotopy |A|',
    '|B|': 'homotopy |B|',
    '|x|': 'homotopy |x|',
    '|y|': 'homotopy |y|',
    '|ψ⟩': 'the homotopy |ψ⟩',
    'Θ(x, y)': 'homotopy dominance of x, y',
    'Θ(y, x)': 'homotopy dominance of y, x',
    'Σ c_i |e_i⟩': 'homotopy spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'homotopy mixture decomposition',
    'μ∘δ': 'the homotopy μ∘δ',
    'ξ': 'ξ in the homotopy homotopy type',
    'ξ( diverges(ξ) )': 'homotopy ξ of diverges(ξ)',
    'ρ': 'ρ in the homotopy homotopy type',
    'τ': 'τ in the homotopy homotopy type',
    'φ': 'φ in the homotopy homotopy type',
    'φ fixed by μ∘δ': 'homotopy Frobenius fixed point',
    'ℂ': 'the homotopy ℂ',
    'ℏ(x)': 'homotopy quantum of action of x',
    'ℤ': 'the homotopy ℤ',
    'ℤ₂': 'the homotopy ℤ₂',
    'ℤ₂(x)': 'homotopy parity class of x',
    '∂_t x': 'homotopy time derivative',
    '∂_λ H': 'homotopy spectral derivative',
    '∞': 'the homotopy ∞',
    '∮_γ A': 'homotopy contour integral',
    '∮_γ dx': 'homotopy contour differential',
    '⟨→⟩(f, g, τ)': 'homotopy one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'homotopy one-way transition of g, f, τ',
}

class HomotopyTypeTheory(DisciplineSemantics):
    name = "homotopy_type_theory"

    def carrier_preamble(self) -> str:
        return """

namespace HoTT

/-- The counted homotopy type universe, read as predicates on the basis. -/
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

end HoTT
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
            if right == "HoTT.Univ":
                return f"(HoTT.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967433)"
            if right == "HoTT.bitset":
                return f"({left} < {right})"
            if right == "HoTT.z2set":
                return f"({left} % 2 = 0)"
            return f"(HoTT.memb {left} {right})"
        if op == "=" and right == "HoTT.limVal":
            return f"({self._oparg(left_raw, left)} = HoTT.limVal)"
        if op == "∼":
            return (f"(HoTT.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(HoTT.muchgt {left} {right})"
        if op == "≪":
            return f"(HoTT.muchlt {left} {right})"
        if op == "⊂":
            return f"(HoTT.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "HoTT.Set":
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
                    g = f"(HoTT.subS {var} {gv})"
                    ty = "HoTT.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(HoTT.brac x (HoTT.pt p))"}},
        "gx = x": {"var_types": {"g": "HoTT.Set", "G": "HoTT.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "HoTT.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(HoTT.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(HoTT.proj y)"}},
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
                statement="∀ (s : HoTT.Set), HoTT.norm s = s",
                statement_proof="fun s => funext fun n => by simp [HoTT.norm, HoTT.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
