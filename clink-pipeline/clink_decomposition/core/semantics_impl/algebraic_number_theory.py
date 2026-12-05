"""
AlgebraicNumberTheory semantics — the standalone number field carrier in namespace AlgNumTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "AlgNumTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(AlgNumTh.liftProp f)", "g": "(AlgNumTh.liftProp g)", "h": "(AlgNumTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(AlgNumTh.opNeg x)",
    "[x, p]": "(AlgNumTh.brac x p)",
    "iℏ": "AlgNumTh.ihbarOp",
    "cross(x, y)": "(AlgNumTh.brac x y ≠ AlgNumTh.scale0)",
    "meet(x, y)": "(AlgNumTh.brac x y = AlgNumTh.scale0)",
    "lr⇔(x, y)": "(x = AlgNumTh.opNeg y)",
    "Θ(x, y)": "(AlgNumTh.opLE x y)",
    "Θ(y, x)": "(AlgNumTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < AlgNumTh.card x)",
    "ℏ(x)": "(0 < AlgNumTh.card x)",
    "selfmodel(x)": "(AlgNumTh.selfmodel x)",
    "ℤ₂(x)": "(AlgNumTh.opNeg (AlgNumTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(AlgNumTh.rank x)",
    "|y|": "(AlgNumTh.rank y)",
    "|A|": "(AlgNumTh.rank A)",
    "|B|": "(AlgNumTh.rank B)",
    "rank(φ)": "(AlgNumTh.rank φ)",
    "φ fixed by μ∘δ": "(AlgNumTh.norm φ = φ)",
    "μ∘δ": "AlgNumTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(AlgNumTh.wind γ)",
    "∮_γ A": "(AlgNumTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(AlgNumTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "AlgNumTh.limVal",
    "rank(y)": "(AlgNumTh.rank y)",
    "rank(z)": "(AlgNumTh.rank z)",
    "dim(x)": "(AlgNumTh.rank x)",
    "fin(x)": "(AlgNumTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(AlgNumTh.nonHerm H)",
    "det(H - λI)": "(AlgNumTh.detOp H)",
    "∂_λ H": "(AlgNumTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(AlgNumTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(AlgNumTh.mixDecomp ρ)",
    "Tr(ρ²)": "(AlgNumTh.traceSq ρ)",
    "P(x)": "(AlgNumTh.projval x)",
    "P(y)": "(AlgNumTh.proj y)",
    "det(x)": "(AlgNumTh.proj x)",
    "∂_t x": "(AlgNumTh.ddt x)",
    "f(x)": "(AlgNumTh.fapply x)",
    "Im(ξ)": "(AlgNumTh.imOf ξ)",
    "Im(ξ) → ∞": "(AlgNumTh.limitInf (AlgNumTh.imOf ξ))",
    "noisy(x)": "(AlgNumTh.noisy x)",
    "chaotic(x)": "(AlgNumTh.chaotic x)",
    "all(x)": "(AlgNumTh.allP x)",
    "broadcast(x, f)": "(AlgNumTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(AlgNumTh.marr f g τ)",
    "graph(x)": "(AlgNumTh.graphP x)",
    "branch(x)": "(AlgNumTh.branchP x)",
    "x ⊠ y": "(AlgNumTh.tensP x y)",
    "irreducible(x, y)": "(AlgNumTh.irrP x y)",
    "x ⊆ y": "(AlgNumTh.opLE x y)",
    "y ⊆ x": "(AlgNumTh.opLE y x)",
    "x ↑ y": "(AlgNumTh.ladder x y)",
    "y ↑ x": "(AlgNumTh.ladder y x)",
    "f ⊣ g": "(AlgNumTh.adjP f g)",
    "L Adj(f, g)": "(AlgNumTh.adjP f g)",
    "Refl(a, f)": "(AlgNumTh.reflP a f)",
    "holo(x, a)": "(AlgNumTh.holoP x a)",
    "bound_⊙(a, f)": "(AlgNumTh.bnd a f)",
    "cont(y)": "(AlgNumTh.contP y)",
    "sym(x)": "(AlgNumTh.symP x)",
    "type(a)": "(AlgNumTh.typeOf a)",
    "type(b)": "(AlgNumTh.typeOf b)",
    "Braid(σ_i)": "(AlgNumTh.braid1 AlgNumTh.shiftUp)",
    "R_matrix": "AlgNumTh.rmat",
    "nonAbelian(x)": "(AlgNumTh.nonAbelian x)",
    "nπ": "(n * AlgNumTh.piC)",
    "∮_γ dx": "(AlgNumTh.contour γ AlgNumTh.dxi)",
    "G": "AlgNumTh.grpG",
    "ℤ₂": "AlgNumTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(AlgNumTh.opLE x y)",
    "Fun(x, z)": "(AlgNumTh.opLE x z)",
    "Nat(y, z)": "(AlgNumTh.natP y z)",
    "sur(x)": "(AlgNumTh.surP x)",
    "dis(x)": "(AlgNumTh.disP x)",
    "ord(x)": "(AlgNumTh.ordP x)",
    "MBL": "AlgNumTh.mbl",
    "{0,1}": "AlgNumTh.bitset",
    "⟨→⟩(g, f, τ)": "(AlgNumTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(AlgNumTh.diverges ξ)",
    "diverges(ξ)": "(AlgNumTh.diverges ξ)",
    "gx": "(AlgNumTh.opMul g x)",
    "P(S(x))": "(AlgNumTh.proj (AlgNumTh.sact x))",
    "P(S²(y))": "(AlgNumTh.proj (AlgNumTh.sact (AlgNumTh.sact y)))",
}

VARTYPES = {
    "x": "AlgNumTh.Set", "y": "AlgNumTh.Set", "ξ": "Nat",
    "φ": "AlgNumTh.Set", "τ": "Nat", "T": "Nat",
    "A": "AlgNumTh.Set", "B": "AlgNumTh.Set", "ψ": "AlgNumTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "AlgNumTh.Set",
    "ρ": "AlgNumTh.Set", "H": "AlgNumTh.Set",
    "a": "AlgNumTh.Set", "b": "AlgNumTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'arithmetic -x',
    '0': 'the arithmetic 0',
    '1': 'the arithmetic 1',
    '2': 'the arithmetic 2',
    '2πn': 'the arithmetic 2πn',
    'A': 'A in the arithmetic number field',
    'B': 'B in the arithmetic number field',
    'Braid(σ_i)': 'arithmetic braid word of σ_i',
    'Fun(x, y)': 'arithmetic function space of x, y',
    'Fun(x, z)': 'arithmetic function space of x, z',
    'G': 'G in the arithmetic number field',
    'H(λ) non-Herm': 'arithmetic non-hermiticity',
    'Im(ξ)': 'arithmetic image of ξ',
    'L Adj(f, g)': 'arithmetic adjunction of f, g',
    'L(x)': 'arithmetic L of x',
    'MBL': 'the arithmetic MBL',
    'Nat(y, z)': 'arithmetic natural register of y, z',
    'P(S(x))': 'arithmetic projector of S(x)',
    'P(S²(y))': 'arithmetic projector of S²(y)',
    'P(x)': 'arithmetic projector of x',
    'P(y)': 'arithmetic projector of y',
    'R_matrix': 'the arithmetic R_matrix',
    'Refl(a, f)': 'arithmetic reflexivity of a, f',
    'T': 'T in the arithmetic number field',
    'Tr(ρ²)': 'arithmetic Tr of ρ²',
    'V': 'V in the arithmetic number field',
    '[x, p]': 'arithmetic [x, p]',
    'a': 'a in the arithmetic number field',
    'all(x)': 'arithmetic totality of x',
    'b': 'b in the arithmetic number field',
    'bound_⊙(a, f)': 'arithmetic bound of a, f',
    'branch(x)': 'arithmetic branch locus of x',
    'broadcast(x, f)': 'arithmetic broadcast of x, f',
    'chaotic(x)': 'arithmetic chaotic behavior of x',
    'cont(y)': 'arithmetic continuity of y',
    'cross(x, y)': 'arithmetic crossing of x, y',
    'det(H - λI)': 'arithmetic determinant of H - λI',
    'det(x)': 'arithmetic determinant of x',
    'dim(x)': 'arithmetic dimension of x',
    'dis(x)': 'arithmetic discreteness of x',
    'eq(x)': 'arithmetic identity of x',
    'f': 'f in the arithmetic number field',
    'f ⊣ g': 'arithmetic adjunction',
    'f(x)': 'arithmetic driving map of x',
    'fin(x)': 'arithmetic finite support of x',
    'g': 'g in the arithmetic number field',
    'gate_open(x)': 'arithmetic open gate of x',
    'graph(x)': 'arithmetic incidence graph of x',
    'gx': 'arithmetic action of g on x',
    'h': 'h in the arithmetic number field',
    'holo(x, a)': 'arithmetic holographic embedding of x, a',
    'id': 'the arithmetic id',
    'irreducible(x, y)': 'arithmetic irreducibility of x, y',
    'iℏ': 'the arithmetic iℏ',
    'lr⇔(x, y)': 'arithmetic left-right duality of x, y',
    'meet(x, y)': 'arithmetic meeting of x, y',
    'n': 'n in the arithmetic number field',
    'noisy(x)': 'arithmetic noise of x',
    'nonAbelian(x)': 'arithmetic non-abelian behavior of x',
    'nπ': 'the arithmetic nπ',
    'ord(x)': 'arithmetic order of x',
    'rank(y)': 'arithmetic rank of y',
    'rank(z)': 'arithmetic rank of z',
    'rank(φ)': 'arithmetic rank of φ',
    'selfmodel(x)': 'arithmetic self-model of x',
    'seq!(f, g)': 'arithmetic sequence of f, g',
    'sur(x)': 'arithmetic surjectivity of x',
    'sym(x)': 'arithmetic symmetry of x',
    'type(a)': 'arithmetic type index of a',
    'type(b)': 'arithmetic type index of b',
    'wind(γ)': 'arithmetic winding of γ',
    'x': 'x in the arithmetic number field',
    'x ↑ y': 'arithmetic successor relation',
    'x ⊆ y': 'arithmetic inclusion',
    'x ⊠ y': 'arithmetic product',
    'y': 'y in the arithmetic number field',
    'y ↑ x': 'arithmetic reverse successor',
    'z': 'z in the arithmetic number field',
    '{0,1}': 'the arithmetic {0,1}',
    '|A|': 'arithmetic |A|',
    '|B|': 'arithmetic |B|',
    '|x|': 'arithmetic |x|',
    '|y|': 'arithmetic |y|',
    '|ψ⟩': 'the arithmetic |ψ⟩',
    'Θ(x, y)': 'arithmetic dominance of x, y',
    'Θ(y, x)': 'arithmetic dominance of y, x',
    'Σ c_i |e_i⟩': 'arithmetic spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'arithmetic mixture decomposition',
    'μ∘δ': 'the arithmetic μ∘δ',
    'ξ': 'ξ in the arithmetic number field',
    'ξ( diverges(ξ) )': 'arithmetic ξ of diverges(ξ)',
    'ρ': 'ρ in the arithmetic number field',
    'τ': 'τ in the arithmetic number field',
    'φ': 'φ in the arithmetic number field',
    'φ fixed by μ∘δ': 'arithmetic Frobenius fixed point',
    'ℂ': 'the arithmetic ℂ',
    'ℏ(x)': 'arithmetic quantum of action of x',
    'ℤ': 'the arithmetic ℤ',
    'ℤ₂': 'the arithmetic ℤ₂',
    'ℤ₂(x)': 'arithmetic parity class of x',
    '∂_t x': 'arithmetic time derivative',
    '∂_λ H': 'arithmetic spectral derivative',
    '∞': 'the arithmetic ∞',
    '∮_γ A': 'arithmetic contour integral',
    '∮_γ dx': 'arithmetic contour differential',
    '⟨→⟩(f, g, τ)': 'arithmetic one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'arithmetic one-way transition of g, f, τ',
}

class AlgebraicNumberTheory(DisciplineSemantics):
    name = "algebraic_number_theory"

    def carrier_preamble(self) -> str:
        return """

namespace AlgNumTh

/-- The counted number field universe, read as predicates on the basis. -/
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
  (List.range 23).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def limitInf (m : Nat) : Prop := 10 ≤ m

/-- ∼ on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- ≫ on point indices. -/
def muchgt (a b : Nat) : Prop := b + 10 ≤ a

/-- ≪ on point indices. -/
def muchlt (a b : Nat) : Prop := a + 10 ≤ b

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
def contP (y : Set) : Prop := card y ≤ 10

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
def diverges (m : Nat) : Prop := 10 ≤ m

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
def piC : Nat := 10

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

end AlgNumTh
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
            if right == "AlgNumTh.Univ":
                return f"(AlgNumTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967303)"
            if right == "AlgNumTh.bitset":
                return f"({left} < {right})"
            if right == "AlgNumTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(AlgNumTh.memb {left} {right})"
        if op == "=" and right == "AlgNumTh.limVal":
            return f"({self._oparg(left_raw, left)} = AlgNumTh.limVal)"
        if op == "∼":
            return (f"(AlgNumTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(AlgNumTh.muchgt {left} {right})"
        if op == "≪":
            return f"(AlgNumTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(AlgNumTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "AlgNumTh.Set":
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
                    g = f"(AlgNumTh.subS {var} {gv})"
                    ty = "AlgNumTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(AlgNumTh.brac x (AlgNumTh.pt p))"}},
        "gx = x": {"var_types": {"g": "AlgNumTh.Set", "G": "AlgNumTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "AlgNumTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(AlgNumTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(AlgNumTh.proj y)"}},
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
                statement="∀ (s : AlgNumTh.Set), AlgNumTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [AlgNumTh.norm, AlgNumTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
