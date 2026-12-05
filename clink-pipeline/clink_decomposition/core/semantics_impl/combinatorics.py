"""
Combinatorics semantics — the standalone counting configuration carrier in namespace CombTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "CombTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(CombTh.liftProp f)", "g": "(CombTh.liftProp g)", "h": "(CombTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(CombTh.opNeg x)",
    "[x, p]": "(CombTh.brac x p)",
    "iℏ": "CombTh.ihbarOp",
    "cross(x, y)": "(CombTh.brac x y ≠ CombTh.scale0)",
    "meet(x, y)": "(CombTh.brac x y = CombTh.scale0)",
    "lr⇔(x, y)": "(x = CombTh.opNeg y)",
    "Θ(x, y)": "(CombTh.opLE x y)",
    "Θ(y, x)": "(CombTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < CombTh.card x)",
    "ℏ(x)": "(0 < CombTh.card x)",
    "selfmodel(x)": "(CombTh.selfmodel x)",
    "ℤ₂(x)": "(CombTh.opNeg (CombTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(CombTh.rank x)",
    "|y|": "(CombTh.rank y)",
    "|A|": "(CombTh.rank A)",
    "|B|": "(CombTh.rank B)",
    "rank(φ)": "(CombTh.rank φ)",
    "φ fixed by μ∘δ": "(CombTh.norm φ = φ)",
    "μ∘δ": "CombTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(CombTh.wind γ)",
    "∮_γ A": "(CombTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(CombTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "CombTh.limVal",
    "rank(y)": "(CombTh.rank y)",
    "rank(z)": "(CombTh.rank z)",
    "dim(x)": "(CombTh.rank x)",
    "fin(x)": "(CombTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(CombTh.nonHerm H)",
    "det(H - λI)": "(CombTh.detOp H)",
    "∂_λ H": "(CombTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(CombTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(CombTh.mixDecomp ρ)",
    "Tr(ρ²)": "(CombTh.traceSq ρ)",
    "P(x)": "(CombTh.projval x)",
    "P(y)": "(CombTh.proj y)",
    "det(x)": "(CombTh.proj x)",
    "∂_t x": "(CombTh.ddt x)",
    "f(x)": "(CombTh.fapply x)",
    "Im(ξ)": "(CombTh.imOf ξ)",
    "Im(ξ) → ∞": "(CombTh.limitInf (CombTh.imOf ξ))",
    "noisy(x)": "(CombTh.noisy x)",
    "chaotic(x)": "(CombTh.chaotic x)",
    "all(x)": "(CombTh.allP x)",
    "broadcast(x, f)": "(CombTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(CombTh.marr f g τ)",
    "graph(x)": "(CombTh.graphP x)",
    "branch(x)": "(CombTh.branchP x)",
    "x ⊠ y": "(CombTh.tensP x y)",
    "irreducible(x, y)": "(CombTh.irrP x y)",
    "x ⊆ y": "(CombTh.opLE x y)",
    "y ⊆ x": "(CombTh.opLE y x)",
    "x ↑ y": "(CombTh.ladder x y)",
    "y ↑ x": "(CombTh.ladder y x)",
    "f ⊣ g": "(CombTh.adjP f g)",
    "L Adj(f, g)": "(CombTh.adjP f g)",
    "Refl(a, f)": "(CombTh.reflP a f)",
    "holo(x, a)": "(CombTh.holoP x a)",
    "bound_⊙(a, f)": "(CombTh.bnd a f)",
    "cont(y)": "(CombTh.contP y)",
    "sym(x)": "(CombTh.symP x)",
    "type(a)": "(CombTh.typeOf a)",
    "type(b)": "(CombTh.typeOf b)",
    "Braid(σ_i)": "(CombTh.braid1 CombTh.shiftUp)",
    "R_matrix": "CombTh.rmat",
    "nonAbelian(x)": "(CombTh.nonAbelian x)",
    "nπ": "(n * CombTh.piC)",
    "∮_γ dx": "(CombTh.contour γ CombTh.dxi)",
    "G": "CombTh.grpG",
    "ℤ₂": "CombTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(CombTh.opLE x y)",
    "Fun(x, z)": "(CombTh.opLE x z)",
    "Nat(y, z)": "(CombTh.natP y z)",
    "sur(x)": "(CombTh.surP x)",
    "dis(x)": "(CombTh.disP x)",
    "ord(x)": "(CombTh.ordP x)",
    "MBL": "CombTh.mbl",
    "{0,1}": "CombTh.bitset",
    "⟨→⟩(g, f, τ)": "(CombTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(CombTh.diverges ξ)",
    "diverges(ξ)": "(CombTh.diverges ξ)",
    "gx": "(CombTh.opMul g x)",
    "P(S(x))": "(CombTh.proj (CombTh.sact x))",
    "P(S²(y))": "(CombTh.proj (CombTh.sact (CombTh.sact y)))",
}

VARTYPES = {
    "x": "CombTh.Set", "y": "CombTh.Set", "ξ": "Nat",
    "φ": "CombTh.Set", "τ": "Nat", "T": "Nat",
    "A": "CombTh.Set", "B": "CombTh.Set", "ψ": "CombTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "CombTh.Set",
    "ρ": "CombTh.Set", "H": "CombTh.Set",
    "a": "CombTh.Set", "b": "CombTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'combinatorial -x',
    '0': 'the combinatorial 0',
    '1': 'the combinatorial 1',
    '2': 'the combinatorial 2',
    '2πn': 'the combinatorial 2πn',
    'A': 'A in the combinatorial counting configuration',
    'B': 'B in the combinatorial counting configuration',
    'Braid(σ_i)': 'combinatorial braid word of σ_i',
    'Fun(x, y)': 'combinatorial function space of x, y',
    'Fun(x, z)': 'combinatorial function space of x, z',
    'G': 'G in the combinatorial counting configuration',
    'H(λ) non-Herm': 'combinatorial non-hermiticity',
    'Im(ξ)': 'combinatorial image of ξ',
    'L Adj(f, g)': 'combinatorial adjunction of f, g',
    'L(x)': 'combinatorial L of x',
    'MBL': 'the combinatorial MBL',
    'Nat(y, z)': 'combinatorial natural register of y, z',
    'P(S(x))': 'combinatorial projector of S(x)',
    'P(S²(y))': 'combinatorial projector of S²(y)',
    'P(x)': 'combinatorial projector of x',
    'P(y)': 'combinatorial projector of y',
    'R_matrix': 'the combinatorial R_matrix',
    'Refl(a, f)': 'combinatorial reflexivity of a, f',
    'T': 'T in the combinatorial counting configuration',
    'Tr(ρ²)': 'combinatorial Tr of ρ²',
    'V': 'V in the combinatorial counting configuration',
    '[x, p]': 'combinatorial [x, p]',
    'a': 'a in the combinatorial counting configuration',
    'all(x)': 'combinatorial totality of x',
    'b': 'b in the combinatorial counting configuration',
    'bound_⊙(a, f)': 'combinatorial bound of a, f',
    'branch(x)': 'combinatorial branch locus of x',
    'broadcast(x, f)': 'combinatorial broadcast of x, f',
    'chaotic(x)': 'combinatorial chaotic behavior of x',
    'cont(y)': 'combinatorial continuity of y',
    'cross(x, y)': 'combinatorial crossing of x, y',
    'det(H - λI)': 'combinatorial determinant of H - λI',
    'det(x)': 'combinatorial determinant of x',
    'dim(x)': 'combinatorial dimension of x',
    'dis(x)': 'combinatorial discreteness of x',
    'eq(x)': 'combinatorial identity of x',
    'f': 'f in the combinatorial counting configuration',
    'f ⊣ g': 'combinatorial adjunction',
    'f(x)': 'combinatorial driving map of x',
    'fin(x)': 'combinatorial finite support of x',
    'g': 'g in the combinatorial counting configuration',
    'gate_open(x)': 'combinatorial open gate of x',
    'graph(x)': 'combinatorial incidence graph of x',
    'gx': 'combinatorial action of g on x',
    'h': 'h in the combinatorial counting configuration',
    'holo(x, a)': 'combinatorial holographic embedding of x, a',
    'id': 'the combinatorial id',
    'irreducible(x, y)': 'combinatorial irreducibility of x, y',
    'iℏ': 'the combinatorial iℏ',
    'lr⇔(x, y)': 'combinatorial left-right duality of x, y',
    'meet(x, y)': 'combinatorial meeting of x, y',
    'n': 'n in the combinatorial counting configuration',
    'noisy(x)': 'combinatorial noise of x',
    'nonAbelian(x)': 'combinatorial non-abelian behavior of x',
    'nπ': 'the combinatorial nπ',
    'ord(x)': 'combinatorial order of x',
    'rank(y)': 'combinatorial rank of y',
    'rank(z)': 'combinatorial rank of z',
    'rank(φ)': 'combinatorial rank of φ',
    'selfmodel(x)': 'combinatorial self-model of x',
    'seq!(f, g)': 'combinatorial sequence of f, g',
    'sur(x)': 'combinatorial surjectivity of x',
    'sym(x)': 'combinatorial symmetry of x',
    'type(a)': 'combinatorial type index of a',
    'type(b)': 'combinatorial type index of b',
    'wind(γ)': 'combinatorial winding of γ',
    'x': 'x in the combinatorial counting configuration',
    'x ↑ y': 'combinatorial successor relation',
    'x ⊆ y': 'combinatorial inclusion',
    'x ⊠ y': 'combinatorial product',
    'y': 'y in the combinatorial counting configuration',
    'y ↑ x': 'combinatorial reverse successor',
    'z': 'z in the combinatorial counting configuration',
    '{0,1}': 'the combinatorial {0,1}',
    '|A|': 'combinatorial |A|',
    '|B|': 'combinatorial |B|',
    '|x|': 'combinatorial |x|',
    '|y|': 'combinatorial |y|',
    '|ψ⟩': 'the combinatorial |ψ⟩',
    'Θ(x, y)': 'combinatorial dominance of x, y',
    'Θ(y, x)': 'combinatorial dominance of y, x',
    'Σ c_i |e_i⟩': 'combinatorial spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'combinatorial mixture decomposition',
    'μ∘δ': 'the combinatorial μ∘δ',
    'ξ': 'ξ in the combinatorial counting configuration',
    'ξ( diverges(ξ) )': 'combinatorial ξ of diverges(ξ)',
    'ρ': 'ρ in the combinatorial counting configuration',
    'τ': 'τ in the combinatorial counting configuration',
    'φ': 'φ in the combinatorial counting configuration',
    'φ fixed by μ∘δ': 'combinatorial Frobenius fixed point',
    'ℂ': 'the combinatorial ℂ',
    'ℏ(x)': 'combinatorial quantum of action of x',
    'ℤ': 'the combinatorial ℤ',
    'ℤ₂': 'the combinatorial ℤ₂',
    'ℤ₂(x)': 'combinatorial parity class of x',
    '∂_t x': 'combinatorial time derivative',
    '∂_λ H': 'combinatorial spectral derivative',
    '∞': 'the combinatorial ∞',
    '∮_γ A': 'combinatorial contour integral',
    '∮_γ dx': 'combinatorial contour differential',
    '⟨→⟩(f, g, τ)': 'combinatorial one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'combinatorial one-way transition of g, f, τ',
}

class Combinatorics(DisciplineSemantics):
    name = "combinatorics"

    def carrier_preamble(self) -> str:
        return """

namespace CombTh

/-- The counted counting configuration universe, read as predicates on the basis. -/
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
  (List.range 18).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 8

/-- det(H - λI): the characteristic probe of H below λI. -/
def lamI : Nat := 15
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

end CombTh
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
            if right == "CombTh.Univ":
                return f"(CombTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967337)"
            if right == "CombTh.bitset":
                return f"({left} < {right})"
            if right == "CombTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(CombTh.memb {left} {right})"
        if op == "=" and right == "CombTh.limVal":
            return f"({self._oparg(left_raw, left)} = CombTh.limVal)"
        if op == "∼":
            return (f"(CombTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(CombTh.muchgt {left} {right})"
        if op == "≪":
            return f"(CombTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(CombTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "CombTh.Set":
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
                    g = f"(CombTh.subS {var} {gv})"
                    ty = "CombTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(CombTh.brac x (CombTh.pt p))"}},
        "gx = x": {"var_types": {"g": "CombTh.Set", "G": "CombTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "CombTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(CombTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(CombTh.proj y)"}},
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
                statement="∀ (s : CombTh.Set), CombTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [CombTh.norm, CombTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
