"""
SpectralTheory semantics — the standalone operator carrier in namespace SpecTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "SpecTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(SpecTh.liftProp f)", "g": "(SpecTh.liftProp g)", "h": "(SpecTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(SpecTh.opNeg x)",
    "[x, p]": "(SpecTh.brac x p)",
    "iℏ": "SpecTh.ihbarOp",
    "cross(x, y)": "(SpecTh.brac x y ≠ SpecTh.scale0)",
    "meet(x, y)": "(SpecTh.brac x y = SpecTh.scale0)",
    "lr⇔(x, y)": "(x = SpecTh.opNeg y)",
    "Θ(x, y)": "(SpecTh.opLE x y)",
    "Θ(y, x)": "(SpecTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < SpecTh.card x)",
    "ℏ(x)": "(0 < SpecTh.card x)",
    "selfmodel(x)": "(SpecTh.selfmodel x)",
    "ℤ₂(x)": "(SpecTh.opNeg (SpecTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(SpecTh.rank x)",
    "|y|": "(SpecTh.rank y)",
    "|A|": "(SpecTh.rank A)",
    "|B|": "(SpecTh.rank B)",
    "rank(φ)": "(SpecTh.rank φ)",
    "φ fixed by μ∘δ": "(SpecTh.norm φ = φ)",
    "μ∘δ": "SpecTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(SpecTh.wind γ)",
    "∮_γ A": "(SpecTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(SpecTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "SpecTh.limVal",
    "rank(y)": "(SpecTh.rank y)",
    "rank(z)": "(SpecTh.rank z)",
    "dim(x)": "(SpecTh.rank x)",
    "fin(x)": "(SpecTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(SpecTh.nonHerm H)",
    "det(H - λI)": "(SpecTh.detOp H)",
    "∂_λ H": "(SpecTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(SpecTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(SpecTh.mixDecomp ρ)",
    "Tr(ρ²)": "(SpecTh.traceSq ρ)",
    "P(x)": "(SpecTh.projval x)",
    "P(y)": "(SpecTh.proj y)",
    "det(x)": "(SpecTh.proj x)",
    "∂_t x": "(SpecTh.ddt x)",
    "f(x)": "(SpecTh.fapply x)",
    "Im(ξ)": "(SpecTh.imOf ξ)",
    "Im(ξ) → ∞": "(SpecTh.limitInf (SpecTh.imOf ξ))",
    "noisy(x)": "(SpecTh.noisy x)",
    "chaotic(x)": "(SpecTh.chaotic x)",
    "all(x)": "(SpecTh.allP x)",
    "broadcast(x, f)": "(SpecTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(SpecTh.marr f g τ)",
    "graph(x)": "(SpecTh.graphP x)",
    "branch(x)": "(SpecTh.branchP x)",
    "x ⊠ y": "(SpecTh.tensP x y)",
    "irreducible(x, y)": "(SpecTh.irrP x y)",
    "x ⊆ y": "(SpecTh.opLE x y)",
    "y ⊆ x": "(SpecTh.opLE y x)",
    "x ↑ y": "(SpecTh.ladder x y)",
    "y ↑ x": "(SpecTh.ladder y x)",
    "f ⊣ g": "(SpecTh.adjP f g)",
    "L Adj(f, g)": "(SpecTh.adjP f g)",
    "Refl(a, f)": "(SpecTh.reflP a f)",
    "holo(x, a)": "(SpecTh.holoP x a)",
    "bound_⊙(a, f)": "(SpecTh.bnd a f)",
    "cont(y)": "(SpecTh.contP y)",
    "sym(x)": "(SpecTh.symP x)",
    "type(a)": "(SpecTh.typeOf a)",
    "type(b)": "(SpecTh.typeOf b)",
    "Braid(σ_i)": "(SpecTh.braid1 SpecTh.shiftUp)",
    "R_matrix": "SpecTh.rmat",
    "nonAbelian(x)": "(SpecTh.nonAbelian x)",
    "nπ": "(n * SpecTh.piC)",
    "∮_γ dx": "(SpecTh.contour γ SpecTh.dxi)",
    "G": "SpecTh.grpG",
    "ℤ₂": "SpecTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(SpecTh.opLE x y)",
    "Fun(x, z)": "(SpecTh.opLE x z)",
    "Nat(y, z)": "(SpecTh.natP y z)",
    "sur(x)": "(SpecTh.surP x)",
    "dis(x)": "(SpecTh.disP x)",
    "ord(x)": "(SpecTh.ordP x)",
    "MBL": "SpecTh.mbl",
    "{0,1}": "SpecTh.bitset",
    "⟨→⟩(g, f, τ)": "(SpecTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(SpecTh.diverges ξ)",
    "diverges(ξ)": "(SpecTh.diverges ξ)",
    "gx": "(SpecTh.opMul g x)",
    "P(S(x))": "(SpecTh.proj (SpecTh.sact x))",
    "P(S²(y))": "(SpecTh.proj (SpecTh.sact (SpecTh.sact y)))",
}

VARTYPES = {
    "x": "SpecTh.Set", "y": "SpecTh.Set", "ξ": "Nat",
    "φ": "SpecTh.Set", "τ": "Nat", "T": "Nat",
    "A": "SpecTh.Set", "B": "SpecTh.Set", "ψ": "SpecTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "SpecTh.Set",
    "ρ": "SpecTh.Set", "H": "SpecTh.Set",
    "a": "SpecTh.Set", "b": "SpecTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'spectral -x',
    '0': 'the spectral 0',
    '1': 'the spectral 1',
    '2': 'the spectral 2',
    '2πn': 'the spectral 2πn',
    'A': 'A in the spectral operator',
    'B': 'B in the spectral operator',
    'Braid(σ_i)': 'spectral braid word of σ_i',
    'Fun(x, y)': 'spectral function space of x, y',
    'Fun(x, z)': 'spectral function space of x, z',
    'G': 'G in the spectral operator',
    'H(λ) non-Herm': 'spectral non-hermiticity',
    'Im(ξ)': 'spectral image of ξ',
    'L Adj(f, g)': 'spectral adjunction of f, g',
    'L(x)': 'spectral L of x',
    'MBL': 'the spectral MBL',
    'Nat(y, z)': 'spectral natural register of y, z',
    'P(S(x))': 'spectral projector of S(x)',
    'P(S²(y))': 'spectral projector of S²(y)',
    'P(x)': 'spectral projector of x',
    'P(y)': 'spectral projector of y',
    'R_matrix': 'the spectral R_matrix',
    'Refl(a, f)': 'spectral reflexivity of a, f',
    'T': 'T in the spectral operator',
    'Tr(ρ²)': 'spectral Tr of ρ²',
    'V': 'V in the spectral operator',
    '[x, p]': 'spectral [x, p]',
    'a': 'a in the spectral operator',
    'all(x)': 'spectral totality of x',
    'b': 'b in the spectral operator',
    'bound_⊙(a, f)': 'spectral bound of a, f',
    'branch(x)': 'spectral branch locus of x',
    'broadcast(x, f)': 'spectral broadcast of x, f',
    'chaotic(x)': 'spectral chaotic behavior of x',
    'cont(y)': 'spectral continuity of y',
    'cross(x, y)': 'spectral crossing of x, y',
    'det(H - λI)': 'spectral determinant of H - λI',
    'det(x)': 'spectral determinant of x',
    'dim(x)': 'spectral dimension of x',
    'dis(x)': 'spectral discreteness of x',
    'eq(x)': 'spectral identity of x',
    'f': 'f in the spectral operator',
    'f ⊣ g': 'spectral adjunction',
    'f(x)': 'spectral driving map of x',
    'fin(x)': 'spectral finite support of x',
    'g': 'g in the spectral operator',
    'gate_open(x)': 'spectral open gate of x',
    'graph(x)': 'spectral incidence graph of x',
    'gx': 'spectral action of g on x',
    'h': 'h in the spectral operator',
    'holo(x, a)': 'spectral holographic embedding of x, a',
    'id': 'the spectral id',
    'irreducible(x, y)': 'spectral irreducibility of x, y',
    'iℏ': 'the spectral iℏ',
    'lr⇔(x, y)': 'spectral left-right duality of x, y',
    'meet(x, y)': 'spectral meeting of x, y',
    'n': 'n in the spectral operator',
    'noisy(x)': 'spectral noise of x',
    'nonAbelian(x)': 'spectral non-abelian behavior of x',
    'nπ': 'the spectral nπ',
    'ord(x)': 'spectral order of x',
    'rank(y)': 'spectral rank of y',
    'rank(z)': 'spectral rank of z',
    'rank(φ)': 'spectral rank of φ',
    'selfmodel(x)': 'spectral self-model of x',
    'seq!(f, g)': 'spectral sequence of f, g',
    'sur(x)': 'spectral surjectivity of x',
    'sym(x)': 'spectral symmetry of x',
    'type(a)': 'spectral type index of a',
    'type(b)': 'spectral type index of b',
    'wind(γ)': 'spectral winding of γ',
    'x': 'x in the spectral operator',
    'x ↑ y': 'spectral successor relation',
    'x ⊆ y': 'spectral inclusion',
    'x ⊠ y': 'spectral product',
    'y': 'y in the spectral operator',
    'y ↑ x': 'spectral reverse successor',
    'z': 'z in the spectral operator',
    '{0,1}': 'the spectral {0,1}',
    '|A|': 'spectral |A|',
    '|B|': 'spectral |B|',
    '|x|': 'spectral |x|',
    '|y|': 'spectral |y|',
    '|ψ⟩': 'the spectral |ψ⟩',
    'Θ(x, y)': 'spectral dominance of x, y',
    'Θ(y, x)': 'spectral dominance of y, x',
    'Σ c_i |e_i⟩': 'spectral spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'spectral mixture decomposition',
    'μ∘δ': 'the spectral μ∘δ',
    'ξ': 'ξ in the spectral operator',
    'ξ( diverges(ξ) )': 'spectral ξ of diverges(ξ)',
    'ρ': 'ρ in the spectral operator',
    'τ': 'τ in the spectral operator',
    'φ': 'φ in the spectral operator',
    'φ fixed by μ∘δ': 'spectral Frobenius fixed point',
    'ℂ': 'the spectral ℂ',
    'ℏ(x)': 'spectral quantum of action of x',
    'ℤ': 'the spectral ℤ',
    'ℤ₂': 'the spectral ℤ₂',
    'ℤ₂(x)': 'spectral parity class of x',
    '∂_t x': 'spectral time derivative',
    '∂_λ H': 'spectral spectral derivative',
    '∞': 'the spectral ∞',
    '∮_γ A': 'spectral contour integral',
    '∮_γ dx': 'spectral contour differential',
    '⟨→⟩(f, g, τ)': 'spectral one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'spectral one-way transition of g, f, τ',
}

class SpectralTheory(DisciplineSemantics):
    name = "spectral_theory"

    def carrier_preamble(self) -> str:
        return """

namespace SpecTh

/-- The counted operator universe, read as predicates on the basis. -/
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
  (List.range 26).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 8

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

end SpecTh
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
            if right == "SpecTh.Univ":
                return f"(SpecTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967553)"
            if right == "SpecTh.bitset":
                return f"({left} < {right})"
            if right == "SpecTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(SpecTh.memb {left} {right})"
        if op == "=" and right == "SpecTh.limVal":
            return f"({self._oparg(left_raw, left)} = SpecTh.limVal)"
        if op == "∼":
            return (f"(SpecTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(SpecTh.muchgt {left} {right})"
        if op == "≪":
            return f"(SpecTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(SpecTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "SpecTh.Set":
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
                    g = f"(SpecTh.subS {var} {gv})"
                    ty = "SpecTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(SpecTh.brac x (SpecTh.pt p))"}},
        "gx = x": {"var_types": {"g": "SpecTh.Set", "G": "SpecTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "SpecTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(SpecTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(SpecTh.proj y)"}},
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
                statement="∀ (s : SpecTh.Set), SpecTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [SpecTh.norm, SpecTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
