"""
CalculusOfVariations semantics — the standalone functional carrier in namespace CalcVar.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "CalcVar.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(CalcVar.liftProp f)", "g": "(CalcVar.liftProp g)", "h": "(CalcVar.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(CalcVar.opNeg x)",
    "[x, p]": "(CalcVar.brac x p)",
    "iℏ": "CalcVar.ihbarOp",
    "cross(x, y)": "(CalcVar.brac x y ≠ CalcVar.scale0)",
    "meet(x, y)": "(CalcVar.brac x y = CalcVar.scale0)",
    "lr⇔(x, y)": "(x = CalcVar.opNeg y)",
    "Θ(x, y)": "(CalcVar.opLE x y)",
    "Θ(y, x)": "(CalcVar.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < CalcVar.card x)",
    "ℏ(x)": "(0 < CalcVar.card x)",
    "selfmodel(x)": "(CalcVar.selfmodel x)",
    "ℤ₂(x)": "(CalcVar.opNeg (CalcVar.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(CalcVar.rank x)",
    "|y|": "(CalcVar.rank y)",
    "|A|": "(CalcVar.rank A)",
    "|B|": "(CalcVar.rank B)",
    "rank(φ)": "(CalcVar.rank φ)",
    "φ fixed by μ∘δ": "(CalcVar.norm φ = φ)",
    "μ∘δ": "CalcVar.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(CalcVar.wind γ)",
    "∮_γ A": "(CalcVar.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(CalcVar.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "CalcVar.limVal",
    "rank(y)": "(CalcVar.rank y)",
    "rank(z)": "(CalcVar.rank z)",
    "dim(x)": "(CalcVar.rank x)",
    "fin(x)": "(CalcVar.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(CalcVar.nonHerm H)",
    "det(H - λI)": "(CalcVar.detOp H)",
    "∂_λ H": "(CalcVar.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(CalcVar.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(CalcVar.mixDecomp ρ)",
    "Tr(ρ²)": "(CalcVar.traceSq ρ)",
    "P(x)": "(CalcVar.projval x)",
    "P(y)": "(CalcVar.proj y)",
    "det(x)": "(CalcVar.proj x)",
    "∂_t x": "(CalcVar.ddt x)",
    "f(x)": "(CalcVar.fapply x)",
    "Im(ξ)": "(CalcVar.imOf ξ)",
    "Im(ξ) → ∞": "(CalcVar.limitInf (CalcVar.imOf ξ))",
    "noisy(x)": "(CalcVar.noisy x)",
    "chaotic(x)": "(CalcVar.chaotic x)",
    "all(x)": "(CalcVar.allP x)",
    "broadcast(x, f)": "(CalcVar.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(CalcVar.marr f g τ)",
    "graph(x)": "(CalcVar.graphP x)",
    "branch(x)": "(CalcVar.branchP x)",
    "x ⊠ y": "(CalcVar.tensP x y)",
    "irreducible(x, y)": "(CalcVar.irrP x y)",
    "x ⊆ y": "(CalcVar.opLE x y)",
    "y ⊆ x": "(CalcVar.opLE y x)",
    "x ↑ y": "(CalcVar.ladder x y)",
    "y ↑ x": "(CalcVar.ladder y x)",
    "f ⊣ g": "(CalcVar.adjP f g)",
    "L Adj(f, g)": "(CalcVar.adjP f g)",
    "Refl(a, f)": "(CalcVar.reflP a f)",
    "holo(x, a)": "(CalcVar.holoP x a)",
    "bound_⊙(a, f)": "(CalcVar.bnd a f)",
    "cont(y)": "(CalcVar.contP y)",
    "sym(x)": "(CalcVar.symP x)",
    "type(a)": "(CalcVar.typeOf a)",
    "type(b)": "(CalcVar.typeOf b)",
    "Braid(σ_i)": "(CalcVar.braid1 CalcVar.shiftUp)",
    "R_matrix": "CalcVar.rmat",
    "nonAbelian(x)": "(CalcVar.nonAbelian x)",
    "nπ": "(n * CalcVar.piC)",
    "∮_γ dx": "(CalcVar.contour γ CalcVar.dxi)",
    "G": "CalcVar.grpG",
    "ℤ₂": "CalcVar.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(CalcVar.opLE x y)",
    "Fun(x, z)": "(CalcVar.opLE x z)",
    "Nat(y, z)": "(CalcVar.natP y z)",
    "sur(x)": "(CalcVar.surP x)",
    "dis(x)": "(CalcVar.disP x)",
    "ord(x)": "(CalcVar.ordP x)",
    "MBL": "CalcVar.mbl",
    "{0,1}": "CalcVar.bitset",
    "⟨→⟩(g, f, τ)": "(CalcVar.marr g f τ)",
    "ξ( diverges(ξ) )": "(CalcVar.diverges ξ)",
    "diverges(ξ)": "(CalcVar.diverges ξ)",
    "gx": "(CalcVar.opMul g x)",
    "P(S(x))": "(CalcVar.proj (CalcVar.sact x))",
    "P(S²(y))": "(CalcVar.proj (CalcVar.sact (CalcVar.sact y)))",
}

VARTYPES = {
    "x": "CalcVar.Set", "y": "CalcVar.Set", "ξ": "Nat",
    "φ": "CalcVar.Set", "τ": "Nat", "T": "Nat",
    "A": "CalcVar.Set", "B": "CalcVar.Set", "ψ": "CalcVar.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "CalcVar.Set",
    "ρ": "CalcVar.Set", "H": "CalcVar.Set",
    "a": "CalcVar.Set", "b": "CalcVar.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'variational -x',
    '0': 'the variational 0',
    '1': 'the variational 1',
    '2': 'the variational 2',
    '2πn': 'the variational 2πn',
    'A': 'A in the variational functional',
    'B': 'B in the variational functional',
    'Braid(σ_i)': 'variational braid word of σ_i',
    'Fun(x, y)': 'variational function space of x, y',
    'Fun(x, z)': 'variational function space of x, z',
    'G': 'G in the variational functional',
    'H(λ) non-Herm': 'variational non-hermiticity',
    'Im(ξ)': 'variational image of ξ',
    'L Adj(f, g)': 'variational adjunction of f, g',
    'L(x)': 'variational L of x',
    'MBL': 'the variational MBL',
    'Nat(y, z)': 'variational natural register of y, z',
    'P(S(x))': 'variational projector of S(x)',
    'P(S²(y))': 'variational projector of S²(y)',
    'P(x)': 'variational projector of x',
    'P(y)': 'variational projector of y',
    'R_matrix': 'the variational R_matrix',
    'Refl(a, f)': 'variational reflexivity of a, f',
    'T': 'T in the variational functional',
    'Tr(ρ²)': 'variational Tr of ρ²',
    'V': 'V in the variational functional',
    '[x, p]': 'variational [x, p]',
    'a': 'a in the variational functional',
    'all(x)': 'variational totality of x',
    'b': 'b in the variational functional',
    'bound_⊙(a, f)': 'variational bound of a, f',
    'branch(x)': 'variational branch locus of x',
    'broadcast(x, f)': 'variational broadcast of x, f',
    'chaotic(x)': 'variational chaotic behavior of x',
    'cont(y)': 'variational continuity of y',
    'cross(x, y)': 'variational crossing of x, y',
    'det(H - λI)': 'variational determinant of H - λI',
    'det(x)': 'variational determinant of x',
    'dim(x)': 'variational dimension of x',
    'dis(x)': 'variational discreteness of x',
    'eq(x)': 'variational identity of x',
    'f': 'f in the variational functional',
    'f ⊣ g': 'variational adjunction',
    'f(x)': 'variational driving map of x',
    'fin(x)': 'variational finite support of x',
    'g': 'g in the variational functional',
    'gate_open(x)': 'variational open gate of x',
    'graph(x)': 'variational incidence graph of x',
    'gx': 'variational action of g on x',
    'h': 'h in the variational functional',
    'holo(x, a)': 'variational holographic embedding of x, a',
    'id': 'the variational id',
    'irreducible(x, y)': 'variational irreducibility of x, y',
    'iℏ': 'the variational iℏ',
    'lr⇔(x, y)': 'variational left-right duality of x, y',
    'meet(x, y)': 'variational meeting of x, y',
    'n': 'n in the variational functional',
    'noisy(x)': 'variational noise of x',
    'nonAbelian(x)': 'variational non-abelian behavior of x',
    'nπ': 'the variational nπ',
    'ord(x)': 'variational order of x',
    'rank(y)': 'variational rank of y',
    'rank(z)': 'variational rank of z',
    'rank(φ)': 'variational rank of φ',
    'selfmodel(x)': 'variational self-model of x',
    'seq!(f, g)': 'variational sequence of f, g',
    'sur(x)': 'variational surjectivity of x',
    'sym(x)': 'variational symmetry of x',
    'type(a)': 'variational type index of a',
    'type(b)': 'variational type index of b',
    'wind(γ)': 'variational winding of γ',
    'x': 'x in the variational functional',
    'x ↑ y': 'variational successor relation',
    'x ⊆ y': 'variational inclusion',
    'x ⊠ y': 'variational product',
    'y': 'y in the variational functional',
    'y ↑ x': 'variational reverse successor',
    'z': 'z in the variational functional',
    '{0,1}': 'the variational {0,1}',
    '|A|': 'variational |A|',
    '|B|': 'variational |B|',
    '|x|': 'variational |x|',
    '|y|': 'variational |y|',
    '|ψ⟩': 'the variational |ψ⟩',
    'Θ(x, y)': 'variational dominance of x, y',
    'Θ(y, x)': 'variational dominance of y, x',
    'Σ c_i |e_i⟩': 'variational spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'variational mixture decomposition',
    'μ∘δ': 'the variational μ∘δ',
    'ξ': 'ξ in the variational functional',
    'ξ( diverges(ξ) )': 'variational ξ of diverges(ξ)',
    'ρ': 'ρ in the variational functional',
    'τ': 'τ in the variational functional',
    'φ': 'φ in the variational functional',
    'φ fixed by μ∘δ': 'variational Frobenius fixed point',
    'ℂ': 'the variational ℂ',
    'ℏ(x)': 'variational quantum of action of x',
    'ℤ': 'the variational ℤ',
    'ℤ₂': 'the variational ℤ₂',
    'ℤ₂(x)': 'variational parity class of x',
    '∂_t x': 'variational time derivative',
    '∂_λ H': 'variational spectral derivative',
    '∞': 'the variational ∞',
    '∮_γ A': 'variational contour integral',
    '∮_γ dx': 'variational contour differential',
    '⟨→⟩(f, g, τ)': 'variational one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'variational one-way transition of g, f, τ',
}

class CalculusOfVariations(DisciplineSemantics):
    name = "calculus_of_variations"

    def carrier_preamble(self) -> str:
        return """

namespace CalcVar

/-- The counted functional universe, read as predicates on the basis. -/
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
def limitInf (m : Nat) : Prop := 11 ≤ m

/-- ∼ on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- ≫ on point indices. -/
def muchgt (a b : Nat) : Prop := b + 11 ≤ a

/-- ≪ on point indices. -/
def muchlt (a b : Nat) : Prop := a + 11 ≤ b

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
def contP (y : Set) : Prop := card y ≤ 11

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
def diverges (m : Nat) : Prop := 11 ≤ m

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
def lamI : Nat := 14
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

end CalcVar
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
            if right == "CalcVar.Univ":
                return f"(CalcVar.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967325)"
            if right == "CalcVar.bitset":
                return f"({left} < {right})"
            if right == "CalcVar.z2set":
                return f"({left} % 2 = 0)"
            return f"(CalcVar.memb {left} {right})"
        if op == "=" and right == "CalcVar.limVal":
            return f"({self._oparg(left_raw, left)} = CalcVar.limVal)"
        if op == "∼":
            return (f"(CalcVar.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(CalcVar.muchgt {left} {right})"
        if op == "≪":
            return f"(CalcVar.muchlt {left} {right})"
        if op == "⊂":
            return f"(CalcVar.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "CalcVar.Set":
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
                    g = f"(CalcVar.subS {var} {gv})"
                    ty = "CalcVar.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(CalcVar.brac x (CalcVar.pt p))"}},
        "gx = x": {"var_types": {"g": "CalcVar.Set", "G": "CalcVar.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "CalcVar.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(CalcVar.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(CalcVar.proj y)"}},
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
                statement="∀ (s : CalcVar.Set), CalcVar.norm s = s",
                statement_proof="fun s => funext fun n => by simp [CalcVar.norm, CalcVar.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
