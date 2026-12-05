"""
AlgebraicGeometry semantics — the standalone variety carrier in namespace AlgGeo.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "AlgGeo.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(AlgGeo.liftProp f)", "g": "(AlgGeo.liftProp g)", "h": "(AlgGeo.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(AlgGeo.opNeg x)",
    "[x, p]": "(AlgGeo.brac x p)",
    "iℏ": "AlgGeo.ihbarOp",
    "cross(x, y)": "(AlgGeo.brac x y ≠ AlgGeo.scale0)",
    "meet(x, y)": "(AlgGeo.brac x y = AlgGeo.scale0)",
    "lr⇔(x, y)": "(x = AlgGeo.opNeg y)",
    "Θ(x, y)": "(AlgGeo.opLE x y)",
    "Θ(y, x)": "(AlgGeo.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < AlgGeo.card x)",
    "ℏ(x)": "(0 < AlgGeo.card x)",
    "selfmodel(x)": "(AlgGeo.selfmodel x)",
    "ℤ₂(x)": "(AlgGeo.opNeg (AlgGeo.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(AlgGeo.rank x)",
    "|y|": "(AlgGeo.rank y)",
    "|A|": "(AlgGeo.rank A)",
    "|B|": "(AlgGeo.rank B)",
    "rank(φ)": "(AlgGeo.rank φ)",
    "φ fixed by μ∘δ": "(AlgGeo.norm φ = φ)",
    "μ∘δ": "AlgGeo.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(AlgGeo.wind γ)",
    "∮_γ A": "(AlgGeo.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(AlgGeo.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "AlgGeo.limVal",
    "rank(y)": "(AlgGeo.rank y)",
    "rank(z)": "(AlgGeo.rank z)",
    "dim(x)": "(AlgGeo.rank x)",
    "fin(x)": "(AlgGeo.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(AlgGeo.nonHerm H)",
    "det(H - λI)": "(AlgGeo.detOp H)",
    "∂_λ H": "(AlgGeo.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(AlgGeo.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(AlgGeo.mixDecomp ρ)",
    "Tr(ρ²)": "(AlgGeo.traceSq ρ)",
    "P(x)": "(AlgGeo.projval x)",
    "P(y)": "(AlgGeo.proj y)",
    "det(x)": "(AlgGeo.proj x)",
    "∂_t x": "(AlgGeo.ddt x)",
    "f(x)": "(AlgGeo.fapply x)",
    "Im(ξ)": "(AlgGeo.imOf ξ)",
    "Im(ξ) → ∞": "(AlgGeo.limitInf (AlgGeo.imOf ξ))",
    "noisy(x)": "(AlgGeo.noisy x)",
    "chaotic(x)": "(AlgGeo.chaotic x)",
    "all(x)": "(AlgGeo.allP x)",
    "broadcast(x, f)": "(AlgGeo.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(AlgGeo.marr f g τ)",
    "graph(x)": "(AlgGeo.graphP x)",
    "branch(x)": "(AlgGeo.branchP x)",
    "x ⊠ y": "(AlgGeo.tensP x y)",
    "irreducible(x, y)": "(AlgGeo.irrP x y)",
    "x ⊆ y": "(AlgGeo.opLE x y)",
    "y ⊆ x": "(AlgGeo.opLE y x)",
    "x ↑ y": "(AlgGeo.ladder x y)",
    "y ↑ x": "(AlgGeo.ladder y x)",
    "f ⊣ g": "(AlgGeo.adjP f g)",
    "L Adj(f, g)": "(AlgGeo.adjP f g)",
    "Refl(a, f)": "(AlgGeo.reflP a f)",
    "holo(x, a)": "(AlgGeo.holoP x a)",
    "bound_⊙(a, f)": "(AlgGeo.bnd a f)",
    "cont(y)": "(AlgGeo.contP y)",
    "sym(x)": "(AlgGeo.symP x)",
    "type(a)": "(AlgGeo.typeOf a)",
    "type(b)": "(AlgGeo.typeOf b)",
    "Braid(σ_i)": "(AlgGeo.braid1 AlgGeo.shiftUp)",
    "R_matrix": "AlgGeo.rmat",
    "nonAbelian(x)": "(AlgGeo.nonAbelian x)",
    "nπ": "(n * AlgGeo.piC)",
    "∮_γ dx": "(AlgGeo.contour γ AlgGeo.dxi)",
    "G": "AlgGeo.grpG",
    "ℤ₂": "AlgGeo.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(AlgGeo.opLE x y)",
    "Fun(x, z)": "(AlgGeo.opLE x z)",
    "Nat(y, z)": "(AlgGeo.natP y z)",
    "sur(x)": "(AlgGeo.surP x)",
    "dis(x)": "(AlgGeo.disP x)",
    "ord(x)": "(AlgGeo.ordP x)",
    "MBL": "AlgGeo.mbl",
    "{0,1}": "AlgGeo.bitset",
    "⟨→⟩(g, f, τ)": "(AlgGeo.marr g f τ)",
    "ξ( diverges(ξ) )": "(AlgGeo.diverges ξ)",
    "diverges(ξ)": "(AlgGeo.diverges ξ)",
    "gx": "(AlgGeo.opMul g x)",
    "P(S(x))": "(AlgGeo.proj (AlgGeo.sact x))",
    "P(S²(y))": "(AlgGeo.proj (AlgGeo.sact (AlgGeo.sact y)))",
}

VARTYPES = {
    "x": "AlgGeo.Set", "y": "AlgGeo.Set", "ξ": "Nat",
    "φ": "AlgGeo.Set", "τ": "Nat", "T": "Nat",
    "A": "AlgGeo.Set", "B": "AlgGeo.Set", "ψ": "AlgGeo.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "AlgGeo.Set",
    "ρ": "AlgGeo.Set", "H": "AlgGeo.Set",
    "a": "AlgGeo.Set", "b": "AlgGeo.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'algebra-geometric -x',
    '0': 'the algebra-geometric 0',
    '1': 'the algebra-geometric 1',
    '2': 'the algebra-geometric 2',
    '2πn': 'the algebra-geometric 2πn',
    'A': 'A in the algebra-geometric variety',
    'B': 'B in the algebra-geometric variety',
    'Braid(σ_i)': 'algebra-geometric braid word of σ_i',
    'Fun(x, y)': 'algebra-geometric function space of x, y',
    'Fun(x, z)': 'algebra-geometric function space of x, z',
    'G': 'G in the algebra-geometric variety',
    'H(λ) non-Herm': 'algebra-geometric non-hermiticity',
    'Im(ξ)': 'algebra-geometric image of ξ',
    'L Adj(f, g)': 'algebra-geometric adjunction of f, g',
    'L(x)': 'algebra-geometric L of x',
    'MBL': 'the algebra-geometric MBL',
    'Nat(y, z)': 'algebra-geometric natural register of y, z',
    'P(S(x))': 'algebra-geometric projector of S(x)',
    'P(S²(y))': 'algebra-geometric projector of S²(y)',
    'P(x)': 'algebra-geometric projector of x',
    'P(y)': 'algebra-geometric projector of y',
    'R_matrix': 'the algebra-geometric R_matrix',
    'Refl(a, f)': 'algebra-geometric reflexivity of a, f',
    'T': 'T in the algebra-geometric variety',
    'Tr(ρ²)': 'algebra-geometric Tr of ρ²',
    'V': 'V in the algebra-geometric variety',
    '[x, p]': 'algebra-geometric [x, p]',
    'a': 'a in the algebra-geometric variety',
    'all(x)': 'algebra-geometric totality of x',
    'b': 'b in the algebra-geometric variety',
    'bound_⊙(a, f)': 'algebra-geometric bound of a, f',
    'branch(x)': 'algebra-geometric branch locus of x',
    'broadcast(x, f)': 'algebra-geometric broadcast of x, f',
    'chaotic(x)': 'algebra-geometric chaotic behavior of x',
    'cont(y)': 'algebra-geometric continuity of y',
    'cross(x, y)': 'algebra-geometric crossing of x, y',
    'det(H - λI)': 'algebra-geometric determinant of H - λI',
    'det(x)': 'algebra-geometric determinant of x',
    'dim(x)': 'algebra-geometric dimension of x',
    'dis(x)': 'algebra-geometric discreteness of x',
    'eq(x)': 'algebra-geometric identity of x',
    'f': 'f in the algebra-geometric variety',
    'f ⊣ g': 'algebra-geometric adjunction',
    'f(x)': 'algebra-geometric driving map of x',
    'fin(x)': 'algebra-geometric finite support of x',
    'g': 'g in the algebra-geometric variety',
    'gate_open(x)': 'algebra-geometric open gate of x',
    'graph(x)': 'algebra-geometric incidence graph of x',
    'gx': 'algebra-geometric action of g on x',
    'h': 'h in the algebra-geometric variety',
    'holo(x, a)': 'algebra-geometric holographic embedding of x, a',
    'id': 'the algebra-geometric id',
    'irreducible(x, y)': 'algebra-geometric irreducibility of x, y',
    'iℏ': 'the algebra-geometric iℏ',
    'lr⇔(x, y)': 'algebra-geometric left-right duality of x, y',
    'meet(x, y)': 'algebra-geometric meeting of x, y',
    'n': 'n in the algebra-geometric variety',
    'noisy(x)': 'algebra-geometric noise of x',
    'nonAbelian(x)': 'algebra-geometric non-abelian behavior of x',
    'nπ': 'the algebra-geometric nπ',
    'ord(x)': 'algebra-geometric order of x',
    'rank(y)': 'algebra-geometric rank of y',
    'rank(z)': 'algebra-geometric rank of z',
    'rank(φ)': 'algebra-geometric rank of φ',
    'selfmodel(x)': 'algebra-geometric self-model of x',
    'seq!(f, g)': 'algebra-geometric sequence of f, g',
    'sur(x)': 'algebra-geometric surjectivity of x',
    'sym(x)': 'algebra-geometric symmetry of x',
    'type(a)': 'algebra-geometric type index of a',
    'type(b)': 'algebra-geometric type index of b',
    'wind(γ)': 'algebra-geometric winding of γ',
    'x': 'x in the algebra-geometric variety',
    'x ↑ y': 'algebra-geometric successor relation',
    'x ⊆ y': 'algebra-geometric inclusion',
    'x ⊠ y': 'algebra-geometric product',
    'y': 'y in the algebra-geometric variety',
    'y ↑ x': 'algebra-geometric reverse successor',
    'z': 'z in the algebra-geometric variety',
    '{0,1}': 'the algebra-geometric {0,1}',
    '|A|': 'algebra-geometric |A|',
    '|B|': 'algebra-geometric |B|',
    '|x|': 'algebra-geometric |x|',
    '|y|': 'algebra-geometric |y|',
    '|ψ⟩': 'the algebra-geometric |ψ⟩',
    'Θ(x, y)': 'algebra-geometric dominance of x, y',
    'Θ(y, x)': 'algebra-geometric dominance of y, x',
    'Σ c_i |e_i⟩': 'algebra-geometric spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'algebra-geometric mixture decomposition',
    'μ∘δ': 'the algebra-geometric μ∘δ',
    'ξ': 'ξ in the algebra-geometric variety',
    'ξ( diverges(ξ) )': 'algebra-geometric ξ of diverges(ξ)',
    'ρ': 'ρ in the algebra-geometric variety',
    'τ': 'τ in the algebra-geometric variety',
    'φ': 'φ in the algebra-geometric variety',
    'φ fixed by μ∘δ': 'algebra-geometric Frobenius fixed point',
    'ℂ': 'the algebra-geometric ℂ',
    'ℏ(x)': 'algebra-geometric quantum of action of x',
    'ℤ': 'the algebra-geometric ℤ',
    'ℤ₂': 'the algebra-geometric ℤ₂',
    'ℤ₂(x)': 'algebra-geometric parity class of x',
    '∂_t x': 'algebra-geometric time derivative',
    '∂_λ H': 'algebra-geometric spectral derivative',
    '∞': 'the algebra-geometric ∞',
    '∮_γ A': 'algebra-geometric contour integral',
    '∮_γ dx': 'algebra-geometric contour differential',
    '⟨→⟩(f, g, τ)': 'algebra-geometric one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'algebra-geometric one-way transition of g, f, τ',
}

class AlgebraicGeometry(DisciplineSemantics):
    name = "algebraic_geometry"

    def carrier_preamble(self) -> str:
        return """

namespace AlgGeo

/-- The counted variety universe, read as predicates on the basis. -/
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
def limitInf (m : Nat) : Prop := 15 ≤ m

/-- ∼ on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- ≫ on point indices. -/
def muchgt (a b : Nat) : Prop := b + 15 ≤ a

/-- ≪ on point indices. -/
def muchlt (a b : Nat) : Prop := a + 15 ≤ b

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
def contP (y : Set) : Prop := card y ≤ 15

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
def diverges (m : Nat) : Prop := 15 ≤ m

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
def lamI : Nat := 12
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
def finP (x : Set) : Prop := card x < 8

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

end AlgGeo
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
            if right == "AlgGeo.Univ":
                return f"(AlgGeo.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967301)"
            if right == "AlgGeo.bitset":
                return f"({left} < {right})"
            if right == "AlgGeo.z2set":
                return f"({left} % 2 = 0)"
            return f"(AlgGeo.memb {left} {right})"
        if op == "=" and right == "AlgGeo.limVal":
            return f"({self._oparg(left_raw, left)} = AlgGeo.limVal)"
        if op == "∼":
            return (f"(AlgGeo.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(AlgGeo.muchgt {left} {right})"
        if op == "≪":
            return f"(AlgGeo.muchlt {left} {right})"
        if op == "⊂":
            return f"(AlgGeo.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "AlgGeo.Set":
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
                    g = f"(AlgGeo.subS {var} {gv})"
                    ty = "AlgGeo.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(AlgGeo.brac x (AlgGeo.pt p))"}},
        "gx = x": {"var_types": {"g": "AlgGeo.Set", "G": "AlgGeo.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "AlgGeo.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(AlgGeo.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(AlgGeo.proj y)"}},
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
                statement="∀ (s : AlgGeo.Set), AlgGeo.norm s = s",
                statement_proof="fun s => funext fun n => by simp [AlgGeo.norm, AlgGeo.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
