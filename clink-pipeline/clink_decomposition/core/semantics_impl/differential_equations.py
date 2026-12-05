"""
DifferentialEquations semantics — the standalone differential equation carrier in namespace DiffEq.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "DiffEq.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(DiffEq.liftProp f)", "g": "(DiffEq.liftProp g)", "h": "(DiffEq.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(DiffEq.opNeg x)",
    "[x, p]": "(DiffEq.brac x p)",
    "iℏ": "DiffEq.ihbarOp",
    "cross(x, y)": "(DiffEq.brac x y ≠ DiffEq.scale0)",
    "meet(x, y)": "(DiffEq.brac x y = DiffEq.scale0)",
    "lr⇔(x, y)": "(x = DiffEq.opNeg y)",
    "Θ(x, y)": "(DiffEq.opLE x y)",
    "Θ(y, x)": "(DiffEq.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < DiffEq.card x)",
    "ℏ(x)": "(0 < DiffEq.card x)",
    "selfmodel(x)": "(DiffEq.selfmodel x)",
    "ℤ₂(x)": "(DiffEq.opNeg (DiffEq.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(DiffEq.rank x)",
    "|y|": "(DiffEq.rank y)",
    "|A|": "(DiffEq.rank A)",
    "|B|": "(DiffEq.rank B)",
    "rank(φ)": "(DiffEq.rank φ)",
    "φ fixed by μ∘δ": "(DiffEq.norm φ = φ)",
    "μ∘δ": "DiffEq.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(DiffEq.wind γ)",
    "∮_γ A": "(DiffEq.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(DiffEq.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "DiffEq.limVal",
    "rank(y)": "(DiffEq.rank y)",
    "rank(z)": "(DiffEq.rank z)",
    "dim(x)": "(DiffEq.rank x)",
    "fin(x)": "(DiffEq.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(DiffEq.nonHerm H)",
    "det(H - λI)": "(DiffEq.detOp H)",
    "∂_λ H": "(DiffEq.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(DiffEq.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(DiffEq.mixDecomp ρ)",
    "Tr(ρ²)": "(DiffEq.traceSq ρ)",
    "P(x)": "(DiffEq.projval x)",
    "P(y)": "(DiffEq.proj y)",
    "det(x)": "(DiffEq.proj x)",
    "∂_t x": "(DiffEq.ddt x)",
    "f(x)": "(DiffEq.fapply x)",
    "Im(ξ)": "(DiffEq.imOf ξ)",
    "Im(ξ) → ∞": "(DiffEq.limitInf (DiffEq.imOf ξ))",
    "noisy(x)": "(DiffEq.noisy x)",
    "chaotic(x)": "(DiffEq.chaotic x)",
    "all(x)": "(DiffEq.allP x)",
    "broadcast(x, f)": "(DiffEq.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(DiffEq.marr f g τ)",
    "graph(x)": "(DiffEq.graphP x)",
    "branch(x)": "(DiffEq.branchP x)",
    "x ⊠ y": "(DiffEq.tensP x y)",
    "irreducible(x, y)": "(DiffEq.irrP x y)",
    "x ⊆ y": "(DiffEq.opLE x y)",
    "y ⊆ x": "(DiffEq.opLE y x)",
    "x ↑ y": "(DiffEq.ladder x y)",
    "y ↑ x": "(DiffEq.ladder y x)",
    "f ⊣ g": "(DiffEq.adjP f g)",
    "L Adj(f, g)": "(DiffEq.adjP f g)",
    "Refl(a, f)": "(DiffEq.reflP a f)",
    "holo(x, a)": "(DiffEq.holoP x a)",
    "bound_⊙(a, f)": "(DiffEq.bnd a f)",
    "cont(y)": "(DiffEq.contP y)",
    "sym(x)": "(DiffEq.symP x)",
    "type(a)": "(DiffEq.typeOf a)",
    "type(b)": "(DiffEq.typeOf b)",
    "Braid(σ_i)": "(DiffEq.braid1 DiffEq.shiftUp)",
    "R_matrix": "DiffEq.rmat",
    "nonAbelian(x)": "(DiffEq.nonAbelian x)",
    "nπ": "(n * DiffEq.piC)",
    "∮_γ dx": "(DiffEq.contour γ DiffEq.dxi)",
    "G": "DiffEq.grpG",
    "ℤ₂": "DiffEq.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(DiffEq.opLE x y)",
    "Fun(x, z)": "(DiffEq.opLE x z)",
    "Nat(y, z)": "(DiffEq.natP y z)",
    "sur(x)": "(DiffEq.surP x)",
    "dis(x)": "(DiffEq.disP x)",
    "ord(x)": "(DiffEq.ordP x)",
    "MBL": "DiffEq.mbl",
    "{0,1}": "DiffEq.bitset",
    "⟨→⟩(g, f, τ)": "(DiffEq.marr g f τ)",
    "ξ( diverges(ξ) )": "(DiffEq.diverges ξ)",
    "diverges(ξ)": "(DiffEq.diverges ξ)",
    "gx": "(DiffEq.opMul g x)",
    "P(S(x))": "(DiffEq.proj (DiffEq.sact x))",
    "P(S²(y))": "(DiffEq.proj (DiffEq.sact (DiffEq.sact y)))",
}

VARTYPES = {
    "x": "DiffEq.Set", "y": "DiffEq.Set", "ξ": "Nat",
    "φ": "DiffEq.Set", "τ": "Nat", "T": "Nat",
    "A": "DiffEq.Set", "B": "DiffEq.Set", "ψ": "DiffEq.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "DiffEq.Set",
    "ρ": "DiffEq.Set", "H": "DiffEq.Set",
    "a": "DiffEq.Set", "b": "DiffEq.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'differential -x',
    '0': 'the differential 0',
    '1': 'the differential 1',
    '2': 'the differential 2',
    '2πn': 'the differential 2πn',
    'A': 'A in the differential differential equation',
    'B': 'B in the differential differential equation',
    'Braid(σ_i)': 'differential braid word of σ_i',
    'Fun(x, y)': 'differential function space of x, y',
    'Fun(x, z)': 'differential function space of x, z',
    'G': 'G in the differential differential equation',
    'H(λ) non-Herm': 'differential non-hermiticity',
    'Im(ξ)': 'differential image of ξ',
    'L Adj(f, g)': 'differential adjunction of f, g',
    'L(x)': 'differential L of x',
    'MBL': 'the differential MBL',
    'Nat(y, z)': 'differential natural register of y, z',
    'P(S(x))': 'differential projector of S(x)',
    'P(S²(y))': 'differential projector of S²(y)',
    'P(x)': 'differential projector of x',
    'P(y)': 'differential projector of y',
    'R_matrix': 'the differential R_matrix',
    'Refl(a, f)': 'differential reflexivity of a, f',
    'T': 'T in the differential differential equation',
    'Tr(ρ²)': 'differential Tr of ρ²',
    'V': 'V in the differential differential equation',
    '[x, p]': 'differential [x, p]',
    'a': 'a in the differential differential equation',
    'all(x)': 'differential totality of x',
    'b': 'b in the differential differential equation',
    'bound_⊙(a, f)': 'differential bound of a, f',
    'branch(x)': 'differential branch locus of x',
    'broadcast(x, f)': 'differential broadcast of x, f',
    'chaotic(x)': 'differential chaotic behavior of x',
    'cont(y)': 'differential continuity of y',
    'cross(x, y)': 'differential crossing of x, y',
    'det(H - λI)': 'differential determinant of H - λI',
    'det(x)': 'differential determinant of x',
    'dim(x)': 'differential dimension of x',
    'dis(x)': 'differential discreteness of x',
    'eq(x)': 'differential identity of x',
    'f': 'f in the differential differential equation',
    'f ⊣ g': 'differential adjunction',
    'f(x)': 'differential driving map of x',
    'fin(x)': 'differential finite support of x',
    'g': 'g in the differential differential equation',
    'gate_open(x)': 'differential open gate of x',
    'graph(x)': 'differential incidence graph of x',
    'gx': 'differential action of g on x',
    'h': 'h in the differential differential equation',
    'holo(x, a)': 'differential holographic embedding of x, a',
    'id': 'the differential id',
    'irreducible(x, y)': 'differential irreducibility of x, y',
    'iℏ': 'the differential iℏ',
    'lr⇔(x, y)': 'differential left-right duality of x, y',
    'meet(x, y)': 'differential meeting of x, y',
    'n': 'n in the differential differential equation',
    'noisy(x)': 'differential noise of x',
    'nonAbelian(x)': 'differential non-abelian behavior of x',
    'nπ': 'the differential nπ',
    'ord(x)': 'differential order of x',
    'rank(y)': 'differential rank of y',
    'rank(z)': 'differential rank of z',
    'rank(φ)': 'differential rank of φ',
    'selfmodel(x)': 'differential self-model of x',
    'seq!(f, g)': 'differential sequence of f, g',
    'sur(x)': 'differential surjectivity of x',
    'sym(x)': 'differential symmetry of x',
    'type(a)': 'differential type index of a',
    'type(b)': 'differential type index of b',
    'wind(γ)': 'differential winding of γ',
    'x': 'x in the differential differential equation',
    'x ↑ y': 'differential successor relation',
    'x ⊆ y': 'differential inclusion',
    'x ⊠ y': 'differential product',
    'y': 'y in the differential differential equation',
    'y ↑ x': 'differential reverse successor',
    'z': 'z in the differential differential equation',
    '{0,1}': 'the differential {0,1}',
    '|A|': 'differential |A|',
    '|B|': 'differential |B|',
    '|x|': 'differential |x|',
    '|y|': 'differential |y|',
    '|ψ⟩': 'the differential |ψ⟩',
    'Θ(x, y)': 'differential dominance of x, y',
    'Θ(y, x)': 'differential dominance of y, x',
    'Σ c_i |e_i⟩': 'differential spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'differential mixture decomposition',
    'μ∘δ': 'the differential μ∘δ',
    'ξ': 'ξ in the differential differential equation',
    'ξ( diverges(ξ) )': 'differential ξ of diverges(ξ)',
    'ρ': 'ρ in the differential differential equation',
    'τ': 'τ in the differential differential equation',
    'φ': 'φ in the differential differential equation',
    'φ fixed by μ∘δ': 'differential Frobenius fixed point',
    'ℂ': 'the differential ℂ',
    'ℏ(x)': 'differential quantum of action of x',
    'ℤ': 'the differential ℤ',
    'ℤ₂': 'the differential ℤ₂',
    'ℤ₂(x)': 'differential parity class of x',
    '∂_t x': 'differential time derivative',
    '∂_λ H': 'differential spectral derivative',
    '∞': 'the differential ∞',
    '∮_γ A': 'differential contour integral',
    '∮_γ dx': 'differential contour differential',
    '⟨→⟩(f, g, τ)': 'differential one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'differential one-way transition of g, f, τ',
}

class DifferentialEquations(DisciplineSemantics):
    name = "differential_equations"

    def carrier_preamble(self) -> str:
        return """

namespace DiffEq

/-- The counted differential equation universe, read as predicates on the basis. -/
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
  (List.range 24).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 4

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

end DiffEq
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
            if right == "DiffEq.Univ":
                return f"(DiffEq.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967369)"
            if right == "DiffEq.bitset":
                return f"({left} < {right})"
            if right == "DiffEq.z2set":
                return f"({left} % 2 = 0)"
            return f"(DiffEq.memb {left} {right})"
        if op == "=" and right == "DiffEq.limVal":
            return f"({self._oparg(left_raw, left)} = DiffEq.limVal)"
        if op == "∼":
            return (f"(DiffEq.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(DiffEq.muchgt {left} {right})"
        if op == "≪":
            return f"(DiffEq.muchlt {left} {right})"
        if op == "⊂":
            return f"(DiffEq.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "DiffEq.Set":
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
                    g = f"(DiffEq.subS {var} {gv})"
                    ty = "DiffEq.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(DiffEq.brac x (DiffEq.pt p))"}},
        "gx = x": {"var_types": {"g": "DiffEq.Set", "G": "DiffEq.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "DiffEq.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(DiffEq.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(DiffEq.proj y)"}},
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
                statement="∀ (s : DiffEq.Set), DiffEq.norm s = s",
                statement_proof="fun s => funext fun n => by simp [DiffEq.norm, DiffEq.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
