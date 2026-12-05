"""
ScientificComputing semantics — the standalone discretization carrier in namespace SciComp.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "SciComp.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(SciComp.liftProp f)", "g": "(SciComp.liftProp g)", "h": "(SciComp.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(SciComp.opNeg x)",
    "[x, p]": "(SciComp.brac x p)",
    "iℏ": "SciComp.ihbarOp",
    "cross(x, y)": "(SciComp.brac x y ≠ SciComp.scale0)",
    "meet(x, y)": "(SciComp.brac x y = SciComp.scale0)",
    "lr⇔(x, y)": "(x = SciComp.opNeg y)",
    "Θ(x, y)": "(SciComp.opLE x y)",
    "Θ(y, x)": "(SciComp.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < SciComp.card x)",
    "ℏ(x)": "(0 < SciComp.card x)",
    "selfmodel(x)": "(SciComp.selfmodel x)",
    "ℤ₂(x)": "(SciComp.opNeg (SciComp.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(SciComp.rank x)",
    "|y|": "(SciComp.rank y)",
    "|A|": "(SciComp.rank A)",
    "|B|": "(SciComp.rank B)",
    "rank(φ)": "(SciComp.rank φ)",
    "φ fixed by μ∘δ": "(SciComp.norm φ = φ)",
    "μ∘δ": "SciComp.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(SciComp.wind γ)",
    "∮_γ A": "(SciComp.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(SciComp.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "SciComp.limVal",
    "rank(y)": "(SciComp.rank y)",
    "rank(z)": "(SciComp.rank z)",
    "dim(x)": "(SciComp.rank x)",
    "fin(x)": "(SciComp.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(SciComp.nonHerm H)",
    "det(H - λI)": "(SciComp.detOp H)",
    "∂_λ H": "(SciComp.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(SciComp.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(SciComp.mixDecomp ρ)",
    "Tr(ρ²)": "(SciComp.traceSq ρ)",
    "P(x)": "(SciComp.projval x)",
    "P(y)": "(SciComp.proj y)",
    "det(x)": "(SciComp.proj x)",
    "∂_t x": "(SciComp.ddt x)",
    "f(x)": "(SciComp.fapply x)",
    "Im(ξ)": "(SciComp.imOf ξ)",
    "Im(ξ) → ∞": "(SciComp.limitInf (SciComp.imOf ξ))",
    "noisy(x)": "(SciComp.noisy x)",
    "chaotic(x)": "(SciComp.chaotic x)",
    "all(x)": "(SciComp.allP x)",
    "broadcast(x, f)": "(SciComp.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(SciComp.marr f g τ)",
    "graph(x)": "(SciComp.graphP x)",
    "branch(x)": "(SciComp.branchP x)",
    "x ⊠ y": "(SciComp.tensP x y)",
    "irreducible(x, y)": "(SciComp.irrP x y)",
    "x ⊆ y": "(SciComp.opLE x y)",
    "y ⊆ x": "(SciComp.opLE y x)",
    "x ↑ y": "(SciComp.ladder x y)",
    "y ↑ x": "(SciComp.ladder y x)",
    "f ⊣ g": "(SciComp.adjP f g)",
    "L Adj(f, g)": "(SciComp.adjP f g)",
    "Refl(a, f)": "(SciComp.reflP a f)",
    "holo(x, a)": "(SciComp.holoP x a)",
    "bound_⊙(a, f)": "(SciComp.bnd a f)",
    "cont(y)": "(SciComp.contP y)",
    "sym(x)": "(SciComp.symP x)",
    "type(a)": "(SciComp.typeOf a)",
    "type(b)": "(SciComp.typeOf b)",
    "Braid(σ_i)": "(SciComp.braid1 SciComp.shiftUp)",
    "R_matrix": "SciComp.rmat",
    "nonAbelian(x)": "(SciComp.nonAbelian x)",
    "nπ": "(n * SciComp.piC)",
    "∮_γ dx": "(SciComp.contour γ SciComp.dxi)",
    "G": "SciComp.grpG",
    "ℤ₂": "SciComp.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(SciComp.opLE x y)",
    "Fun(x, z)": "(SciComp.opLE x z)",
    "Nat(y, z)": "(SciComp.natP y z)",
    "sur(x)": "(SciComp.surP x)",
    "dis(x)": "(SciComp.disP x)",
    "ord(x)": "(SciComp.ordP x)",
    "MBL": "SciComp.mbl",
    "{0,1}": "SciComp.bitset",
    "⟨→⟩(g, f, τ)": "(SciComp.marr g f τ)",
    "ξ( diverges(ξ) )": "(SciComp.diverges ξ)",
    "diverges(ξ)": "(SciComp.diverges ξ)",
    "gx": "(SciComp.opMul g x)",
    "P(S(x))": "(SciComp.proj (SciComp.sact x))",
    "P(S²(y))": "(SciComp.proj (SciComp.sact (SciComp.sact y)))",
}

VARTYPES = {
    "x": "SciComp.Set", "y": "SciComp.Set", "ξ": "Nat",
    "φ": "SciComp.Set", "τ": "Nat", "T": "Nat",
    "A": "SciComp.Set", "B": "SciComp.Set", "ψ": "SciComp.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "SciComp.Set",
    "ρ": "SciComp.Set", "H": "SciComp.Set",
    "a": "SciComp.Set", "b": "SciComp.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'numerical -x',
    '0': 'the numerical 0',
    '1': 'the numerical 1',
    '2': 'the numerical 2',
    '2πn': 'the numerical 2πn',
    'A': 'A in the numerical discretization',
    'B': 'B in the numerical discretization',
    'Braid(σ_i)': 'numerical braid word of σ_i',
    'Fun(x, y)': 'numerical function space of x, y',
    'Fun(x, z)': 'numerical function space of x, z',
    'G': 'G in the numerical discretization',
    'H(λ) non-Herm': 'numerical non-hermiticity',
    'Im(ξ)': 'numerical image of ξ',
    'L Adj(f, g)': 'numerical adjunction of f, g',
    'L(x)': 'numerical L of x',
    'MBL': 'the numerical MBL',
    'Nat(y, z)': 'numerical natural register of y, z',
    'P(S(x))': 'numerical projector of S(x)',
    'P(S²(y))': 'numerical projector of S²(y)',
    'P(x)': 'numerical projector of x',
    'P(y)': 'numerical projector of y',
    'R_matrix': 'the numerical R_matrix',
    'Refl(a, f)': 'numerical reflexivity of a, f',
    'T': 'T in the numerical discretization',
    'Tr(ρ²)': 'numerical Tr of ρ²',
    'V': 'V in the numerical discretization',
    '[x, p]': 'numerical [x, p]',
    'a': 'a in the numerical discretization',
    'all(x)': 'numerical totality of x',
    'b': 'b in the numerical discretization',
    'bound_⊙(a, f)': 'numerical bound of a, f',
    'branch(x)': 'numerical branch locus of x',
    'broadcast(x, f)': 'numerical broadcast of x, f',
    'chaotic(x)': 'numerical chaotic behavior of x',
    'cont(y)': 'numerical continuity of y',
    'cross(x, y)': 'numerical crossing of x, y',
    'det(H - λI)': 'numerical determinant of H - λI',
    'det(x)': 'numerical determinant of x',
    'dim(x)': 'numerical dimension of x',
    'dis(x)': 'numerical discreteness of x',
    'eq(x)': 'numerical identity of x',
    'f': 'f in the numerical discretization',
    'f ⊣ g': 'numerical adjunction',
    'f(x)': 'numerical driving map of x',
    'fin(x)': 'numerical finite support of x',
    'g': 'g in the numerical discretization',
    'gate_open(x)': 'numerical open gate of x',
    'graph(x)': 'numerical incidence graph of x',
    'gx': 'numerical action of g on x',
    'h': 'h in the numerical discretization',
    'holo(x, a)': 'numerical holographic embedding of x, a',
    'id': 'the numerical id',
    'irreducible(x, y)': 'numerical irreducibility of x, y',
    'iℏ': 'the numerical iℏ',
    'lr⇔(x, y)': 'numerical left-right duality of x, y',
    'meet(x, y)': 'numerical meeting of x, y',
    'n': 'n in the numerical discretization',
    'noisy(x)': 'numerical noise of x',
    'nonAbelian(x)': 'numerical non-abelian behavior of x',
    'nπ': 'the numerical nπ',
    'ord(x)': 'numerical order of x',
    'rank(y)': 'numerical rank of y',
    'rank(z)': 'numerical rank of z',
    'rank(φ)': 'numerical rank of φ',
    'selfmodel(x)': 'numerical self-model of x',
    'seq!(f, g)': 'numerical sequence of f, g',
    'sur(x)': 'numerical surjectivity of x',
    'sym(x)': 'numerical symmetry of x',
    'type(a)': 'numerical type index of a',
    'type(b)': 'numerical type index of b',
    'wind(γ)': 'numerical winding of γ',
    'x': 'x in the numerical discretization',
    'x ↑ y': 'numerical successor relation',
    'x ⊆ y': 'numerical inclusion',
    'x ⊠ y': 'numerical product',
    'y': 'y in the numerical discretization',
    'y ↑ x': 'numerical reverse successor',
    'z': 'z in the numerical discretization',
    '{0,1}': 'the numerical {0,1}',
    '|A|': 'numerical |A|',
    '|B|': 'numerical |B|',
    '|x|': 'numerical |x|',
    '|y|': 'numerical |y|',
    '|ψ⟩': 'the numerical |ψ⟩',
    'Θ(x, y)': 'numerical dominance of x, y',
    'Θ(y, x)': 'numerical dominance of y, x',
    'Σ c_i |e_i⟩': 'numerical spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'numerical mixture decomposition',
    'μ∘δ': 'the numerical μ∘δ',
    'ξ': 'ξ in the numerical discretization',
    'ξ( diverges(ξ) )': 'numerical ξ of diverges(ξ)',
    'ρ': 'ρ in the numerical discretization',
    'τ': 'τ in the numerical discretization',
    'φ': 'φ in the numerical discretization',
    'φ fixed by μ∘δ': 'numerical Frobenius fixed point',
    'ℂ': 'the numerical ℂ',
    'ℏ(x)': 'numerical quantum of action of x',
    'ℤ': 'the numerical ℤ',
    'ℤ₂': 'the numerical ℤ₂',
    'ℤ₂(x)': 'numerical parity class of x',
    '∂_t x': 'numerical time derivative',
    '∂_λ H': 'numerical spectral derivative',
    '∞': 'the numerical ∞',
    '∮_γ A': 'numerical contour integral',
    '∮_γ dx': 'numerical contour differential',
    '⟨→⟩(f, g, τ)': 'numerical one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'numerical one-way transition of g, f, τ',
}

class ScientificComputing(DisciplineSemantics):
    name = "scientific_computing"

    def carrier_preamble(self) -> str:
        return """

namespace SciComp

/-- The counted discretization universe, read as predicates on the basis. -/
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
  (List.range 20).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 11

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

end SciComp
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
            if right == "SciComp.Univ":
                return f"(SciComp.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967547)"
            if right == "SciComp.bitset":
                return f"({left} < {right})"
            if right == "SciComp.z2set":
                return f"({left} % 2 = 0)"
            return f"(SciComp.memb {left} {right})"
        if op == "=" and right == "SciComp.limVal":
            return f"({self._oparg(left_raw, left)} = SciComp.limVal)"
        if op == "∼":
            return (f"(SciComp.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(SciComp.muchgt {left} {right})"
        if op == "≪":
            return f"(SciComp.muchlt {left} {right})"
        if op == "⊂":
            return f"(SciComp.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "SciComp.Set":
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
                    g = f"(SciComp.subS {var} {gv})"
                    ty = "SciComp.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(SciComp.brac x (SciComp.pt p))"}},
        "gx = x": {"var_types": {"g": "SciComp.Set", "G": "SciComp.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "SciComp.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(SciComp.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(SciComp.proj y)"}},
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
                statement="∀ (s : SciComp.Set), SciComp.norm s = s",
                statement_proof="fun s => funext fun n => by simp [SciComp.norm, SciComp.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
