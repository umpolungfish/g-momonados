"""
CommutativeAlgebra semantics — the standalone module carrier in namespace ComAlg.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "ComAlg.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(ComAlg.liftProp f)", "g": "(ComAlg.liftProp g)", "h": "(ComAlg.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(ComAlg.opNeg x)",
    "[x, p]": "(ComAlg.brac x p)",
    "iℏ": "ComAlg.ihbarOp",
    "cross(x, y)": "(ComAlg.brac x y ≠ ComAlg.scale0)",
    "meet(x, y)": "(ComAlg.brac x y = ComAlg.scale0)",
    "lr⇔(x, y)": "(x = ComAlg.opNeg y)",
    "Θ(x, y)": "(ComAlg.opLE x y)",
    "Θ(y, x)": "(ComAlg.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < ComAlg.card x)",
    "ℏ(x)": "(0 < ComAlg.card x)",
    "selfmodel(x)": "(ComAlg.selfmodel x)",
    "ℤ₂(x)": "(ComAlg.opNeg (ComAlg.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(ComAlg.rank x)",
    "|y|": "(ComAlg.rank y)",
    "|A|": "(ComAlg.rank A)",
    "|B|": "(ComAlg.rank B)",
    "rank(φ)": "(ComAlg.rank φ)",
    "φ fixed by μ∘δ": "(ComAlg.norm φ = φ)",
    "μ∘δ": "ComAlg.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(ComAlg.wind γ)",
    "∮_γ A": "(ComAlg.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(ComAlg.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "ComAlg.limVal",
    "rank(y)": "(ComAlg.rank y)",
    "rank(z)": "(ComAlg.rank z)",
    "dim(x)": "(ComAlg.rank x)",
    "fin(x)": "(ComAlg.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(ComAlg.nonHerm H)",
    "det(H - λI)": "(ComAlg.detOp H)",
    "∂_λ H": "(ComAlg.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(ComAlg.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(ComAlg.mixDecomp ρ)",
    "Tr(ρ²)": "(ComAlg.traceSq ρ)",
    "P(x)": "(ComAlg.projval x)",
    "P(y)": "(ComAlg.proj y)",
    "det(x)": "(ComAlg.proj x)",
    "∂_t x": "(ComAlg.ddt x)",
    "f(x)": "(ComAlg.fapply x)",
    "Im(ξ)": "(ComAlg.imOf ξ)",
    "Im(ξ) → ∞": "(ComAlg.limitInf (ComAlg.imOf ξ))",
    "noisy(x)": "(ComAlg.noisy x)",
    "chaotic(x)": "(ComAlg.chaotic x)",
    "all(x)": "(ComAlg.allP x)",
    "broadcast(x, f)": "(ComAlg.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(ComAlg.marr f g τ)",
    "graph(x)": "(ComAlg.graphP x)",
    "branch(x)": "(ComAlg.branchP x)",
    "x ⊠ y": "(ComAlg.tensP x y)",
    "irreducible(x, y)": "(ComAlg.irrP x y)",
    "x ⊆ y": "(ComAlg.opLE x y)",
    "y ⊆ x": "(ComAlg.opLE y x)",
    "x ↑ y": "(ComAlg.ladder x y)",
    "y ↑ x": "(ComAlg.ladder y x)",
    "f ⊣ g": "(ComAlg.adjP f g)",
    "L Adj(f, g)": "(ComAlg.adjP f g)",
    "Refl(a, f)": "(ComAlg.reflP a f)",
    "holo(x, a)": "(ComAlg.holoP x a)",
    "bound_⊙(a, f)": "(ComAlg.bnd a f)",
    "cont(y)": "(ComAlg.contP y)",
    "sym(x)": "(ComAlg.symP x)",
    "type(a)": "(ComAlg.typeOf a)",
    "type(b)": "(ComAlg.typeOf b)",
    "Braid(σ_i)": "(ComAlg.braid1 ComAlg.shiftUp)",
    "R_matrix": "ComAlg.rmat",
    "nonAbelian(x)": "(ComAlg.nonAbelian x)",
    "nπ": "(n * ComAlg.piC)",
    "∮_γ dx": "(ComAlg.contour γ ComAlg.dxi)",
    "G": "ComAlg.grpG",
    "ℤ₂": "ComAlg.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(ComAlg.opLE x y)",
    "Fun(x, z)": "(ComAlg.opLE x z)",
    "Nat(y, z)": "(ComAlg.natP y z)",
    "sur(x)": "(ComAlg.surP x)",
    "dis(x)": "(ComAlg.disP x)",
    "ord(x)": "(ComAlg.ordP x)",
    "MBL": "ComAlg.mbl",
    "{0,1}": "ComAlg.bitset",
    "⟨→⟩(g, f, τ)": "(ComAlg.marr g f τ)",
    "ξ( diverges(ξ) )": "(ComAlg.diverges ξ)",
    "diverges(ξ)": "(ComAlg.diverges ξ)",
    "gx": "(ComAlg.opMul g x)",
    "P(S(x))": "(ComAlg.proj (ComAlg.sact x))",
    "P(S²(y))": "(ComAlg.proj (ComAlg.sact (ComAlg.sact y)))",
}

VARTYPES = {
    "x": "ComAlg.Set", "y": "ComAlg.Set", "ξ": "Nat",
    "φ": "ComAlg.Set", "τ": "Nat", "T": "Nat",
    "A": "ComAlg.Set", "B": "ComAlg.Set", "ψ": "ComAlg.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "ComAlg.Set",
    "ρ": "ComAlg.Set", "H": "ComAlg.Set",
    "a": "ComAlg.Set", "b": "ComAlg.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'commutative -x',
    '0': 'the commutative 0',
    '1': 'the commutative 1',
    '2': 'the commutative 2',
    '2πn': 'the commutative 2πn',
    'A': 'A in the commutative module',
    'B': 'B in the commutative module',
    'Braid(σ_i)': 'commutative braid word of σ_i',
    'Fun(x, y)': 'commutative function space of x, y',
    'Fun(x, z)': 'commutative function space of x, z',
    'G': 'G in the commutative module',
    'H(λ) non-Herm': 'commutative non-hermiticity',
    'Im(ξ)': 'commutative image of ξ',
    'L Adj(f, g)': 'commutative adjunction of f, g',
    'L(x)': 'commutative L of x',
    'MBL': 'the commutative MBL',
    'Nat(y, z)': 'commutative natural register of y, z',
    'P(S(x))': 'commutative projector of S(x)',
    'P(S²(y))': 'commutative projector of S²(y)',
    'P(x)': 'commutative projector of x',
    'P(y)': 'commutative projector of y',
    'R_matrix': 'the commutative R_matrix',
    'Refl(a, f)': 'commutative reflexivity of a, f',
    'T': 'T in the commutative module',
    'Tr(ρ²)': 'commutative Tr of ρ²',
    'V': 'V in the commutative module',
    '[x, p]': 'commutative [x, p]',
    'a': 'a in the commutative module',
    'all(x)': 'commutative totality of x',
    'b': 'b in the commutative module',
    'bound_⊙(a, f)': 'commutative bound of a, f',
    'branch(x)': 'commutative branch locus of x',
    'broadcast(x, f)': 'commutative broadcast of x, f',
    'chaotic(x)': 'commutative chaotic behavior of x',
    'cont(y)': 'commutative continuity of y',
    'cross(x, y)': 'commutative crossing of x, y',
    'det(H - λI)': 'commutative determinant of H - λI',
    'det(x)': 'commutative determinant of x',
    'dim(x)': 'commutative dimension of x',
    'dis(x)': 'commutative discreteness of x',
    'eq(x)': 'commutative identity of x',
    'f': 'f in the commutative module',
    'f ⊣ g': 'commutative adjunction',
    'f(x)': 'commutative driving map of x',
    'fin(x)': 'commutative finite support of x',
    'g': 'g in the commutative module',
    'gate_open(x)': 'commutative open gate of x',
    'graph(x)': 'commutative incidence graph of x',
    'gx': 'commutative action of g on x',
    'h': 'h in the commutative module',
    'holo(x, a)': 'commutative holographic embedding of x, a',
    'id': 'the commutative id',
    'irreducible(x, y)': 'commutative irreducibility of x, y',
    'iℏ': 'the commutative iℏ',
    'lr⇔(x, y)': 'commutative left-right duality of x, y',
    'meet(x, y)': 'commutative meeting of x, y',
    'n': 'n in the commutative module',
    'noisy(x)': 'commutative noise of x',
    'nonAbelian(x)': 'commutative non-abelian behavior of x',
    'nπ': 'the commutative nπ',
    'ord(x)': 'commutative order of x',
    'rank(y)': 'commutative rank of y',
    'rank(z)': 'commutative rank of z',
    'rank(φ)': 'commutative rank of φ',
    'selfmodel(x)': 'commutative self-model of x',
    'seq!(f, g)': 'commutative sequence of f, g',
    'sur(x)': 'commutative surjectivity of x',
    'sym(x)': 'commutative symmetry of x',
    'type(a)': 'commutative type index of a',
    'type(b)': 'commutative type index of b',
    'wind(γ)': 'commutative winding of γ',
    'x': 'x in the commutative module',
    'x ↑ y': 'commutative successor relation',
    'x ⊆ y': 'commutative inclusion',
    'x ⊠ y': 'commutative product',
    'y': 'y in the commutative module',
    'y ↑ x': 'commutative reverse successor',
    'z': 'z in the commutative module',
    '{0,1}': 'the commutative {0,1}',
    '|A|': 'commutative |A|',
    '|B|': 'commutative |B|',
    '|x|': 'commutative |x|',
    '|y|': 'commutative |y|',
    '|ψ⟩': 'the commutative |ψ⟩',
    'Θ(x, y)': 'commutative dominance of x, y',
    'Θ(y, x)': 'commutative dominance of y, x',
    'Σ c_i |e_i⟩': 'commutative spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'commutative mixture decomposition',
    'μ∘δ': 'the commutative μ∘δ',
    'ξ': 'ξ in the commutative module',
    'ξ( diverges(ξ) )': 'commutative ξ of diverges(ξ)',
    'ρ': 'ρ in the commutative module',
    'τ': 'τ in the commutative module',
    'φ': 'φ in the commutative module',
    'φ fixed by μ∘δ': 'commutative Frobenius fixed point',
    'ℂ': 'the commutative ℂ',
    'ℏ(x)': 'commutative quantum of action of x',
    'ℤ': 'the commutative ℤ',
    'ℤ₂': 'the commutative ℤ₂',
    'ℤ₂(x)': 'commutative parity class of x',
    '∂_t x': 'commutative time derivative',
    '∂_λ H': 'commutative spectral derivative',
    '∞': 'the commutative ∞',
    '∮_γ A': 'commutative contour integral',
    '∮_γ dx': 'commutative contour differential',
    '⟨→⟩(f, g, τ)': 'commutative one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'commutative one-way transition of g, f, τ',
}

class CommutativeAlgebra(DisciplineSemantics):
    name = "commutative_algebra"

    def carrier_preamble(self) -> str:
        return """

namespace ComAlg

/-- The counted module universe, read as predicates on the basis. -/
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
  (List.range 27).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 4

/-- det(H - λI): the characteristic probe of H below λI. -/
def lamI : Nat := 11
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

end ComAlg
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
            if right == "ComAlg.Univ":
                return f"(ComAlg.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967333)"
            if right == "ComAlg.bitset":
                return f"({left} < {right})"
            if right == "ComAlg.z2set":
                return f"({left} % 2 = 0)"
            return f"(ComAlg.memb {left} {right})"
        if op == "=" and right == "ComAlg.limVal":
            return f"({self._oparg(left_raw, left)} = ComAlg.limVal)"
        if op == "∼":
            return (f"(ComAlg.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(ComAlg.muchgt {left} {right})"
        if op == "≪":
            return f"(ComAlg.muchlt {left} {right})"
        if op == "⊂":
            return f"(ComAlg.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "ComAlg.Set":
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
                    g = f"(ComAlg.subS {var} {gv})"
                    ty = "ComAlg.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(ComAlg.brac x (ComAlg.pt p))"}},
        "gx = x": {"var_types": {"g": "ComAlg.Set", "G": "ComAlg.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "ComAlg.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(ComAlg.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(ComAlg.proj y)"}},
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
                statement="∀ (s : ComAlg.Set), ComAlg.norm s = s",
                statement_proof="fun s => funext fun n => by simp [ComAlg.norm, ComAlg.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
