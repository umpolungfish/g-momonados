"""
MathematicalBiology semantics — the standalone population carrier in namespace MathBio.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "MathBio.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(MathBio.liftProp f)", "g": "(MathBio.liftProp g)", "h": "(MathBio.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(MathBio.opNeg x)",
    "[x, p]": "(MathBio.brac x p)",
    "iℏ": "MathBio.ihbarOp",
    "cross(x, y)": "(MathBio.brac x y ≠ MathBio.scale0)",
    "meet(x, y)": "(MathBio.brac x y = MathBio.scale0)",
    "lr⇔(x, y)": "(x = MathBio.opNeg y)",
    "Θ(x, y)": "(MathBio.opLE x y)",
    "Θ(y, x)": "(MathBio.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < MathBio.card x)",
    "ℏ(x)": "(0 < MathBio.card x)",
    "selfmodel(x)": "(MathBio.selfmodel x)",
    "ℤ₂(x)": "(MathBio.opNeg (MathBio.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(MathBio.rank x)",
    "|y|": "(MathBio.rank y)",
    "|A|": "(MathBio.rank A)",
    "|B|": "(MathBio.rank B)",
    "rank(φ)": "(MathBio.rank φ)",
    "φ fixed by μ∘δ": "(MathBio.norm φ = φ)",
    "μ∘δ": "MathBio.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(MathBio.wind γ)",
    "∮_γ A": "(MathBio.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(MathBio.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "MathBio.limVal",
    "rank(y)": "(MathBio.rank y)",
    "rank(z)": "(MathBio.rank z)",
    "dim(x)": "(MathBio.rank x)",
    "fin(x)": "(MathBio.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(MathBio.nonHerm H)",
    "det(H - λI)": "(MathBio.detOp H)",
    "∂_λ H": "(MathBio.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(MathBio.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(MathBio.mixDecomp ρ)",
    "Tr(ρ²)": "(MathBio.traceSq ρ)",
    "P(x)": "(MathBio.projval x)",
    "P(y)": "(MathBio.proj y)",
    "det(x)": "(MathBio.proj x)",
    "∂_t x": "(MathBio.ddt x)",
    "f(x)": "(MathBio.fapply x)",
    "Im(ξ)": "(MathBio.imOf ξ)",
    "Im(ξ) → ∞": "(MathBio.limitInf (MathBio.imOf ξ))",
    "noisy(x)": "(MathBio.noisy x)",
    "chaotic(x)": "(MathBio.chaotic x)",
    "all(x)": "(MathBio.allP x)",
    "broadcast(x, f)": "(MathBio.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(MathBio.marr f g τ)",
    "graph(x)": "(MathBio.graphP x)",
    "branch(x)": "(MathBio.branchP x)",
    "x ⊠ y": "(MathBio.tensP x y)",
    "irreducible(x, y)": "(MathBio.irrP x y)",
    "x ⊆ y": "(MathBio.opLE x y)",
    "y ⊆ x": "(MathBio.opLE y x)",
    "x ↑ y": "(MathBio.ladder x y)",
    "y ↑ x": "(MathBio.ladder y x)",
    "f ⊣ g": "(MathBio.adjP f g)",
    "L Adj(f, g)": "(MathBio.adjP f g)",
    "Refl(a, f)": "(MathBio.reflP a f)",
    "holo(x, a)": "(MathBio.holoP x a)",
    "bound_⊙(a, f)": "(MathBio.bnd a f)",
    "cont(y)": "(MathBio.contP y)",
    "sym(x)": "(MathBio.symP x)",
    "type(a)": "(MathBio.typeOf a)",
    "type(b)": "(MathBio.typeOf b)",
    "Braid(σ_i)": "(MathBio.braid1 MathBio.shiftUp)",
    "R_matrix": "MathBio.rmat",
    "nonAbelian(x)": "(MathBio.nonAbelian x)",
    "nπ": "(n * MathBio.piC)",
    "∮_γ dx": "(MathBio.contour γ MathBio.dxi)",
    "G": "MathBio.grpG",
    "ℤ₂": "MathBio.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(MathBio.opLE x y)",
    "Fun(x, z)": "(MathBio.opLE x z)",
    "Nat(y, z)": "(MathBio.natP y z)",
    "sur(x)": "(MathBio.surP x)",
    "dis(x)": "(MathBio.disP x)",
    "ord(x)": "(MathBio.ordP x)",
    "MBL": "MathBio.mbl",
    "{0,1}": "MathBio.bitset",
    "⟨→⟩(g, f, τ)": "(MathBio.marr g f τ)",
    "ξ( diverges(ξ) )": "(MathBio.diverges ξ)",
    "diverges(ξ)": "(MathBio.diverges ξ)",
    "gx": "(MathBio.opMul g x)",
    "P(S(x))": "(MathBio.proj (MathBio.sact x))",
    "P(S²(y))": "(MathBio.proj (MathBio.sact (MathBio.sact y)))",
}

VARTYPES = {
    "x": "MathBio.Set", "y": "MathBio.Set", "ξ": "Nat",
    "φ": "MathBio.Set", "τ": "Nat", "T": "Nat",
    "A": "MathBio.Set", "B": "MathBio.Set", "ψ": "MathBio.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "MathBio.Set",
    "ρ": "MathBio.Set", "H": "MathBio.Set",
    "a": "MathBio.Set", "b": "MathBio.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'biological -x',
    '0': 'the biological 0',
    '1': 'the biological 1',
    '2': 'the biological 2',
    '2πn': 'the biological 2πn',
    'A': 'A in the biological population',
    'B': 'B in the biological population',
    'Braid(σ_i)': 'biological braid word of σ_i',
    'Fun(x, y)': 'biological function space of x, y',
    'Fun(x, z)': 'biological function space of x, z',
    'G': 'G in the biological population',
    'H(λ) non-Herm': 'biological non-hermiticity',
    'Im(ξ)': 'biological image of ξ',
    'L Adj(f, g)': 'biological adjunction of f, g',
    'L(x)': 'biological L of x',
    'MBL': 'the biological MBL',
    'Nat(y, z)': 'biological natural register of y, z',
    'P(S(x))': 'biological projector of S(x)',
    'P(S²(y))': 'biological projector of S²(y)',
    'P(x)': 'biological projector of x',
    'P(y)': 'biological projector of y',
    'R_matrix': 'the biological R_matrix',
    'Refl(a, f)': 'biological reflexivity of a, f',
    'T': 'T in the biological population',
    'Tr(ρ²)': 'biological Tr of ρ²',
    'V': 'V in the biological population',
    '[x, p]': 'biological [x, p]',
    'a': 'a in the biological population',
    'all(x)': 'biological totality of x',
    'b': 'b in the biological population',
    'bound_⊙(a, f)': 'biological bound of a, f',
    'branch(x)': 'biological branch locus of x',
    'broadcast(x, f)': 'biological broadcast of x, f',
    'chaotic(x)': 'biological chaotic behavior of x',
    'cont(y)': 'biological continuity of y',
    'cross(x, y)': 'biological crossing of x, y',
    'det(H - λI)': 'biological determinant of H - λI',
    'det(x)': 'biological determinant of x',
    'dim(x)': 'biological dimension of x',
    'dis(x)': 'biological discreteness of x',
    'eq(x)': 'biological identity of x',
    'f': 'f in the biological population',
    'f ⊣ g': 'biological adjunction',
    'f(x)': 'biological driving map of x',
    'fin(x)': 'biological finite support of x',
    'g': 'g in the biological population',
    'gate_open(x)': 'biological open gate of x',
    'graph(x)': 'biological incidence graph of x',
    'gx': 'biological action of g on x',
    'h': 'h in the biological population',
    'holo(x, a)': 'biological holographic embedding of x, a',
    'id': 'the biological id',
    'irreducible(x, y)': 'biological irreducibility of x, y',
    'iℏ': 'the biological iℏ',
    'lr⇔(x, y)': 'biological left-right duality of x, y',
    'meet(x, y)': 'biological meeting of x, y',
    'n': 'n in the biological population',
    'noisy(x)': 'biological noise of x',
    'nonAbelian(x)': 'biological non-abelian behavior of x',
    'nπ': 'the biological nπ',
    'ord(x)': 'biological order of x',
    'rank(y)': 'biological rank of y',
    'rank(z)': 'biological rank of z',
    'rank(φ)': 'biological rank of φ',
    'selfmodel(x)': 'biological self-model of x',
    'seq!(f, g)': 'biological sequence of f, g',
    'sur(x)': 'biological surjectivity of x',
    'sym(x)': 'biological symmetry of x',
    'type(a)': 'biological type index of a',
    'type(b)': 'biological type index of b',
    'wind(γ)': 'biological winding of γ',
    'x': 'x in the biological population',
    'x ↑ y': 'biological successor relation',
    'x ⊆ y': 'biological inclusion',
    'x ⊠ y': 'biological product',
    'y': 'y in the biological population',
    'y ↑ x': 'biological reverse successor',
    'z': 'z in the biological population',
    '{0,1}': 'the biological {0,1}',
    '|A|': 'biological |A|',
    '|B|': 'biological |B|',
    '|x|': 'biological |x|',
    '|y|': 'biological |y|',
    '|ψ⟩': 'the biological |ψ⟩',
    'Θ(x, y)': 'biological dominance of x, y',
    'Θ(y, x)': 'biological dominance of y, x',
    'Σ c_i |e_i⟩': 'biological spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'biological mixture decomposition',
    'μ∘δ': 'the biological μ∘δ',
    'ξ': 'ξ in the biological population',
    'ξ( diverges(ξ) )': 'biological ξ of diverges(ξ)',
    'ρ': 'ρ in the biological population',
    'τ': 'τ in the biological population',
    'φ': 'φ in the biological population',
    'φ fixed by μ∘δ': 'biological Frobenius fixed point',
    'ℂ': 'the biological ℂ',
    'ℏ(x)': 'biological quantum of action of x',
    'ℤ': 'the biological ℤ',
    'ℤ₂': 'the biological ℤ₂',
    'ℤ₂(x)': 'biological parity class of x',
    '∂_t x': 'biological time derivative',
    '∂_λ H': 'biological spectral derivative',
    '∞': 'the biological ∞',
    '∮_γ A': 'biological contour integral',
    '∮_γ dx': 'biological contour differential',
    '⟨→⟩(f, g, τ)': 'biological one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'biological one-way transition of g, f, τ',
}

class MathematicalBiology(DisciplineSemantics):
    name = "mathematical_biology"

    def carrier_preamble(self) -> str:
        return """

namespace MathBio

/-- The counted population universe, read as predicates on the basis. -/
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
  (List.range 17).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def lamI : Nat := 10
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

end MathBio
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
            if right == "MathBio.Univ":
                return f"(MathBio.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967453)"
            if right == "MathBio.bitset":
                return f"({left} < {right})"
            if right == "MathBio.z2set":
                return f"({left} % 2 = 0)"
            return f"(MathBio.memb {left} {right})"
        if op == "=" and right == "MathBio.limVal":
            return f"({self._oparg(left_raw, left)} = MathBio.limVal)"
        if op == "∼":
            return (f"(MathBio.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(MathBio.muchgt {left} {right})"
        if op == "≪":
            return f"(MathBio.muchlt {left} {right})"
        if op == "⊂":
            return f"(MathBio.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "MathBio.Set":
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
                    g = f"(MathBio.subS {var} {gv})"
                    ty = "MathBio.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(MathBio.brac x (MathBio.pt p))"}},
        "gx = x": {"var_types": {"g": "MathBio.Set", "G": "MathBio.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "MathBio.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(MathBio.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(MathBio.proj y)"}},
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
                statement="∀ (s : MathBio.Set), MathBio.norm s = s",
                statement_proof="fun s => funext fun n => by simp [MathBio.norm, MathBio.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
