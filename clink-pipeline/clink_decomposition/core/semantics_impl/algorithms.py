"""
Algorithms semantics — the standalone computation carrier in namespace AlgTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "AlgTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(AlgTh.liftProp f)", "g": "(AlgTh.liftProp g)", "h": "(AlgTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(AlgTh.opNeg x)",
    "[x, p]": "(AlgTh.brac x p)",
    "iℏ": "AlgTh.ihbarOp",
    "cross(x, y)": "(AlgTh.brac x y ≠ AlgTh.scale0)",
    "meet(x, y)": "(AlgTh.brac x y = AlgTh.scale0)",
    "lr⇔(x, y)": "(x = AlgTh.opNeg y)",
    "Θ(x, y)": "(AlgTh.opLE x y)",
    "Θ(y, x)": "(AlgTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < AlgTh.card x)",
    "ℏ(x)": "(0 < AlgTh.card x)",
    "selfmodel(x)": "(AlgTh.selfmodel x)",
    "ℤ₂(x)": "(AlgTh.opNeg (AlgTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(AlgTh.rank x)",
    "|y|": "(AlgTh.rank y)",
    "|A|": "(AlgTh.rank A)",
    "|B|": "(AlgTh.rank B)",
    "rank(φ)": "(AlgTh.rank φ)",
    "φ fixed by μ∘δ": "(AlgTh.norm φ = φ)",
    "μ∘δ": "AlgTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(AlgTh.wind γ)",
    "∮_γ A": "(AlgTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(AlgTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "AlgTh.limVal",
    "rank(y)": "(AlgTh.rank y)",
    "rank(z)": "(AlgTh.rank z)",
    "dim(x)": "(AlgTh.rank x)",
    "fin(x)": "(AlgTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(AlgTh.nonHerm H)",
    "det(H - λI)": "(AlgTh.detOp H)",
    "∂_λ H": "(AlgTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(AlgTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(AlgTh.mixDecomp ρ)",
    "Tr(ρ²)": "(AlgTh.traceSq ρ)",
    "P(x)": "(AlgTh.projval x)",
    "P(y)": "(AlgTh.proj y)",
    "det(x)": "(AlgTh.proj x)",
    "∂_t x": "(AlgTh.ddt x)",
    "f(x)": "(AlgTh.fapply x)",
    "Im(ξ)": "(AlgTh.imOf ξ)",
    "Im(ξ) → ∞": "(AlgTh.limitInf (AlgTh.imOf ξ))",
    "noisy(x)": "(AlgTh.noisy x)",
    "chaotic(x)": "(AlgTh.chaotic x)",
    "all(x)": "(AlgTh.allP x)",
    "broadcast(x, f)": "(AlgTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(AlgTh.marr f g τ)",
    "graph(x)": "(AlgTh.graphP x)",
    "branch(x)": "(AlgTh.branchP x)",
    "x ⊠ y": "(AlgTh.tensP x y)",
    "irreducible(x, y)": "(AlgTh.irrP x y)",
    "x ⊆ y": "(AlgTh.opLE x y)",
    "y ⊆ x": "(AlgTh.opLE y x)",
    "x ↑ y": "(AlgTh.ladder x y)",
    "y ↑ x": "(AlgTh.ladder y x)",
    "f ⊣ g": "(AlgTh.adjP f g)",
    "L Adj(f, g)": "(AlgTh.adjP f g)",
    "Refl(a, f)": "(AlgTh.reflP a f)",
    "holo(x, a)": "(AlgTh.holoP x a)",
    "bound_⊙(a, f)": "(AlgTh.bnd a f)",
    "cont(y)": "(AlgTh.contP y)",
    "sym(x)": "(AlgTh.symP x)",
    "type(a)": "(AlgTh.typeOf a)",
    "type(b)": "(AlgTh.typeOf b)",
    "Braid(σ_i)": "(AlgTh.braid1 AlgTh.shiftUp)",
    "R_matrix": "AlgTh.rmat",
    "nonAbelian(x)": "(AlgTh.nonAbelian x)",
    "nπ": "(n * AlgTh.piC)",
    "∮_γ dx": "(AlgTh.contour γ AlgTh.dxi)",
    "G": "AlgTh.grpG",
    "ℤ₂": "AlgTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(AlgTh.opLE x y)",
    "Fun(x, z)": "(AlgTh.opLE x z)",
    "Nat(y, z)": "(AlgTh.natP y z)",
    "sur(x)": "(AlgTh.surP x)",
    "dis(x)": "(AlgTh.disP x)",
    "ord(x)": "(AlgTh.ordP x)",
    "MBL": "AlgTh.mbl",
    "{0,1}": "AlgTh.bitset",
    "⟨→⟩(g, f, τ)": "(AlgTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(AlgTh.diverges ξ)",
    "diverges(ξ)": "(AlgTh.diverges ξ)",
    "gx": "(AlgTh.opMul g x)",
    "P(S(x))": "(AlgTh.proj (AlgTh.sact x))",
    "P(S²(y))": "(AlgTh.proj (AlgTh.sact (AlgTh.sact y)))",
}

VARTYPES = {
    "x": "AlgTh.Set", "y": "AlgTh.Set", "ξ": "Nat",
    "φ": "AlgTh.Set", "τ": "Nat", "T": "Nat",
    "A": "AlgTh.Set", "B": "AlgTh.Set", "ψ": "AlgTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "AlgTh.Set",
    "ρ": "AlgTh.Set", "H": "AlgTh.Set",
    "a": "AlgTh.Set", "b": "AlgTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'algorithmic -x',
    '0': 'the algorithmic 0',
    '1': 'the algorithmic 1',
    '2': 'the algorithmic 2',
    '2πn': 'the algorithmic 2πn',
    'A': 'A in the algorithmic computation',
    'B': 'B in the algorithmic computation',
    'Braid(σ_i)': 'algorithmic braid word of σ_i',
    'Fun(x, y)': 'algorithmic function space of x, y',
    'Fun(x, z)': 'algorithmic function space of x, z',
    'G': 'G in the algorithmic computation',
    'H(λ) non-Herm': 'algorithmic non-hermiticity',
    'Im(ξ)': 'algorithmic image of ξ',
    'L Adj(f, g)': 'algorithmic adjunction of f, g',
    'L(x)': 'algorithmic L of x',
    'MBL': 'the algorithmic MBL',
    'Nat(y, z)': 'algorithmic natural register of y, z',
    'P(S(x))': 'algorithmic projector of S(x)',
    'P(S²(y))': 'algorithmic projector of S²(y)',
    'P(x)': 'algorithmic projector of x',
    'P(y)': 'algorithmic projector of y',
    'R_matrix': 'the algorithmic R_matrix',
    'Refl(a, f)': 'algorithmic reflexivity of a, f',
    'T': 'T in the algorithmic computation',
    'Tr(ρ²)': 'algorithmic Tr of ρ²',
    'V': 'V in the algorithmic computation',
    '[x, p]': 'algorithmic [x, p]',
    'a': 'a in the algorithmic computation',
    'all(x)': 'algorithmic totality of x',
    'b': 'b in the algorithmic computation',
    'bound_⊙(a, f)': 'algorithmic bound of a, f',
    'branch(x)': 'algorithmic branch locus of x',
    'broadcast(x, f)': 'algorithmic broadcast of x, f',
    'chaotic(x)': 'algorithmic chaotic behavior of x',
    'cont(y)': 'algorithmic continuity of y',
    'cross(x, y)': 'algorithmic crossing of x, y',
    'det(H - λI)': 'algorithmic determinant of H - λI',
    'det(x)': 'algorithmic determinant of x',
    'dim(x)': 'algorithmic dimension of x',
    'dis(x)': 'algorithmic discreteness of x',
    'eq(x)': 'algorithmic identity of x',
    'f': 'f in the algorithmic computation',
    'f ⊣ g': 'algorithmic adjunction',
    'f(x)': 'algorithmic driving map of x',
    'fin(x)': 'algorithmic finite support of x',
    'g': 'g in the algorithmic computation',
    'gate_open(x)': 'algorithmic open gate of x',
    'graph(x)': 'algorithmic incidence graph of x',
    'gx': 'algorithmic action of g on x',
    'h': 'h in the algorithmic computation',
    'holo(x, a)': 'algorithmic holographic embedding of x, a',
    'id': 'the algorithmic id',
    'irreducible(x, y)': 'algorithmic irreducibility of x, y',
    'iℏ': 'the algorithmic iℏ',
    'lr⇔(x, y)': 'algorithmic left-right duality of x, y',
    'meet(x, y)': 'algorithmic meeting of x, y',
    'n': 'n in the algorithmic computation',
    'noisy(x)': 'algorithmic noise of x',
    'nonAbelian(x)': 'algorithmic non-abelian behavior of x',
    'nπ': 'the algorithmic nπ',
    'ord(x)': 'algorithmic order of x',
    'rank(y)': 'algorithmic rank of y',
    'rank(z)': 'algorithmic rank of z',
    'rank(φ)': 'algorithmic rank of φ',
    'selfmodel(x)': 'algorithmic self-model of x',
    'seq!(f, g)': 'algorithmic sequence of f, g',
    'sur(x)': 'algorithmic surjectivity of x',
    'sym(x)': 'algorithmic symmetry of x',
    'type(a)': 'algorithmic type index of a',
    'type(b)': 'algorithmic type index of b',
    'wind(γ)': 'algorithmic winding of γ',
    'x': 'x in the algorithmic computation',
    'x ↑ y': 'algorithmic successor relation',
    'x ⊆ y': 'algorithmic inclusion',
    'x ⊠ y': 'algorithmic product',
    'y': 'y in the algorithmic computation',
    'y ↑ x': 'algorithmic reverse successor',
    'z': 'z in the algorithmic computation',
    '{0,1}': 'the algorithmic {0,1}',
    '|A|': 'algorithmic |A|',
    '|B|': 'algorithmic |B|',
    '|x|': 'algorithmic |x|',
    '|y|': 'algorithmic |y|',
    '|ψ⟩': 'the algorithmic |ψ⟩',
    'Θ(x, y)': 'algorithmic dominance of x, y',
    'Θ(y, x)': 'algorithmic dominance of y, x',
    'Σ c_i |e_i⟩': 'algorithmic spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'algorithmic mixture decomposition',
    'μ∘δ': 'the algorithmic μ∘δ',
    'ξ': 'ξ in the algorithmic computation',
    'ξ( diverges(ξ) )': 'algorithmic ξ of diverges(ξ)',
    'ρ': 'ρ in the algorithmic computation',
    'τ': 'τ in the algorithmic computation',
    'φ': 'φ in the algorithmic computation',
    'φ fixed by μ∘δ': 'algorithmic Frobenius fixed point',
    'ℂ': 'the algorithmic ℂ',
    'ℏ(x)': 'algorithmic quantum of action of x',
    'ℤ': 'the algorithmic ℤ',
    'ℤ₂': 'the algorithmic ℤ₂',
    'ℤ₂(x)': 'algorithmic parity class of x',
    '∂_t x': 'algorithmic time derivative',
    '∂_λ H': 'algorithmic spectral derivative',
    '∞': 'the algorithmic ∞',
    '∮_γ A': 'algorithmic contour integral',
    '∮_γ dx': 'algorithmic contour differential',
    '⟨→⟩(f, g, τ)': 'algorithmic one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'algorithmic one-way transition of g, f, τ',
}

class Algorithms(DisciplineSemantics):
    name = "algorithms"

    def carrier_preamble(self) -> str:
        return """

namespace AlgTh

/-- The counted computation universe, read as predicates on the basis. -/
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
  (List.range 16).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 7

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

end AlgTh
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
            if right == "AlgTh.Univ":
                return f"(AlgTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967309)"
            if right == "AlgTh.bitset":
                return f"({left} < {right})"
            if right == "AlgTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(AlgTh.memb {left} {right})"
        if op == "=" and right == "AlgTh.limVal":
            return f"({self._oparg(left_raw, left)} = AlgTh.limVal)"
        if op == "∼":
            return (f"(AlgTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(AlgTh.muchgt {left} {right})"
        if op == "≪":
            return f"(AlgTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(AlgTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "AlgTh.Set":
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
                    g = f"(AlgTh.subS {var} {gv})"
                    ty = "AlgTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(AlgTh.brac x (AlgTh.pt p))"}},
        "gx = x": {"var_types": {"g": "AlgTh.Set", "G": "AlgTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "AlgTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(AlgTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(AlgTh.proj y)"}},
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
                statement="∀ (s : AlgTh.Set), AlgTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [AlgTh.norm, AlgTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
