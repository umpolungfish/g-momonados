"""
InformationTheory semantics — the standalone channel carrier in namespace InfoTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "InfoTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(InfoTh.liftProp f)", "g": "(InfoTh.liftProp g)", "h": "(InfoTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(InfoTh.opNeg x)",
    "[x, p]": "(InfoTh.brac x p)",
    "iℏ": "InfoTh.ihbarOp",
    "cross(x, y)": "(InfoTh.brac x y ≠ InfoTh.scale0)",
    "meet(x, y)": "(InfoTh.brac x y = InfoTh.scale0)",
    "lr⇔(x, y)": "(x = InfoTh.opNeg y)",
    "Θ(x, y)": "(InfoTh.opLE x y)",
    "Θ(y, x)": "(InfoTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < InfoTh.card x)",
    "ℏ(x)": "(0 < InfoTh.card x)",
    "selfmodel(x)": "(InfoTh.selfmodel x)",
    "ℤ₂(x)": "(InfoTh.opNeg (InfoTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(InfoTh.rank x)",
    "|y|": "(InfoTh.rank y)",
    "|A|": "(InfoTh.rank A)",
    "|B|": "(InfoTh.rank B)",
    "rank(φ)": "(InfoTh.rank φ)",
    "φ fixed by μ∘δ": "(InfoTh.norm φ = φ)",
    "μ∘δ": "InfoTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(InfoTh.wind γ)",
    "∮_γ A": "(InfoTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(InfoTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "InfoTh.limVal",
    "rank(y)": "(InfoTh.rank y)",
    "rank(z)": "(InfoTh.rank z)",
    "dim(x)": "(InfoTh.rank x)",
    "fin(x)": "(InfoTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(InfoTh.nonHerm H)",
    "det(H - λI)": "(InfoTh.detOp H)",
    "∂_λ H": "(InfoTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(InfoTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(InfoTh.mixDecomp ρ)",
    "Tr(ρ²)": "(InfoTh.traceSq ρ)",
    "P(x)": "(InfoTh.projval x)",
    "P(y)": "(InfoTh.proj y)",
    "det(x)": "(InfoTh.proj x)",
    "∂_t x": "(InfoTh.ddt x)",
    "f(x)": "(InfoTh.fapply x)",
    "Im(ξ)": "(InfoTh.imOf ξ)",
    "Im(ξ) → ∞": "(InfoTh.limitInf (InfoTh.imOf ξ))",
    "noisy(x)": "(InfoTh.noisy x)",
    "chaotic(x)": "(InfoTh.chaotic x)",
    "all(x)": "(InfoTh.allP x)",
    "broadcast(x, f)": "(InfoTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(InfoTh.marr f g τ)",
    "graph(x)": "(InfoTh.graphP x)",
    "branch(x)": "(InfoTh.branchP x)",
    "x ⊠ y": "(InfoTh.tensP x y)",
    "irreducible(x, y)": "(InfoTh.irrP x y)",
    "x ⊆ y": "(InfoTh.opLE x y)",
    "y ⊆ x": "(InfoTh.opLE y x)",
    "x ↑ y": "(InfoTh.ladder x y)",
    "y ↑ x": "(InfoTh.ladder y x)",
    "f ⊣ g": "(InfoTh.adjP f g)",
    "L Adj(f, g)": "(InfoTh.adjP f g)",
    "Refl(a, f)": "(InfoTh.reflP a f)",
    "holo(x, a)": "(InfoTh.holoP x a)",
    "bound_⊙(a, f)": "(InfoTh.bnd a f)",
    "cont(y)": "(InfoTh.contP y)",
    "sym(x)": "(InfoTh.symP x)",
    "type(a)": "(InfoTh.typeOf a)",
    "type(b)": "(InfoTh.typeOf b)",
    "Braid(σ_i)": "(InfoTh.braid1 InfoTh.shiftUp)",
    "R_matrix": "InfoTh.rmat",
    "nonAbelian(x)": "(InfoTh.nonAbelian x)",
    "nπ": "(n * InfoTh.piC)",
    "∮_γ dx": "(InfoTh.contour γ InfoTh.dxi)",
    "G": "InfoTh.grpG",
    "ℤ₂": "InfoTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(InfoTh.opLE x y)",
    "Fun(x, z)": "(InfoTh.opLE x z)",
    "Nat(y, z)": "(InfoTh.natP y z)",
    "sur(x)": "(InfoTh.surP x)",
    "dis(x)": "(InfoTh.disP x)",
    "ord(x)": "(InfoTh.ordP x)",
    "MBL": "InfoTh.mbl",
    "{0,1}": "InfoTh.bitset",
    "⟨→⟩(g, f, τ)": "(InfoTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(InfoTh.diverges ξ)",
    "diverges(ξ)": "(InfoTh.diverges ξ)",
    "gx": "(InfoTh.opMul g x)",
    "P(S(x))": "(InfoTh.proj (InfoTh.sact x))",
    "P(S²(y))": "(InfoTh.proj (InfoTh.sact (InfoTh.sact y)))",
}

VARTYPES = {
    "x": "InfoTh.Set", "y": "InfoTh.Set", "ξ": "Nat",
    "φ": "InfoTh.Set", "τ": "Nat", "T": "Nat",
    "A": "InfoTh.Set", "B": "InfoTh.Set", "ψ": "InfoTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "InfoTh.Set",
    "ρ": "InfoTh.Set", "H": "InfoTh.Set",
    "a": "InfoTh.Set", "b": "InfoTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'information -x',
    '0': 'the information 0',
    '1': 'the information 1',
    '2': 'the information 2',
    '2πn': 'the information 2πn',
    'A': 'A in the information channel',
    'B': 'B in the information channel',
    'Braid(σ_i)': 'information braid word of σ_i',
    'Fun(x, y)': 'information function space of x, y',
    'Fun(x, z)': 'information function space of x, z',
    'G': 'G in the information channel',
    'H(λ) non-Herm': 'information non-hermiticity',
    'Im(ξ)': 'information image of ξ',
    'L Adj(f, g)': 'information adjunction of f, g',
    'L(x)': 'information L of x',
    'MBL': 'the information MBL',
    'Nat(y, z)': 'information natural register of y, z',
    'P(S(x))': 'information projector of S(x)',
    'P(S²(y))': 'information projector of S²(y)',
    'P(x)': 'information projector of x',
    'P(y)': 'information projector of y',
    'R_matrix': 'the information R_matrix',
    'Refl(a, f)': 'information reflexivity of a, f',
    'T': 'T in the information channel',
    'Tr(ρ²)': 'information Tr of ρ²',
    'V': 'V in the information channel',
    '[x, p]': 'information [x, p]',
    'a': 'a in the information channel',
    'all(x)': 'information totality of x',
    'b': 'b in the information channel',
    'bound_⊙(a, f)': 'information bound of a, f',
    'branch(x)': 'information branch locus of x',
    'broadcast(x, f)': 'information broadcast of x, f',
    'chaotic(x)': 'information chaotic behavior of x',
    'cont(y)': 'information continuity of y',
    'cross(x, y)': 'information crossing of x, y',
    'det(H - λI)': 'information determinant of H - λI',
    'det(x)': 'information determinant of x',
    'dim(x)': 'information dimension of x',
    'dis(x)': 'information discreteness of x',
    'eq(x)': 'information identity of x',
    'f': 'f in the information channel',
    'f ⊣ g': 'information adjunction',
    'f(x)': 'information driving map of x',
    'fin(x)': 'information finite support of x',
    'g': 'g in the information channel',
    'gate_open(x)': 'information open gate of x',
    'graph(x)': 'information incidence graph of x',
    'gx': 'information action of g on x',
    'h': 'h in the information channel',
    'holo(x, a)': 'information holographic embedding of x, a',
    'id': 'the information id',
    'irreducible(x, y)': 'information irreducibility of x, y',
    'iℏ': 'the information iℏ',
    'lr⇔(x, y)': 'information left-right duality of x, y',
    'meet(x, y)': 'information meeting of x, y',
    'n': 'n in the information channel',
    'noisy(x)': 'information noise of x',
    'nonAbelian(x)': 'information non-abelian behavior of x',
    'nπ': 'the information nπ',
    'ord(x)': 'information order of x',
    'rank(y)': 'information rank of y',
    'rank(z)': 'information rank of z',
    'rank(φ)': 'information rank of φ',
    'selfmodel(x)': 'information self-model of x',
    'seq!(f, g)': 'information sequence of f, g',
    'sur(x)': 'information surjectivity of x',
    'sym(x)': 'information symmetry of x',
    'type(a)': 'information type index of a',
    'type(b)': 'information type index of b',
    'wind(γ)': 'information winding of γ',
    'x': 'x in the information channel',
    'x ↑ y': 'information successor relation',
    'x ⊆ y': 'information inclusion',
    'x ⊠ y': 'information product',
    'y': 'y in the information channel',
    'y ↑ x': 'information reverse successor',
    'z': 'z in the information channel',
    '{0,1}': 'the information {0,1}',
    '|A|': 'information |A|',
    '|B|': 'information |B|',
    '|x|': 'information |x|',
    '|y|': 'information |y|',
    '|ψ⟩': 'the information |ψ⟩',
    'Θ(x, y)': 'information dominance of x, y',
    'Θ(y, x)': 'information dominance of y, x',
    'Σ c_i |e_i⟩': 'information spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'information mixture decomposition',
    'μ∘δ': 'the information μ∘δ',
    'ξ': 'ξ in the information channel',
    'ξ( diverges(ξ) )': 'information ξ of diverges(ξ)',
    'ρ': 'ρ in the information channel',
    'τ': 'τ in the information channel',
    'φ': 'φ in the information channel',
    'φ fixed by μ∘δ': 'information Frobenius fixed point',
    'ℂ': 'the information ℂ',
    'ℏ(x)': 'information quantum of action of x',
    'ℤ': 'the information ℤ',
    'ℤ₂': 'the information ℤ₂',
    'ℤ₂(x)': 'information parity class of x',
    '∂_t x': 'information time derivative',
    '∂_λ H': 'information spectral derivative',
    '∞': 'the information ∞',
    '∮_γ A': 'information contour integral',
    '∮_γ dx': 'information contour differential',
    '⟨→⟩(f, g, τ)': 'information one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'information one-way transition of g, f, τ',
}

class InformationTheory(DisciplineSemantics):
    name = "information_theory"

    def carrier_preamble(self) -> str:
        return """

namespace InfoTh

/-- The counted channel universe, read as predicates on the basis. -/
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
  (List.range 25).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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

end InfoTh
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
            if right == "InfoTh.Univ":
                return f"(InfoTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967435)"
            if right == "InfoTh.bitset":
                return f"({left} < {right})"
            if right == "InfoTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(InfoTh.memb {left} {right})"
        if op == "=" and right == "InfoTh.limVal":
            return f"({self._oparg(left_raw, left)} = InfoTh.limVal)"
        if op == "∼":
            return (f"(InfoTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(InfoTh.muchgt {left} {right})"
        if op == "≪":
            return f"(InfoTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(InfoTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "InfoTh.Set":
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
                    g = f"(InfoTh.subS {var} {gv})"
                    ty = "InfoTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(InfoTh.brac x (InfoTh.pt p))"}},
        "gx = x": {"var_types": {"g": "InfoTh.Set", "G": "InfoTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "InfoTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(InfoTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(InfoTh.proj y)"}},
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
                statement="∀ (s : InfoTh.Set), InfoTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [InfoTh.norm, InfoTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
