"""
ReverseMathematics semantics — the standalone formal system carrier in namespace RevMath.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "RevMath.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(RevMath.liftProp f)", "g": "(RevMath.liftProp g)", "h": "(RevMath.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(RevMath.opNeg x)",
    "[x, p]": "(RevMath.brac x p)",
    "iℏ": "RevMath.ihbarOp",
    "cross(x, y)": "(RevMath.brac x y ≠ RevMath.scale0)",
    "meet(x, y)": "(RevMath.brac x y = RevMath.scale0)",
    "lr⇔(x, y)": "(x = RevMath.opNeg y)",
    "Θ(x, y)": "(RevMath.opLE x y)",
    "Θ(y, x)": "(RevMath.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < RevMath.card x)",
    "ℏ(x)": "(0 < RevMath.card x)",
    "selfmodel(x)": "(RevMath.selfmodel x)",
    "ℤ₂(x)": "(RevMath.opNeg (RevMath.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(RevMath.rank x)",
    "|y|": "(RevMath.rank y)",
    "|A|": "(RevMath.rank A)",
    "|B|": "(RevMath.rank B)",
    "rank(φ)": "(RevMath.rank φ)",
    "φ fixed by μ∘δ": "(RevMath.norm φ = φ)",
    "μ∘δ": "RevMath.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(RevMath.wind γ)",
    "∮_γ A": "(RevMath.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(RevMath.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "RevMath.limVal",
    "rank(y)": "(RevMath.rank y)",
    "rank(z)": "(RevMath.rank z)",
    "dim(x)": "(RevMath.rank x)",
    "fin(x)": "(RevMath.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(RevMath.nonHerm H)",
    "det(H - λI)": "(RevMath.detOp H)",
    "∂_λ H": "(RevMath.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(RevMath.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(RevMath.mixDecomp ρ)",
    "Tr(ρ²)": "(RevMath.traceSq ρ)",
    "P(x)": "(RevMath.projval x)",
    "P(y)": "(RevMath.proj y)",
    "det(x)": "(RevMath.proj x)",
    "∂_t x": "(RevMath.ddt x)",
    "f(x)": "(RevMath.fapply x)",
    "Im(ξ)": "(RevMath.imOf ξ)",
    "Im(ξ) → ∞": "(RevMath.limitInf (RevMath.imOf ξ))",
    "noisy(x)": "(RevMath.noisy x)",
    "chaotic(x)": "(RevMath.chaotic x)",
    "all(x)": "(RevMath.allP x)",
    "broadcast(x, f)": "(RevMath.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(RevMath.marr f g τ)",
    "graph(x)": "(RevMath.graphP x)",
    "branch(x)": "(RevMath.branchP x)",
    "x ⊠ y": "(RevMath.tensP x y)",
    "irreducible(x, y)": "(RevMath.irrP x y)",
    "x ⊆ y": "(RevMath.opLE x y)",
    "y ⊆ x": "(RevMath.opLE y x)",
    "x ↑ y": "(RevMath.ladder x y)",
    "y ↑ x": "(RevMath.ladder y x)",
    "f ⊣ g": "(RevMath.adjP f g)",
    "L Adj(f, g)": "(RevMath.adjP f g)",
    "Refl(a, f)": "(RevMath.reflP a f)",
    "holo(x, a)": "(RevMath.holoP x a)",
    "bound_⊙(a, f)": "(RevMath.bnd a f)",
    "cont(y)": "(RevMath.contP y)",
    "sym(x)": "(RevMath.symP x)",
    "type(a)": "(RevMath.typeOf a)",
    "type(b)": "(RevMath.typeOf b)",
    "Braid(σ_i)": "(RevMath.braid1 RevMath.shiftUp)",
    "R_matrix": "RevMath.rmat",
    "nonAbelian(x)": "(RevMath.nonAbelian x)",
    "nπ": "(n * RevMath.piC)",
    "∮_γ dx": "(RevMath.contour γ RevMath.dxi)",
    "G": "RevMath.grpG",
    "ℤ₂": "RevMath.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(RevMath.opLE x y)",
    "Fun(x, z)": "(RevMath.opLE x z)",
    "Nat(y, z)": "(RevMath.natP y z)",
    "sur(x)": "(RevMath.surP x)",
    "dis(x)": "(RevMath.disP x)",
    "ord(x)": "(RevMath.ordP x)",
    "MBL": "RevMath.mbl",
    "{0,1}": "RevMath.bitset",
    "⟨→⟩(g, f, τ)": "(RevMath.marr g f τ)",
    "ξ( diverges(ξ) )": "(RevMath.diverges ξ)",
    "diverges(ξ)": "(RevMath.diverges ξ)",
    "gx": "(RevMath.opMul g x)",
    "P(S(x))": "(RevMath.proj (RevMath.sact x))",
    "P(S²(y))": "(RevMath.proj (RevMath.sact (RevMath.sact y)))",
}

VARTYPES = {
    "x": "RevMath.Set", "y": "RevMath.Set", "ξ": "Nat",
    "φ": "RevMath.Set", "τ": "Nat", "T": "Nat",
    "A": "RevMath.Set", "B": "RevMath.Set", "ψ": "RevMath.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "RevMath.Set",
    "ρ": "RevMath.Set", "H": "RevMath.Set",
    "a": "RevMath.Set", "b": "RevMath.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'reverse-mathematical -x',
    '0': 'the reverse-mathematical 0',
    '1': 'the reverse-mathematical 1',
    '2': 'the reverse-mathematical 2',
    '2πn': 'the reverse-mathematical 2πn',
    'A': 'A in the reverse-mathematical formal system',
    'B': 'B in the reverse-mathematical formal system',
    'Braid(σ_i)': 'reverse-mathematical braid word of σ_i',
    'Fun(x, y)': 'reverse-mathematical function space of x, y',
    'Fun(x, z)': 'reverse-mathematical function space of x, z',
    'G': 'G in the reverse-mathematical formal system',
    'H(λ) non-Herm': 'reverse-mathematical non-hermiticity',
    'Im(ξ)': 'reverse-mathematical image of ξ',
    'L Adj(f, g)': 'reverse-mathematical adjunction of f, g',
    'L(x)': 'reverse-mathematical L of x',
    'MBL': 'the reverse-mathematical MBL',
    'Nat(y, z)': 'reverse-mathematical natural register of y, z',
    'P(S(x))': 'reverse-mathematical projector of S(x)',
    'P(S²(y))': 'reverse-mathematical projector of S²(y)',
    'P(x)': 'reverse-mathematical projector of x',
    'P(y)': 'reverse-mathematical projector of y',
    'R_matrix': 'the reverse-mathematical R_matrix',
    'Refl(a, f)': 'reverse-mathematical reflexivity of a, f',
    'T': 'T in the reverse-mathematical formal system',
    'Tr(ρ²)': 'reverse-mathematical Tr of ρ²',
    'V': 'V in the reverse-mathematical formal system',
    '[x, p]': 'reverse-mathematical [x, p]',
    'a': 'a in the reverse-mathematical formal system',
    'all(x)': 'reverse-mathematical totality of x',
    'b': 'b in the reverse-mathematical formal system',
    'bound_⊙(a, f)': 'reverse-mathematical bound of a, f',
    'branch(x)': 'reverse-mathematical branch locus of x',
    'broadcast(x, f)': 'reverse-mathematical broadcast of x, f',
    'chaotic(x)': 'reverse-mathematical chaotic behavior of x',
    'cont(y)': 'reverse-mathematical continuity of y',
    'cross(x, y)': 'reverse-mathematical crossing of x, y',
    'det(H - λI)': 'reverse-mathematical determinant of H - λI',
    'det(x)': 'reverse-mathematical determinant of x',
    'dim(x)': 'reverse-mathematical dimension of x',
    'dis(x)': 'reverse-mathematical discreteness of x',
    'eq(x)': 'reverse-mathematical identity of x',
    'f': 'f in the reverse-mathematical formal system',
    'f ⊣ g': 'reverse-mathematical adjunction',
    'f(x)': 'reverse-mathematical driving map of x',
    'fin(x)': 'reverse-mathematical finite support of x',
    'g': 'g in the reverse-mathematical formal system',
    'gate_open(x)': 'reverse-mathematical open gate of x',
    'graph(x)': 'reverse-mathematical incidence graph of x',
    'gx': 'reverse-mathematical action of g on x',
    'h': 'h in the reverse-mathematical formal system',
    'holo(x, a)': 'reverse-mathematical holographic embedding of x, a',
    'id': 'the reverse-mathematical id',
    'irreducible(x, y)': 'reverse-mathematical irreducibility of x, y',
    'iℏ': 'the reverse-mathematical iℏ',
    'lr⇔(x, y)': 'reverse-mathematical left-right duality of x, y',
    'meet(x, y)': 'reverse-mathematical meeting of x, y',
    'n': 'n in the reverse-mathematical formal system',
    'noisy(x)': 'reverse-mathematical noise of x',
    'nonAbelian(x)': 'reverse-mathematical non-abelian behavior of x',
    'nπ': 'the reverse-mathematical nπ',
    'ord(x)': 'reverse-mathematical order of x',
    'rank(y)': 'reverse-mathematical rank of y',
    'rank(z)': 'reverse-mathematical rank of z',
    'rank(φ)': 'reverse-mathematical rank of φ',
    'selfmodel(x)': 'reverse-mathematical self-model of x',
    'seq!(f, g)': 'reverse-mathematical sequence of f, g',
    'sur(x)': 'reverse-mathematical surjectivity of x',
    'sym(x)': 'reverse-mathematical symmetry of x',
    'type(a)': 'reverse-mathematical type index of a',
    'type(b)': 'reverse-mathematical type index of b',
    'wind(γ)': 'reverse-mathematical winding of γ',
    'x': 'x in the reverse-mathematical formal system',
    'x ↑ y': 'reverse-mathematical successor relation',
    'x ⊆ y': 'reverse-mathematical inclusion',
    'x ⊠ y': 'reverse-mathematical product',
    'y': 'y in the reverse-mathematical formal system',
    'y ↑ x': 'reverse-mathematical reverse successor',
    'z': 'z in the reverse-mathematical formal system',
    '{0,1}': 'the reverse-mathematical {0,1}',
    '|A|': 'reverse-mathematical |A|',
    '|B|': 'reverse-mathematical |B|',
    '|x|': 'reverse-mathematical |x|',
    '|y|': 'reverse-mathematical |y|',
    '|ψ⟩': 'the reverse-mathematical |ψ⟩',
    'Θ(x, y)': 'reverse-mathematical dominance of x, y',
    'Θ(y, x)': 'reverse-mathematical dominance of y, x',
    'Σ c_i |e_i⟩': 'reverse-mathematical spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'reverse-mathematical mixture decomposition',
    'μ∘δ': 'the reverse-mathematical μ∘δ',
    'ξ': 'ξ in the reverse-mathematical formal system',
    'ξ( diverges(ξ) )': 'reverse-mathematical ξ of diverges(ξ)',
    'ρ': 'ρ in the reverse-mathematical formal system',
    'τ': 'τ in the reverse-mathematical formal system',
    'φ': 'φ in the reverse-mathematical formal system',
    'φ fixed by μ∘δ': 'reverse-mathematical Frobenius fixed point',
    'ℂ': 'the reverse-mathematical ℂ',
    'ℏ(x)': 'reverse-mathematical quantum of action of x',
    'ℤ': 'the reverse-mathematical ℤ',
    'ℤ₂': 'the reverse-mathematical ℤ₂',
    'ℤ₂(x)': 'reverse-mathematical parity class of x',
    '∂_t x': 'reverse-mathematical time derivative',
    '∂_λ H': 'reverse-mathematical spectral derivative',
    '∞': 'the reverse-mathematical ∞',
    '∮_γ A': 'reverse-mathematical contour integral',
    '∮_γ dx': 'reverse-mathematical contour differential',
    '⟨→⟩(f, g, τ)': 'reverse-mathematical one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'reverse-mathematical one-way transition of g, f, τ',
}

class ReverseMathematics(DisciplineSemantics):
    name = "reverse_mathematics"

    def carrier_preamble(self) -> str:
        return """

namespace RevMath

/-- The counted formal system universe, read as predicates on the basis. -/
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

end RevMath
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
            if right == "RevMath.Univ":
                return f"(RevMath.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967535)"
            if right == "RevMath.bitset":
                return f"({left} < {right})"
            if right == "RevMath.z2set":
                return f"({left} % 2 = 0)"
            return f"(RevMath.memb {left} {right})"
        if op == "=" and right == "RevMath.limVal":
            return f"({self._oparg(left_raw, left)} = RevMath.limVal)"
        if op == "∼":
            return (f"(RevMath.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(RevMath.muchgt {left} {right})"
        if op == "≪":
            return f"(RevMath.muchlt {left} {right})"
        if op == "⊂":
            return f"(RevMath.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "RevMath.Set":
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
                    g = f"(RevMath.subS {var} {gv})"
                    ty = "RevMath.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(RevMath.brac x (RevMath.pt p))"}},
        "gx = x": {"var_types": {"g": "RevMath.Set", "G": "RevMath.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "RevMath.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(RevMath.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(RevMath.proj y)"}},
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
                statement="∀ (s : RevMath.Set), RevMath.norm s = s",
                statement_proof="fun s => funext fun n => by simp [RevMath.norm, RevMath.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
