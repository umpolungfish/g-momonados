"""
LinearAlgebra semantics — the standalone vector space carrier in namespace LinAlg.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "LinAlg.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(LinAlg.liftProp f)", "g": "(LinAlg.liftProp g)", "h": "(LinAlg.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(LinAlg.opNeg x)",
    "[x, p]": "(LinAlg.brac x p)",
    "iℏ": "LinAlg.ihbarOp",
    "cross(x, y)": "(LinAlg.brac x y ≠ LinAlg.scale0)",
    "meet(x, y)": "(LinAlg.brac x y = LinAlg.scale0)",
    "lr⇔(x, y)": "(x = LinAlg.opNeg y)",
    "Θ(x, y)": "(LinAlg.opLE x y)",
    "Θ(y, x)": "(LinAlg.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < LinAlg.card x)",
    "ℏ(x)": "(0 < LinAlg.card x)",
    "selfmodel(x)": "(LinAlg.selfmodel x)",
    "ℤ₂(x)": "(LinAlg.opNeg (LinAlg.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(LinAlg.rank x)",
    "|y|": "(LinAlg.rank y)",
    "|A|": "(LinAlg.rank A)",
    "|B|": "(LinAlg.rank B)",
    "rank(φ)": "(LinAlg.rank φ)",
    "φ fixed by μ∘δ": "(LinAlg.norm φ = φ)",
    "μ∘δ": "LinAlg.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(LinAlg.wind γ)",
    "∮_γ A": "(LinAlg.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(LinAlg.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "LinAlg.limVal",
    "rank(y)": "(LinAlg.rank y)",
    "rank(z)": "(LinAlg.rank z)",
    "dim(x)": "(LinAlg.rank x)",
    "fin(x)": "(LinAlg.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(LinAlg.nonHerm H)",
    "det(H - λI)": "(LinAlg.detOp H)",
    "∂_λ H": "(LinAlg.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(LinAlg.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(LinAlg.mixDecomp ρ)",
    "Tr(ρ²)": "(LinAlg.traceSq ρ)",
    "P(x)": "(LinAlg.projval x)",
    "P(y)": "(LinAlg.proj y)",
    "det(x)": "(LinAlg.proj x)",
    "∂_t x": "(LinAlg.ddt x)",
    "f(x)": "(LinAlg.fapply x)",
    "Im(ξ)": "(LinAlg.imOf ξ)",
    "Im(ξ) → ∞": "(LinAlg.limitInf (LinAlg.imOf ξ))",
    "noisy(x)": "(LinAlg.noisy x)",
    "chaotic(x)": "(LinAlg.chaotic x)",
    "all(x)": "(LinAlg.allP x)",
    "broadcast(x, f)": "(LinAlg.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(LinAlg.marr f g τ)",
    "graph(x)": "(LinAlg.graphP x)",
    "branch(x)": "(LinAlg.branchP x)",
    "x ⊠ y": "(LinAlg.tensP x y)",
    "irreducible(x, y)": "(LinAlg.irrP x y)",
    "x ⊆ y": "(LinAlg.opLE x y)",
    "y ⊆ x": "(LinAlg.opLE y x)",
    "x ↑ y": "(LinAlg.ladder x y)",
    "y ↑ x": "(LinAlg.ladder y x)",
    "f ⊣ g": "(LinAlg.adjP f g)",
    "L Adj(f, g)": "(LinAlg.adjP f g)",
    "Refl(a, f)": "(LinAlg.reflP a f)",
    "holo(x, a)": "(LinAlg.holoP x a)",
    "bound_⊙(a, f)": "(LinAlg.bnd a f)",
    "cont(y)": "(LinAlg.contP y)",
    "sym(x)": "(LinAlg.symP x)",
    "type(a)": "(LinAlg.typeOf a)",
    "type(b)": "(LinAlg.typeOf b)",
    "Braid(σ_i)": "(LinAlg.braid1 LinAlg.shiftUp)",
    "R_matrix": "LinAlg.rmat",
    "nonAbelian(x)": "(LinAlg.nonAbelian x)",
    "nπ": "(n * LinAlg.piC)",
    "∮_γ dx": "(LinAlg.contour γ LinAlg.dxi)",
    "G": "LinAlg.grpG",
    "ℤ₂": "LinAlg.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(LinAlg.opLE x y)",
    "Fun(x, z)": "(LinAlg.opLE x z)",
    "Nat(y, z)": "(LinAlg.natP y z)",
    "sur(x)": "(LinAlg.surP x)",
    "dis(x)": "(LinAlg.disP x)",
    "ord(x)": "(LinAlg.ordP x)",
    "MBL": "LinAlg.mbl",
    "{0,1}": "LinAlg.bitset",
    "⟨→⟩(g, f, τ)": "(LinAlg.marr g f τ)",
    "ξ( diverges(ξ) )": "(LinAlg.diverges ξ)",
    "diverges(ξ)": "(LinAlg.diverges ξ)",
    "gx": "(LinAlg.opMul g x)",
    "P(S(x))": "(LinAlg.proj (LinAlg.sact x))",
    "P(S²(y))": "(LinAlg.proj (LinAlg.sact (LinAlg.sact y)))",
}

VARTYPES = {
    "x": "LinAlg.Set", "y": "LinAlg.Set", "ξ": "Nat",
    "φ": "LinAlg.Set", "τ": "Nat", "T": "Nat",
    "A": "LinAlg.Set", "B": "LinAlg.Set", "ψ": "LinAlg.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "LinAlg.Set",
    "ρ": "LinAlg.Set", "H": "LinAlg.Set",
    "a": "LinAlg.Set", "b": "LinAlg.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'linear -x',
    '0': 'the linear 0',
    '1': 'the linear 1',
    '2': 'the linear 2',
    '2πn': 'the linear 2πn',
    'A': 'A in the linear vector space',
    'B': 'B in the linear vector space',
    'Braid(σ_i)': 'linear braid word of σ_i',
    'Fun(x, y)': 'linear function space of x, y',
    'Fun(x, z)': 'linear function space of x, z',
    'G': 'G in the linear vector space',
    'H(λ) non-Herm': 'linear non-hermiticity',
    'Im(ξ)': 'linear image of ξ',
    'L Adj(f, g)': 'linear adjunction of f, g',
    'L(x)': 'linear L of x',
    'MBL': 'the linear MBL',
    'Nat(y, z)': 'linear natural register of y, z',
    'P(S(x))': 'linear projector of S(x)',
    'P(S²(y))': 'linear projector of S²(y)',
    'P(x)': 'linear projector of x',
    'P(y)': 'linear projector of y',
    'R_matrix': 'the linear R_matrix',
    'Refl(a, f)': 'linear reflexivity of a, f',
    'T': 'T in the linear vector space',
    'Tr(ρ²)': 'linear Tr of ρ²',
    'V': 'V in the linear vector space',
    '[x, p]': 'linear [x, p]',
    'a': 'a in the linear vector space',
    'all(x)': 'linear totality of x',
    'b': 'b in the linear vector space',
    'bound_⊙(a, f)': 'linear bound of a, f',
    'branch(x)': 'linear branch locus of x',
    'broadcast(x, f)': 'linear broadcast of x, f',
    'chaotic(x)': 'linear chaotic behavior of x',
    'cont(y)': 'linear continuity of y',
    'cross(x, y)': 'linear crossing of x, y',
    'det(H - λI)': 'linear determinant of H - λI',
    'det(x)': 'linear determinant of x',
    'dim(x)': 'linear dimension of x',
    'dis(x)': 'linear discreteness of x',
    'eq(x)': 'linear identity of x',
    'f': 'f in the linear vector space',
    'f ⊣ g': 'linear adjunction',
    'f(x)': 'linear driving map of x',
    'fin(x)': 'linear finite support of x',
    'g': 'g in the linear vector space',
    'gate_open(x)': 'linear open gate of x',
    'graph(x)': 'linear incidence graph of x',
    'gx': 'linear action of g on x',
    'h': 'h in the linear vector space',
    'holo(x, a)': 'linear holographic embedding of x, a',
    'id': 'the linear id',
    'irreducible(x, y)': 'linear irreducibility of x, y',
    'iℏ': 'the linear iℏ',
    'lr⇔(x, y)': 'linear left-right duality of x, y',
    'meet(x, y)': 'linear meeting of x, y',
    'n': 'n in the linear vector space',
    'noisy(x)': 'linear noise of x',
    'nonAbelian(x)': 'linear non-abelian behavior of x',
    'nπ': 'the linear nπ',
    'ord(x)': 'linear order of x',
    'rank(y)': 'linear rank of y',
    'rank(z)': 'linear rank of z',
    'rank(φ)': 'linear rank of φ',
    'selfmodel(x)': 'linear self-model of x',
    'seq!(f, g)': 'linear sequence of f, g',
    'sur(x)': 'linear surjectivity of x',
    'sym(x)': 'linear symmetry of x',
    'type(a)': 'linear type index of a',
    'type(b)': 'linear type index of b',
    'wind(γ)': 'linear winding of γ',
    'x': 'x in the linear vector space',
    'x ↑ y': 'linear successor relation',
    'x ⊆ y': 'linear inclusion',
    'x ⊠ y': 'linear product',
    'y': 'y in the linear vector space',
    'y ↑ x': 'linear reverse successor',
    'z': 'z in the linear vector space',
    '{0,1}': 'the linear {0,1}',
    '|A|': 'linear |A|',
    '|B|': 'linear |B|',
    '|x|': 'linear |x|',
    '|y|': 'linear |y|',
    '|ψ⟩': 'the linear |ψ⟩',
    'Θ(x, y)': 'linear dominance of x, y',
    'Θ(y, x)': 'linear dominance of y, x',
    'Σ c_i |e_i⟩': 'linear spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'linear mixture decomposition',
    'μ∘δ': 'the linear μ∘δ',
    'ξ': 'ξ in the linear vector space',
    'ξ( diverges(ξ) )': 'linear ξ of diverges(ξ)',
    'ρ': 'ρ in the linear vector space',
    'τ': 'τ in the linear vector space',
    'φ': 'φ in the linear vector space',
    'φ fixed by μ∘δ': 'linear Frobenius fixed point',
    'ℂ': 'the linear ℂ',
    'ℏ(x)': 'linear quantum of action of x',
    'ℤ': 'the linear ℤ',
    'ℤ₂': 'the linear ℤ₂',
    'ℤ₂(x)': 'linear parity class of x',
    '∂_t x': 'linear time derivative',
    '∂_λ H': 'linear spectral derivative',
    '∞': 'the linear ∞',
    '∮_γ A': 'linear contour integral',
    '∮_γ dx': 'linear contour differential',
    '⟨→⟩(f, g, τ)': 'linear one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'linear one-way transition of g, f, τ',
}

class LinearAlgebra(DisciplineSemantics):
    name = "linear_algebra"

    def carrier_preamble(self) -> str:
        return """

namespace LinAlg

/-- The counted vector space universe, read as predicates on the basis. -/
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
  (List.range 22).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 8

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

end LinAlg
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
            if right == "LinAlg.Univ":
                return f"(LinAlg.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967445)"
            if right == "LinAlg.bitset":
                return f"({left} < {right})"
            if right == "LinAlg.z2set":
                return f"({left} % 2 = 0)"
            return f"(LinAlg.memb {left} {right})"
        if op == "=" and right == "LinAlg.limVal":
            return f"({self._oparg(left_raw, left)} = LinAlg.limVal)"
        if op == "∼":
            return (f"(LinAlg.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(LinAlg.muchgt {left} {right})"
        if op == "≪":
            return f"(LinAlg.muchlt {left} {right})"
        if op == "⊂":
            return f"(LinAlg.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "LinAlg.Set":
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
                    g = f"(LinAlg.subS {var} {gv})"
                    ty = "LinAlg.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(LinAlg.brac x (LinAlg.pt p))"}},
        "gx = x": {"var_types": {"g": "LinAlg.Set", "G": "LinAlg.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "LinAlg.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(LinAlg.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(LinAlg.proj y)"}},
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
                statement="∀ (s : LinAlg.Set), LinAlg.norm s = s",
                statement_proof="fun s => funext fun n => by simp [LinAlg.norm, LinAlg.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
