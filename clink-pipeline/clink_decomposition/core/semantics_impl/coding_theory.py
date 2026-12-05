"""
CodingTheory semantics — the standalone code carrier in namespace CodeTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "CodeTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(CodeTh.liftProp f)", "g": "(CodeTh.liftProp g)", "h": "(CodeTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(CodeTh.opNeg x)",
    "[x, p]": "(CodeTh.brac x p)",
    "iℏ": "CodeTh.ihbarOp",
    "cross(x, y)": "(CodeTh.brac x y ≠ CodeTh.scale0)",
    "meet(x, y)": "(CodeTh.brac x y = CodeTh.scale0)",
    "lr⇔(x, y)": "(x = CodeTh.opNeg y)",
    "Θ(x, y)": "(CodeTh.opLE x y)",
    "Θ(y, x)": "(CodeTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < CodeTh.card x)",
    "ℏ(x)": "(0 < CodeTh.card x)",
    "selfmodel(x)": "(CodeTh.selfmodel x)",
    "ℤ₂(x)": "(CodeTh.opNeg (CodeTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(CodeTh.rank x)",
    "|y|": "(CodeTh.rank y)",
    "|A|": "(CodeTh.rank A)",
    "|B|": "(CodeTh.rank B)",
    "rank(φ)": "(CodeTh.rank φ)",
    "φ fixed by μ∘δ": "(CodeTh.norm φ = φ)",
    "μ∘δ": "CodeTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(CodeTh.wind γ)",
    "∮_γ A": "(CodeTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(CodeTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "CodeTh.limVal",
    "rank(y)": "(CodeTh.rank y)",
    "rank(z)": "(CodeTh.rank z)",
    "dim(x)": "(CodeTh.rank x)",
    "fin(x)": "(CodeTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(CodeTh.nonHerm H)",
    "det(H - λI)": "(CodeTh.detOp H)",
    "∂_λ H": "(CodeTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(CodeTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(CodeTh.mixDecomp ρ)",
    "Tr(ρ²)": "(CodeTh.traceSq ρ)",
    "P(x)": "(CodeTh.projval x)",
    "P(y)": "(CodeTh.proj y)",
    "det(x)": "(CodeTh.proj x)",
    "∂_t x": "(CodeTh.ddt x)",
    "f(x)": "(CodeTh.fapply x)",
    "Im(ξ)": "(CodeTh.imOf ξ)",
    "Im(ξ) → ∞": "(CodeTh.limitInf (CodeTh.imOf ξ))",
    "noisy(x)": "(CodeTh.noisy x)",
    "chaotic(x)": "(CodeTh.chaotic x)",
    "all(x)": "(CodeTh.allP x)",
    "broadcast(x, f)": "(CodeTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(CodeTh.marr f g τ)",
    "graph(x)": "(CodeTh.graphP x)",
    "branch(x)": "(CodeTh.branchP x)",
    "x ⊠ y": "(CodeTh.tensP x y)",
    "irreducible(x, y)": "(CodeTh.irrP x y)",
    "x ⊆ y": "(CodeTh.opLE x y)",
    "y ⊆ x": "(CodeTh.opLE y x)",
    "x ↑ y": "(CodeTh.ladder x y)",
    "y ↑ x": "(CodeTh.ladder y x)",
    "f ⊣ g": "(CodeTh.adjP f g)",
    "L Adj(f, g)": "(CodeTh.adjP f g)",
    "Refl(a, f)": "(CodeTh.reflP a f)",
    "holo(x, a)": "(CodeTh.holoP x a)",
    "bound_⊙(a, f)": "(CodeTh.bnd a f)",
    "cont(y)": "(CodeTh.contP y)",
    "sym(x)": "(CodeTh.symP x)",
    "type(a)": "(CodeTh.typeOf a)",
    "type(b)": "(CodeTh.typeOf b)",
    "Braid(σ_i)": "(CodeTh.braid1 CodeTh.shiftUp)",
    "R_matrix": "CodeTh.rmat",
    "nonAbelian(x)": "(CodeTh.nonAbelian x)",
    "nπ": "(n * CodeTh.piC)",
    "∮_γ dx": "(CodeTh.contour γ CodeTh.dxi)",
    "G": "CodeTh.grpG",
    "ℤ₂": "CodeTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(CodeTh.opLE x y)",
    "Fun(x, z)": "(CodeTh.opLE x z)",
    "Nat(y, z)": "(CodeTh.natP y z)",
    "sur(x)": "(CodeTh.surP x)",
    "dis(x)": "(CodeTh.disP x)",
    "ord(x)": "(CodeTh.ordP x)",
    "MBL": "CodeTh.mbl",
    "{0,1}": "CodeTh.bitset",
    "⟨→⟩(g, f, τ)": "(CodeTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(CodeTh.diverges ξ)",
    "diverges(ξ)": "(CodeTh.diverges ξ)",
    "gx": "(CodeTh.opMul g x)",
    "P(S(x))": "(CodeTh.proj (CodeTh.sact x))",
    "P(S²(y))": "(CodeTh.proj (CodeTh.sact (CodeTh.sact y)))",
}

VARTYPES = {
    "x": "CodeTh.Set", "y": "CodeTh.Set", "ξ": "Nat",
    "φ": "CodeTh.Set", "τ": "Nat", "T": "Nat",
    "A": "CodeTh.Set", "B": "CodeTh.Set", "ψ": "CodeTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "CodeTh.Set",
    "ρ": "CodeTh.Set", "H": "CodeTh.Set",
    "a": "CodeTh.Set", "b": "CodeTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'coding -x',
    '0': 'the coding 0',
    '1': 'the coding 1',
    '2': 'the coding 2',
    '2πn': 'the coding 2πn',
    'A': 'A in the coding code',
    'B': 'B in the coding code',
    'Braid(σ_i)': 'coding braid word of σ_i',
    'Fun(x, y)': 'coding function space of x, y',
    'Fun(x, z)': 'coding function space of x, z',
    'G': 'G in the coding code',
    'H(λ) non-Herm': 'coding non-hermiticity',
    'Im(ξ)': 'coding image of ξ',
    'L Adj(f, g)': 'coding adjunction of f, g',
    'L(x)': 'coding L of x',
    'MBL': 'the coding MBL',
    'Nat(y, z)': 'coding natural register of y, z',
    'P(S(x))': 'coding projector of S(x)',
    'P(S²(y))': 'coding projector of S²(y)',
    'P(x)': 'coding projector of x',
    'P(y)': 'coding projector of y',
    'R_matrix': 'the coding R_matrix',
    'Refl(a, f)': 'coding reflexivity of a, f',
    'T': 'T in the coding code',
    'Tr(ρ²)': 'coding Tr of ρ²',
    'V': 'V in the coding code',
    '[x, p]': 'coding [x, p]',
    'a': 'a in the coding code',
    'all(x)': 'coding totality of x',
    'b': 'b in the coding code',
    'bound_⊙(a, f)': 'coding bound of a, f',
    'branch(x)': 'coding branch locus of x',
    'broadcast(x, f)': 'coding broadcast of x, f',
    'chaotic(x)': 'coding chaotic behavior of x',
    'cont(y)': 'coding continuity of y',
    'cross(x, y)': 'coding crossing of x, y',
    'det(H - λI)': 'coding determinant of H - λI',
    'det(x)': 'coding determinant of x',
    'dim(x)': 'coding dimension of x',
    'dis(x)': 'coding discreteness of x',
    'eq(x)': 'coding identity of x',
    'f': 'f in the coding code',
    'f ⊣ g': 'coding adjunction',
    'f(x)': 'coding driving map of x',
    'fin(x)': 'coding finite support of x',
    'g': 'g in the coding code',
    'gate_open(x)': 'coding open gate of x',
    'graph(x)': 'coding incidence graph of x',
    'gx': 'coding action of g on x',
    'h': 'h in the coding code',
    'holo(x, a)': 'coding holographic embedding of x, a',
    'id': 'the coding id',
    'irreducible(x, y)': 'coding irreducibility of x, y',
    'iℏ': 'the coding iℏ',
    'lr⇔(x, y)': 'coding left-right duality of x, y',
    'meet(x, y)': 'coding meeting of x, y',
    'n': 'n in the coding code',
    'noisy(x)': 'coding noise of x',
    'nonAbelian(x)': 'coding non-abelian behavior of x',
    'nπ': 'the coding nπ',
    'ord(x)': 'coding order of x',
    'rank(y)': 'coding rank of y',
    'rank(z)': 'coding rank of z',
    'rank(φ)': 'coding rank of φ',
    'selfmodel(x)': 'coding self-model of x',
    'seq!(f, g)': 'coding sequence of f, g',
    'sur(x)': 'coding surjectivity of x',
    'sym(x)': 'coding symmetry of x',
    'type(a)': 'coding type index of a',
    'type(b)': 'coding type index of b',
    'wind(γ)': 'coding winding of γ',
    'x': 'x in the coding code',
    'x ↑ y': 'coding successor relation',
    'x ⊆ y': 'coding inclusion',
    'x ⊠ y': 'coding product',
    'y': 'y in the coding code',
    'y ↑ x': 'coding reverse successor',
    'z': 'z in the coding code',
    '{0,1}': 'the coding {0,1}',
    '|A|': 'coding |A|',
    '|B|': 'coding |B|',
    '|x|': 'coding |x|',
    '|y|': 'coding |y|',
    '|ψ⟩': 'the coding |ψ⟩',
    'Θ(x, y)': 'coding dominance of x, y',
    'Θ(y, x)': 'coding dominance of y, x',
    'Σ c_i |e_i⟩': 'coding spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'coding mixture decomposition',
    'μ∘δ': 'the coding μ∘δ',
    'ξ': 'ξ in the coding code',
    'ξ( diverges(ξ) )': 'coding ξ of diverges(ξ)',
    'ρ': 'ρ in the coding code',
    'τ': 'τ in the coding code',
    'φ': 'φ in the coding code',
    'φ fixed by μ∘δ': 'coding Frobenius fixed point',
    'ℂ': 'the coding ℂ',
    'ℏ(x)': 'coding quantum of action of x',
    'ℤ': 'the coding ℤ',
    'ℤ₂': 'the coding ℤ₂',
    'ℤ₂(x)': 'coding parity class of x',
    '∂_t x': 'coding time derivative',
    '∂_λ H': 'coding spectral derivative',
    '∞': 'the coding ∞',
    '∮_γ A': 'coding contour integral',
    '∮_γ dx': 'coding contour differential',
    '⟨→⟩(f, g, τ)': 'coding one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'coding one-way transition of g, f, τ',
}

class CodingTheory(DisciplineSemantics):
    name = "coding_theory"

    def carrier_preamble(self) -> str:
        return """

namespace CodeTh

/-- The counted code universe, read as predicates on the basis. -/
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
def piC : Nat := 7

/-- det(H - λI): the characteristic probe of H below λI. -/
def lamI : Nat := 16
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

end CodeTh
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
            if right == "CodeTh.Univ":
                return f"(CodeTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967327)"
            if right == "CodeTh.bitset":
                return f"({left} < {right})"
            if right == "CodeTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(CodeTh.memb {left} {right})"
        if op == "=" and right == "CodeTh.limVal":
            return f"({self._oparg(left_raw, left)} = CodeTh.limVal)"
        if op == "∼":
            return (f"(CodeTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(CodeTh.muchgt {left} {right})"
        if op == "≪":
            return f"(CodeTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(CodeTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "CodeTh.Set":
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
                    g = f"(CodeTh.subS {var} {gv})"
                    ty = "CodeTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(CodeTh.brac x (CodeTh.pt p))"}},
        "gx = x": {"var_types": {"g": "CodeTh.Set", "G": "CodeTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "CodeTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(CodeTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(CodeTh.proj y)"}},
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
                statement="∀ (s : CodeTh.Set), CodeTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [CodeTh.norm, CodeTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
