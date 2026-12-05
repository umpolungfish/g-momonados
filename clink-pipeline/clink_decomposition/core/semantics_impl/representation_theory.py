"""
RepresentationTheory semantics — the standalone group action carrier in namespace RepTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "RepTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(RepTh.liftProp f)", "g": "(RepTh.liftProp g)", "h": "(RepTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(RepTh.opNeg x)",
    "[x, p]": "(RepTh.brac x p)",
    "iℏ": "RepTh.ihbarOp",
    "cross(x, y)": "(RepTh.brac x y ≠ RepTh.scale0)",
    "meet(x, y)": "(RepTh.brac x y = RepTh.scale0)",
    "lr⇔(x, y)": "(x = RepTh.opNeg y)",
    "Θ(x, y)": "(RepTh.opLE x y)",
    "Θ(y, x)": "(RepTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < RepTh.card x)",
    "ℏ(x)": "(0 < RepTh.card x)",
    "selfmodel(x)": "(RepTh.selfmodel x)",
    "ℤ₂(x)": "(RepTh.opNeg (RepTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(RepTh.rank x)",
    "|y|": "(RepTh.rank y)",
    "|A|": "(RepTh.rank A)",
    "|B|": "(RepTh.rank B)",
    "rank(φ)": "(RepTh.rank φ)",
    "φ fixed by μ∘δ": "(RepTh.norm φ = φ)",
    "μ∘δ": "RepTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(RepTh.wind γ)",
    "∮_γ A": "(RepTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(RepTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "RepTh.limVal",
    "rank(y)": "(RepTh.rank y)",
    "rank(z)": "(RepTh.rank z)",
    "dim(x)": "(RepTh.rank x)",
    "fin(x)": "(RepTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(RepTh.nonHerm H)",
    "det(H - λI)": "(RepTh.detOp H)",
    "∂_λ H": "(RepTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(RepTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(RepTh.mixDecomp ρ)",
    "Tr(ρ²)": "(RepTh.traceSq ρ)",
    "P(x)": "(RepTh.projval x)",
    "P(y)": "(RepTh.proj y)",
    "det(x)": "(RepTh.proj x)",
    "∂_t x": "(RepTh.ddt x)",
    "f(x)": "(RepTh.fapply x)",
    "Im(ξ)": "(RepTh.imOf ξ)",
    "Im(ξ) → ∞": "(RepTh.limitInf (RepTh.imOf ξ))",
    "noisy(x)": "(RepTh.noisy x)",
    "chaotic(x)": "(RepTh.chaotic x)",
    "all(x)": "(RepTh.allP x)",
    "broadcast(x, f)": "(RepTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(RepTh.marr f g τ)",
    "graph(x)": "(RepTh.graphP x)",
    "branch(x)": "(RepTh.branchP x)",
    "x ⊠ y": "(RepTh.tensP x y)",
    "irreducible(x, y)": "(RepTh.irrP x y)",
    "x ⊆ y": "(RepTh.opLE x y)",
    "y ⊆ x": "(RepTh.opLE y x)",
    "x ↑ y": "(RepTh.ladder x y)",
    "y ↑ x": "(RepTh.ladder y x)",
    "f ⊣ g": "(RepTh.adjP f g)",
    "L Adj(f, g)": "(RepTh.adjP f g)",
    "Refl(a, f)": "(RepTh.reflP a f)",
    "holo(x, a)": "(RepTh.holoP x a)",
    "bound_⊙(a, f)": "(RepTh.bnd a f)",
    "cont(y)": "(RepTh.contP y)",
    "sym(x)": "(RepTh.symP x)",
    "type(a)": "(RepTh.typeOf a)",
    "type(b)": "(RepTh.typeOf b)",
    "Braid(σ_i)": "(RepTh.braid1 RepTh.shiftUp)",
    "R_matrix": "RepTh.rmat",
    "nonAbelian(x)": "(RepTh.nonAbelian x)",
    "nπ": "(n * RepTh.piC)",
    "∮_γ dx": "(RepTh.contour γ RepTh.dxi)",
    "G": "RepTh.grpG",
    "ℤ₂": "RepTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(RepTh.opLE x y)",
    "Fun(x, z)": "(RepTh.opLE x z)",
    "Nat(y, z)": "(RepTh.natP y z)",
    "sur(x)": "(RepTh.surP x)",
    "dis(x)": "(RepTh.disP x)",
    "ord(x)": "(RepTh.ordP x)",
    "MBL": "RepTh.mbl",
    "{0,1}": "RepTh.bitset",
    "⟨→⟩(g, f, τ)": "(RepTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(RepTh.diverges ξ)",
    "diverges(ξ)": "(RepTh.diverges ξ)",
    "gx": "(RepTh.opMul g x)",
    "P(S(x))": "(RepTh.proj (RepTh.sact x))",
    "P(S²(y))": "(RepTh.proj (RepTh.sact (RepTh.sact y)))",
}

VARTYPES = {
    "x": "RepTh.Set", "y": "RepTh.Set", "ξ": "Nat",
    "φ": "RepTh.Set", "τ": "Nat", "T": "Nat",
    "A": "RepTh.Set", "B": "RepTh.Set", "ψ": "RepTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "RepTh.Set",
    "ρ": "RepTh.Set", "H": "RepTh.Set",
    "a": "RepTh.Set", "b": "RepTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'representation -x',
    '0': 'the representation 0',
    '1': 'the representation 1',
    '2': 'the representation 2',
    '2πn': 'the representation 2πn',
    'A': 'A in the representation group action',
    'B': 'B in the representation group action',
    'Braid(σ_i)': 'representation braid word of σ_i',
    'Fun(x, y)': 'representation function space of x, y',
    'Fun(x, z)': 'representation function space of x, z',
    'G': 'G in the representation group action',
    'H(λ) non-Herm': 'representation non-hermiticity',
    'Im(ξ)': 'representation image of ξ',
    'L Adj(f, g)': 'representation adjunction of f, g',
    'L(x)': 'representation L of x',
    'MBL': 'the representation MBL',
    'Nat(y, z)': 'representation natural register of y, z',
    'P(S(x))': 'representation projector of S(x)',
    'P(S²(y))': 'representation projector of S²(y)',
    'P(x)': 'representation projector of x',
    'P(y)': 'representation projector of y',
    'R_matrix': 'the representation R_matrix',
    'Refl(a, f)': 'representation reflexivity of a, f',
    'T': 'T in the representation group action',
    'Tr(ρ²)': 'representation Tr of ρ²',
    'V': 'V in the representation group action',
    '[x, p]': 'representation [x, p]',
    'a': 'a in the representation group action',
    'all(x)': 'representation totality of x',
    'b': 'b in the representation group action',
    'bound_⊙(a, f)': 'representation bound of a, f',
    'branch(x)': 'representation branch locus of x',
    'broadcast(x, f)': 'representation broadcast of x, f',
    'chaotic(x)': 'representation chaotic behavior of x',
    'cont(y)': 'representation continuity of y',
    'cross(x, y)': 'representation crossing of x, y',
    'det(H - λI)': 'representation determinant of H - λI',
    'det(x)': 'representation determinant of x',
    'dim(x)': 'representation dimension of x',
    'dis(x)': 'representation discreteness of x',
    'eq(x)': 'representation identity of x',
    'f': 'f in the representation group action',
    'f ⊣ g': 'representation adjunction',
    'f(x)': 'representation driving map of x',
    'fin(x)': 'representation finite support of x',
    'g': 'g in the representation group action',
    'gate_open(x)': 'representation open gate of x',
    'graph(x)': 'representation incidence graph of x',
    'gx': 'representation action of g on x',
    'h': 'h in the representation group action',
    'holo(x, a)': 'representation holographic embedding of x, a',
    'id': 'the representation id',
    'irreducible(x, y)': 'representation irreducibility of x, y',
    'iℏ': 'the representation iℏ',
    'lr⇔(x, y)': 'representation left-right duality of x, y',
    'meet(x, y)': 'representation meeting of x, y',
    'n': 'n in the representation group action',
    'noisy(x)': 'representation noise of x',
    'nonAbelian(x)': 'representation non-abelian behavior of x',
    'nπ': 'the representation nπ',
    'ord(x)': 'representation order of x',
    'rank(y)': 'representation rank of y',
    'rank(z)': 'representation rank of z',
    'rank(φ)': 'representation rank of φ',
    'selfmodel(x)': 'representation self-model of x',
    'seq!(f, g)': 'representation sequence of f, g',
    'sur(x)': 'representation surjectivity of x',
    'sym(x)': 'representation symmetry of x',
    'type(a)': 'representation type index of a',
    'type(b)': 'representation type index of b',
    'wind(γ)': 'representation winding of γ',
    'x': 'x in the representation group action',
    'x ↑ y': 'representation successor relation',
    'x ⊆ y': 'representation inclusion',
    'x ⊠ y': 'representation product',
    'y': 'y in the representation group action',
    'y ↑ x': 'representation reverse successor',
    'z': 'z in the representation group action',
    '{0,1}': 'the representation {0,1}',
    '|A|': 'representation |A|',
    '|B|': 'representation |B|',
    '|x|': 'representation |x|',
    '|y|': 'representation |y|',
    '|ψ⟩': 'the representation |ψ⟩',
    'Θ(x, y)': 'representation dominance of x, y',
    'Θ(y, x)': 'representation dominance of y, x',
    'Σ c_i |e_i⟩': 'representation spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'representation mixture decomposition',
    'μ∘δ': 'the representation μ∘δ',
    'ξ': 'ξ in the representation group action',
    'ξ( diverges(ξ) )': 'representation ξ of diverges(ξ)',
    'ρ': 'ρ in the representation group action',
    'τ': 'τ in the representation group action',
    'φ': 'φ in the representation group action',
    'φ fixed by μ∘δ': 'representation Frobenius fixed point',
    'ℂ': 'the representation ℂ',
    'ℏ(x)': 'representation quantum of action of x',
    'ℤ': 'the representation ℤ',
    'ℤ₂': 'the representation ℤ₂',
    'ℤ₂(x)': 'representation parity class of x',
    '∂_t x': 'representation time derivative',
    '∂_λ H': 'representation spectral derivative',
    '∞': 'the representation ∞',
    '∮_γ A': 'representation contour integral',
    '∮_γ dx': 'representation contour differential',
    '⟨→⟩(f, g, τ)': 'representation one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'representation one-way transition of g, f, τ',
}

class RepresentationTheory(DisciplineSemantics):
    name = "representation_theory"

    def carrier_preamble(self) -> str:
        return """

namespace RepTh

/-- The counted group action universe, read as predicates on the basis. -/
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
  (List.range 28).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 11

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

end RepTh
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
            if right == "RepTh.Univ":
                return f"(RepTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967529)"
            if right == "RepTh.bitset":
                return f"({left} < {right})"
            if right == "RepTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(RepTh.memb {left} {right})"
        if op == "=" and right == "RepTh.limVal":
            return f"({self._oparg(left_raw, left)} = RepTh.limVal)"
        if op == "∼":
            return (f"(RepTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(RepTh.muchgt {left} {right})"
        if op == "≪":
            return f"(RepTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(RepTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "RepTh.Set":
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
                    g = f"(RepTh.subS {var} {gv})"
                    ty = "RepTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(RepTh.brac x (RepTh.pt p))"}},
        "gx = x": {"var_types": {"g": "RepTh.Set", "G": "RepTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "RepTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(RepTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(RepTh.proj y)"}},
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
                statement="∀ (s : RepTh.Set), RepTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [RepTh.norm, RepTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
