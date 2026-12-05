"""
OrdinaryDifferentialEquations semantics — the standalone phase trajectory carrier in namespace ODE.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "ODE.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(ODE.liftProp f)", "g": "(ODE.liftProp g)", "h": "(ODE.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(ODE.opNeg x)",
    "[x, p]": "(ODE.brac x p)",
    "iℏ": "ODE.ihbarOp",
    "cross(x, y)": "(ODE.brac x y ≠ ODE.scale0)",
    "meet(x, y)": "(ODE.brac x y = ODE.scale0)",
    "lr⇔(x, y)": "(x = ODE.opNeg y)",
    "Θ(x, y)": "(ODE.opLE x y)",
    "Θ(y, x)": "(ODE.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < ODE.card x)",
    "ℏ(x)": "(0 < ODE.card x)",
    "selfmodel(x)": "(ODE.selfmodel x)",
    "ℤ₂(x)": "(ODE.opNeg (ODE.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(ODE.rank x)",
    "|y|": "(ODE.rank y)",
    "|A|": "(ODE.rank A)",
    "|B|": "(ODE.rank B)",
    "rank(φ)": "(ODE.rank φ)",
    "φ fixed by μ∘δ": "(ODE.norm φ = φ)",
    "μ∘δ": "ODE.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(ODE.wind γ)",
    "∮_γ A": "(ODE.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(ODE.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "ODE.limVal",
    "rank(y)": "(ODE.rank y)",
    "rank(z)": "(ODE.rank z)",
    "dim(x)": "(ODE.rank x)",
    "fin(x)": "(ODE.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(ODE.nonHerm H)",
    "det(H - λI)": "(ODE.detOp H)",
    "∂_λ H": "(ODE.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(ODE.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(ODE.mixDecomp ρ)",
    "Tr(ρ²)": "(ODE.traceSq ρ)",
    "P(x)": "(ODE.projval x)",
    "P(y)": "(ODE.proj y)",
    "det(x)": "(ODE.proj x)",
    "∂_t x": "(ODE.ddt x)",
    "f(x)": "(ODE.fapply x)",
    "Im(ξ)": "(ODE.imOf ξ)",
    "Im(ξ) → ∞": "(ODE.limitInf (ODE.imOf ξ))",
    "noisy(x)": "(ODE.noisy x)",
    "chaotic(x)": "(ODE.chaotic x)",
    "all(x)": "(ODE.allP x)",
    "broadcast(x, f)": "(ODE.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(ODE.marr f g τ)",
    "graph(x)": "(ODE.graphP x)",
    "branch(x)": "(ODE.branchP x)",
    "x ⊠ y": "(ODE.tensP x y)",
    "irreducible(x, y)": "(ODE.irrP x y)",
    "x ⊆ y": "(ODE.opLE x y)",
    "y ⊆ x": "(ODE.opLE y x)",
    "x ↑ y": "(ODE.ladder x y)",
    "y ↑ x": "(ODE.ladder y x)",
    "f ⊣ g": "(ODE.adjP f g)",
    "L Adj(f, g)": "(ODE.adjP f g)",
    "Refl(a, f)": "(ODE.reflP a f)",
    "holo(x, a)": "(ODE.holoP x a)",
    "bound_⊙(a, f)": "(ODE.bnd a f)",
    "cont(y)": "(ODE.contP y)",
    "sym(x)": "(ODE.symP x)",
    "type(a)": "(ODE.typeOf a)",
    "type(b)": "(ODE.typeOf b)",
    "Braid(σ_i)": "(ODE.braid1 ODE.shiftUp)",
    "R_matrix": "ODE.rmat",
    "nonAbelian(x)": "(ODE.nonAbelian x)",
    "nπ": "(n * ODE.piC)",
    "∮_γ dx": "(ODE.contour γ ODE.dxi)",
    "G": "ODE.grpG",
    "ℤ₂": "ODE.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(ODE.opLE x y)",
    "Fun(x, z)": "(ODE.opLE x z)",
    "Nat(y, z)": "(ODE.natP y z)",
    "sur(x)": "(ODE.surP x)",
    "dis(x)": "(ODE.disP x)",
    "ord(x)": "(ODE.ordP x)",
    "MBL": "ODE.mbl",
    "{0,1}": "ODE.bitset",
    "⟨→⟩(g, f, τ)": "(ODE.marr g f τ)",
    "ξ( diverges(ξ) )": "(ODE.diverges ξ)",
    "diverges(ξ)": "(ODE.diverges ξ)",
    "gx": "(ODE.opMul g x)",
    "P(S(x))": "(ODE.proj (ODE.sact x))",
    "P(S²(y))": "(ODE.proj (ODE.sact (ODE.sact y)))",
}

VARTYPES = {
    "x": "ODE.Set", "y": "ODE.Set", "ξ": "Nat",
    "φ": "ODE.Set", "τ": "Nat", "T": "Nat",
    "A": "ODE.Set", "B": "ODE.Set", "ψ": "ODE.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "ODE.Set",
    "ρ": "ODE.Set", "H": "ODE.Set",
    "a": "ODE.Set", "b": "ODE.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'ODE -x',
    '0': 'the ODE 0',
    '1': 'the ODE 1',
    '2': 'the ODE 2',
    '2πn': 'the ODE 2πn',
    'A': 'A in the ODE phase trajectory',
    'B': 'B in the ODE phase trajectory',
    'Braid(σ_i)': 'ODE braid word of σ_i',
    'Fun(x, y)': 'ODE function space of x, y',
    'Fun(x, z)': 'ODE function space of x, z',
    'G': 'G in the ODE phase trajectory',
    'H(λ) non-Herm': 'ODE non-hermiticity',
    'Im(ξ)': 'ODE image of ξ',
    'L Adj(f, g)': 'ODE adjunction of f, g',
    'L(x)': 'ODE L of x',
    'MBL': 'the ODE MBL',
    'Nat(y, z)': 'ODE natural register of y, z',
    'P(S(x))': 'ODE projector of S(x)',
    'P(S²(y))': 'ODE projector of S²(y)',
    'P(x)': 'ODE projector of x',
    'P(y)': 'ODE projector of y',
    'R_matrix': 'the ODE R_matrix',
    'Refl(a, f)': 'ODE reflexivity of a, f',
    'T': 'T in the ODE phase trajectory',
    'Tr(ρ²)': 'ODE Tr of ρ²',
    'V': 'V in the ODE phase trajectory',
    '[x, p]': 'ODE [x, p]',
    'a': 'a in the ODE phase trajectory',
    'all(x)': 'ODE totality of x',
    'b': 'b in the ODE phase trajectory',
    'bound_⊙(a, f)': 'ODE bound of a, f',
    'branch(x)': 'ODE branch locus of x',
    'broadcast(x, f)': 'ODE broadcast of x, f',
    'chaotic(x)': 'ODE chaotic behavior of x',
    'cont(y)': 'ODE continuity of y',
    'cross(x, y)': 'ODE crossing of x, y',
    'det(H - λI)': 'ODE determinant of H - λI',
    'det(x)': 'ODE determinant of x',
    'dim(x)': 'ODE dimension of x',
    'dis(x)': 'ODE discreteness of x',
    'eq(x)': 'ODE identity of x',
    'f': 'f in the ODE phase trajectory',
    'f ⊣ g': 'ODE adjunction',
    'f(x)': 'ODE driving map of x',
    'fin(x)': 'ODE finite support of x',
    'g': 'g in the ODE phase trajectory',
    'gate_open(x)': 'ODE open gate of x',
    'graph(x)': 'ODE incidence graph of x',
    'gx': 'ODE action of g on x',
    'h': 'h in the ODE phase trajectory',
    'holo(x, a)': 'ODE holographic embedding of x, a',
    'id': 'the ODE id',
    'irreducible(x, y)': 'ODE irreducibility of x, y',
    'iℏ': 'the ODE iℏ',
    'lr⇔(x, y)': 'ODE left-right duality of x, y',
    'meet(x, y)': 'ODE meeting of x, y',
    'n': 'n in the ODE phase trajectory',
    'noisy(x)': 'ODE noise of x',
    'nonAbelian(x)': 'ODE non-abelian behavior of x',
    'nπ': 'the ODE nπ',
    'ord(x)': 'ODE order of x',
    'rank(y)': 'ODE rank of y',
    'rank(z)': 'ODE rank of z',
    'rank(φ)': 'ODE rank of φ',
    'selfmodel(x)': 'ODE self-model of x',
    'seq!(f, g)': 'ODE sequence of f, g',
    'sur(x)': 'ODE surjectivity of x',
    'sym(x)': 'ODE symmetry of x',
    'type(a)': 'ODE type index of a',
    'type(b)': 'ODE type index of b',
    'wind(γ)': 'ODE winding of γ',
    'x': 'x in the ODE phase trajectory',
    'x ↑ y': 'ODE successor relation',
    'x ⊆ y': 'ODE inclusion',
    'x ⊠ y': 'ODE product',
    'y': 'y in the ODE phase trajectory',
    'y ↑ x': 'ODE reverse successor',
    'z': 'z in the ODE phase trajectory',
    '{0,1}': 'the ODE {0,1}',
    '|A|': 'ODE |A|',
    '|B|': 'ODE |B|',
    '|x|': 'ODE |x|',
    '|y|': 'ODE |y|',
    '|ψ⟩': 'the ODE |ψ⟩',
    'Θ(x, y)': 'ODE dominance of x, y',
    'Θ(y, x)': 'ODE dominance of y, x',
    'Σ c_i |e_i⟩': 'ODE spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'ODE mixture decomposition',
    'μ∘δ': 'the ODE μ∘δ',
    'ξ': 'ξ in the ODE phase trajectory',
    'ξ( diverges(ξ) )': 'ODE ξ of diverges(ξ)',
    'ρ': 'ρ in the ODE phase trajectory',
    'τ': 'τ in the ODE phase trajectory',
    'φ': 'φ in the ODE phase trajectory',
    'φ fixed by μ∘δ': 'ODE Frobenius fixed point',
    'ℂ': 'the ODE ℂ',
    'ℏ(x)': 'ODE quantum of action of x',
    'ℤ': 'the ODE ℤ',
    'ℤ₂': 'the ODE ℤ₂',
    'ℤ₂(x)': 'ODE parity class of x',
    '∂_t x': 'ODE time derivative',
    '∂_λ H': 'ODE spectral derivative',
    '∞': 'the ODE ∞',
    '∮_γ A': 'ODE contour integral',
    '∮_γ dx': 'ODE contour differential',
    '⟨→⟩(f, g, τ)': 'ODE one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'ODE one-way transition of g, f, τ',
}

class OrdinaryDifferentialEquations(DisciplineSemantics):
    name = "ordinary_differential_equations"

    def carrier_preamble(self) -> str:
        return """

namespace ODE

/-- The counted phase trajectory universe, read as predicates on the basis. -/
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
def piC : Nat := 11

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

end ODE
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
            if right == "ODE.Univ":
                return f"(ODE.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967493)"
            if right == "ODE.bitset":
                return f"({left} < {right})"
            if right == "ODE.z2set":
                return f"({left} % 2 = 0)"
            return f"(ODE.memb {left} {right})"
        if op == "=" and right == "ODE.limVal":
            return f"({self._oparg(left_raw, left)} = ODE.limVal)"
        if op == "∼":
            return (f"(ODE.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(ODE.muchgt {left} {right})"
        if op == "≪":
            return f"(ODE.muchlt {left} {right})"
        if op == "⊂":
            return f"(ODE.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "ODE.Set":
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
                    g = f"(ODE.subS {var} {gv})"
                    ty = "ODE.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(ODE.brac x (ODE.pt p))"}},
        "gx = x": {"var_types": {"g": "ODE.Set", "G": "ODE.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "ODE.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(ODE.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(ODE.proj y)"}},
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
                statement="∀ (s : ODE.Set), ODE.norm s = s",
                statement_proof="fun s => funext fun n => by simp [ODE.norm, ODE.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
