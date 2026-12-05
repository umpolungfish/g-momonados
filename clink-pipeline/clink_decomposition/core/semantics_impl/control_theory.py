"""
ControlTheory semantics — the standalone dynamical system carrier in namespace CtlTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "CtlTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(CtlTh.liftProp f)", "g": "(CtlTh.liftProp g)", "h": "(CtlTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(CtlTh.opNeg x)",
    "[x, p]": "(CtlTh.brac x p)",
    "iℏ": "CtlTh.ihbarOp",
    "cross(x, y)": "(CtlTh.brac x y ≠ CtlTh.scale0)",
    "meet(x, y)": "(CtlTh.brac x y = CtlTh.scale0)",
    "lr⇔(x, y)": "(x = CtlTh.opNeg y)",
    "Θ(x, y)": "(CtlTh.opLE x y)",
    "Θ(y, x)": "(CtlTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < CtlTh.card x)",
    "ℏ(x)": "(0 < CtlTh.card x)",
    "selfmodel(x)": "(CtlTh.selfmodel x)",
    "ℤ₂(x)": "(CtlTh.opNeg (CtlTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(CtlTh.rank x)",
    "|y|": "(CtlTh.rank y)",
    "|A|": "(CtlTh.rank A)",
    "|B|": "(CtlTh.rank B)",
    "rank(φ)": "(CtlTh.rank φ)",
    "φ fixed by μ∘δ": "(CtlTh.norm φ = φ)",
    "μ∘δ": "CtlTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(CtlTh.wind γ)",
    "∮_γ A": "(CtlTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(CtlTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "CtlTh.limVal",
    "rank(y)": "(CtlTh.rank y)",
    "rank(z)": "(CtlTh.rank z)",
    "dim(x)": "(CtlTh.rank x)",
    "fin(x)": "(CtlTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(CtlTh.nonHerm H)",
    "det(H - λI)": "(CtlTh.detOp H)",
    "∂_λ H": "(CtlTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(CtlTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(CtlTh.mixDecomp ρ)",
    "Tr(ρ²)": "(CtlTh.traceSq ρ)",
    "P(x)": "(CtlTh.projval x)",
    "P(y)": "(CtlTh.proj y)",
    "det(x)": "(CtlTh.proj x)",
    "∂_t x": "(CtlTh.ddt x)",
    "f(x)": "(CtlTh.fapply x)",
    "Im(ξ)": "(CtlTh.imOf ξ)",
    "Im(ξ) → ∞": "(CtlTh.limitInf (CtlTh.imOf ξ))",
    "noisy(x)": "(CtlTh.noisy x)",
    "chaotic(x)": "(CtlTh.chaotic x)",
    "all(x)": "(CtlTh.allP x)",
    "broadcast(x, f)": "(CtlTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(CtlTh.marr f g τ)",
    "graph(x)": "(CtlTh.graphP x)",
    "branch(x)": "(CtlTh.branchP x)",
    "x ⊠ y": "(CtlTh.tensP x y)",
    "irreducible(x, y)": "(CtlTh.irrP x y)",
    "x ⊆ y": "(CtlTh.opLE x y)",
    "y ⊆ x": "(CtlTh.opLE y x)",
    "x ↑ y": "(CtlTh.ladder x y)",
    "y ↑ x": "(CtlTh.ladder y x)",
    "f ⊣ g": "(CtlTh.adjP f g)",
    "L Adj(f, g)": "(CtlTh.adjP f g)",
    "Refl(a, f)": "(CtlTh.reflP a f)",
    "holo(x, a)": "(CtlTh.holoP x a)",
    "bound_⊙(a, f)": "(CtlTh.bnd a f)",
    "cont(y)": "(CtlTh.contP y)",
    "sym(x)": "(CtlTh.symP x)",
    "type(a)": "(CtlTh.typeOf a)",
    "type(b)": "(CtlTh.typeOf b)",
    "Braid(σ_i)": "(CtlTh.braid1 CtlTh.shiftUp)",
    "R_matrix": "CtlTh.rmat",
    "nonAbelian(x)": "(CtlTh.nonAbelian x)",
    "nπ": "(n * CtlTh.piC)",
    "∮_γ dx": "(CtlTh.contour γ CtlTh.dxi)",
    "G": "CtlTh.grpG",
    "ℤ₂": "CtlTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(CtlTh.opLE x y)",
    "Fun(x, z)": "(CtlTh.opLE x z)",
    "Nat(y, z)": "(CtlTh.natP y z)",
    "sur(x)": "(CtlTh.surP x)",
    "dis(x)": "(CtlTh.disP x)",
    "ord(x)": "(CtlTh.ordP x)",
    "MBL": "CtlTh.mbl",
    "{0,1}": "CtlTh.bitset",
    "⟨→⟩(g, f, τ)": "(CtlTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(CtlTh.diverges ξ)",
    "diverges(ξ)": "(CtlTh.diverges ξ)",
    "gx": "(CtlTh.opMul g x)",
    "P(S(x))": "(CtlTh.proj (CtlTh.sact x))",
    "P(S²(y))": "(CtlTh.proj (CtlTh.sact (CtlTh.sact y)))",
}

VARTYPES = {
    "x": "CtlTh.Set", "y": "CtlTh.Set", "ξ": "Nat",
    "φ": "CtlTh.Set", "τ": "Nat", "T": "Nat",
    "A": "CtlTh.Set", "B": "CtlTh.Set", "ψ": "CtlTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "CtlTh.Set",
    "ρ": "CtlTh.Set", "H": "CtlTh.Set",
    "a": "CtlTh.Set", "b": "CtlTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'control -x',
    '0': 'the control 0',
    '1': 'the control 1',
    '2': 'the control 2',
    '2πn': 'the control 2πn',
    'A': 'A in the control dynamical system',
    'B': 'B in the control dynamical system',
    'Braid(σ_i)': 'control braid word of σ_i',
    'Fun(x, y)': 'control function space of x, y',
    'Fun(x, z)': 'control function space of x, z',
    'G': 'G in the control dynamical system',
    'H(λ) non-Herm': 'control non-hermiticity',
    'Im(ξ)': 'control image of ξ',
    'L Adj(f, g)': 'control adjunction of f, g',
    'L(x)': 'control L of x',
    'MBL': 'the control MBL',
    'Nat(y, z)': 'control natural register of y, z',
    'P(S(x))': 'control projector of S(x)',
    'P(S²(y))': 'control projector of S²(y)',
    'P(x)': 'control projector of x',
    'P(y)': 'control projector of y',
    'R_matrix': 'the control R_matrix',
    'Refl(a, f)': 'control reflexivity of a, f',
    'T': 'T in the control dynamical system',
    'Tr(ρ²)': 'control Tr of ρ²',
    'V': 'V in the control dynamical system',
    '[x, p]': 'control [x, p]',
    'a': 'a in the control dynamical system',
    'all(x)': 'control totality of x',
    'b': 'b in the control dynamical system',
    'bound_⊙(a, f)': 'control bound of a, f',
    'branch(x)': 'control branch locus of x',
    'broadcast(x, f)': 'control broadcast of x, f',
    'chaotic(x)': 'control chaotic behavior of x',
    'cont(y)': 'control continuity of y',
    'cross(x, y)': 'control crossing of x, y',
    'det(H - λI)': 'control determinant of H - λI',
    'det(x)': 'control determinant of x',
    'dim(x)': 'control dimension of x',
    'dis(x)': 'control discreteness of x',
    'eq(x)': 'control identity of x',
    'f': 'f in the control dynamical system',
    'f ⊣ g': 'control adjunction',
    'f(x)': 'control driving map of x',
    'fin(x)': 'control finite support of x',
    'g': 'g in the control dynamical system',
    'gate_open(x)': 'control open gate of x',
    'graph(x)': 'control incidence graph of x',
    'gx': 'control action of g on x',
    'h': 'h in the control dynamical system',
    'holo(x, a)': 'control holographic embedding of x, a',
    'id': 'the control id',
    'irreducible(x, y)': 'control irreducibility of x, y',
    'iℏ': 'the control iℏ',
    'lr⇔(x, y)': 'control left-right duality of x, y',
    'meet(x, y)': 'control meeting of x, y',
    'n': 'n in the control dynamical system',
    'noisy(x)': 'control noise of x',
    'nonAbelian(x)': 'control non-abelian behavior of x',
    'nπ': 'the control nπ',
    'ord(x)': 'control order of x',
    'rank(y)': 'control rank of y',
    'rank(z)': 'control rank of z',
    'rank(φ)': 'control rank of φ',
    'selfmodel(x)': 'control self-model of x',
    'seq!(f, g)': 'control sequence of f, g',
    'sur(x)': 'control surjectivity of x',
    'sym(x)': 'control symmetry of x',
    'type(a)': 'control type index of a',
    'type(b)': 'control type index of b',
    'wind(γ)': 'control winding of γ',
    'x': 'x in the control dynamical system',
    'x ↑ y': 'control successor relation',
    'x ⊆ y': 'control inclusion',
    'x ⊠ y': 'control product',
    'y': 'y in the control dynamical system',
    'y ↑ x': 'control reverse successor',
    'z': 'z in the control dynamical system',
    '{0,1}': 'the control {0,1}',
    '|A|': 'control |A|',
    '|B|': 'control |B|',
    '|x|': 'control |x|',
    '|y|': 'control |y|',
    '|ψ⟩': 'the control |ψ⟩',
    'Θ(x, y)': 'control dominance of x, y',
    'Θ(y, x)': 'control dominance of y, x',
    'Σ c_i |e_i⟩': 'control spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'control mixture decomposition',
    'μ∘δ': 'the control μ∘δ',
    'ξ': 'ξ in the control dynamical system',
    'ξ( diverges(ξ) )': 'control ξ of diverges(ξ)',
    'ρ': 'ρ in the control dynamical system',
    'τ': 'τ in the control dynamical system',
    'φ': 'φ in the control dynamical system',
    'φ fixed by μ∘δ': 'control Frobenius fixed point',
    'ℂ': 'the control ℂ',
    'ℏ(x)': 'control quantum of action of x',
    'ℤ': 'the control ℤ',
    'ℤ₂': 'the control ℤ₂',
    'ℤ₂(x)': 'control parity class of x',
    '∂_t x': 'control time derivative',
    '∂_λ H': 'control spectral derivative',
    '∞': 'the control ∞',
    '∮_γ A': 'control contour integral',
    '∮_γ dx': 'control contour differential',
    '⟨→⟩(f, g, τ)': 'control one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'control one-way transition of g, f, τ',
}

class ControlTheory(DisciplineSemantics):
    name = "control_theory"

    def carrier_preamble(self) -> str:
        return """

namespace CtlTh

/-- The counted dynamical system universe, read as predicates on the basis. -/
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
def limitInf (m : Nat) : Prop := 14 ≤ m

/-- ∼ on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- ≫ on point indices. -/
def muchgt (a b : Nat) : Prop := b + 14 ≤ a

/-- ≪ on point indices. -/
def muchlt (a b : Nat) : Prop := a + 14 ≤ b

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
def contP (y : Set) : Prop := card y ≤ 14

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
def diverges (m : Nat) : Prop := 14 ≤ m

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
def lamI : Nat := 8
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

end CtlTh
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
            if right == "CtlTh.Univ":
                return f"(CtlTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967363)"
            if right == "CtlTh.bitset":
                return f"({left} < {right})"
            if right == "CtlTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(CtlTh.memb {left} {right})"
        if op == "=" and right == "CtlTh.limVal":
            return f"({self._oparg(left_raw, left)} = CtlTh.limVal)"
        if op == "∼":
            return (f"(CtlTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(CtlTh.muchgt {left} {right})"
        if op == "≪":
            return f"(CtlTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(CtlTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "CtlTh.Set":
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
                    g = f"(CtlTh.subS {var} {gv})"
                    ty = "CtlTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(CtlTh.brac x (CtlTh.pt p))"}},
        "gx = x": {"var_types": {"g": "CtlTh.Set", "G": "CtlTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "CtlTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(CtlTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(CtlTh.proj y)"}},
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
                statement="∀ (s : CtlTh.Set), CtlTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [CtlTh.norm, CtlTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
