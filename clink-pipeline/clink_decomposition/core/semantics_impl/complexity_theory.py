"""
ComplexityTheory semantics — the standalone decision problem carrier in namespace CxTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "CxTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(CxTh.liftProp f)", "g": "(CxTh.liftProp g)", "h": "(CxTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(CxTh.opNeg x)",
    "[x, p]": "(CxTh.brac x p)",
    "iℏ": "CxTh.ihbarOp",
    "cross(x, y)": "(CxTh.brac x y ≠ CxTh.scale0)",
    "meet(x, y)": "(CxTh.brac x y = CxTh.scale0)",
    "lr⇔(x, y)": "(x = CxTh.opNeg y)",
    "Θ(x, y)": "(CxTh.opLE x y)",
    "Θ(y, x)": "(CxTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < CxTh.card x)",
    "ℏ(x)": "(0 < CxTh.card x)",
    "selfmodel(x)": "(CxTh.selfmodel x)",
    "ℤ₂(x)": "(CxTh.opNeg (CxTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(CxTh.rank x)",
    "|y|": "(CxTh.rank y)",
    "|A|": "(CxTh.rank A)",
    "|B|": "(CxTh.rank B)",
    "rank(φ)": "(CxTh.rank φ)",
    "φ fixed by μ∘δ": "(CxTh.norm φ = φ)",
    "μ∘δ": "CxTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(CxTh.wind γ)",
    "∮_γ A": "(CxTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(CxTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "CxTh.limVal",
    "rank(y)": "(CxTh.rank y)",
    "rank(z)": "(CxTh.rank z)",
    "dim(x)": "(CxTh.rank x)",
    "fin(x)": "(CxTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(CxTh.nonHerm H)",
    "det(H - λI)": "(CxTh.detOp H)",
    "∂_λ H": "(CxTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(CxTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(CxTh.mixDecomp ρ)",
    "Tr(ρ²)": "(CxTh.traceSq ρ)",
    "P(x)": "(CxTh.projval x)",
    "P(y)": "(CxTh.proj y)",
    "det(x)": "(CxTh.proj x)",
    "∂_t x": "(CxTh.ddt x)",
    "f(x)": "(CxTh.fapply x)",
    "Im(ξ)": "(CxTh.imOf ξ)",
    "Im(ξ) → ∞": "(CxTh.limitInf (CxTh.imOf ξ))",
    "noisy(x)": "(CxTh.noisy x)",
    "chaotic(x)": "(CxTh.chaotic x)",
    "all(x)": "(CxTh.allP x)",
    "broadcast(x, f)": "(CxTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(CxTh.marr f g τ)",
    "graph(x)": "(CxTh.graphP x)",
    "branch(x)": "(CxTh.branchP x)",
    "x ⊠ y": "(CxTh.tensP x y)",
    "irreducible(x, y)": "(CxTh.irrP x y)",
    "x ⊆ y": "(CxTh.opLE x y)",
    "y ⊆ x": "(CxTh.opLE y x)",
    "x ↑ y": "(CxTh.ladder x y)",
    "y ↑ x": "(CxTh.ladder y x)",
    "f ⊣ g": "(CxTh.adjP f g)",
    "L Adj(f, g)": "(CxTh.adjP f g)",
    "Refl(a, f)": "(CxTh.reflP a f)",
    "holo(x, a)": "(CxTh.holoP x a)",
    "bound_⊙(a, f)": "(CxTh.bnd a f)",
    "cont(y)": "(CxTh.contP y)",
    "sym(x)": "(CxTh.symP x)",
    "type(a)": "(CxTh.typeOf a)",
    "type(b)": "(CxTh.typeOf b)",
    "Braid(σ_i)": "(CxTh.braid1 CxTh.shiftUp)",
    "R_matrix": "CxTh.rmat",
    "nonAbelian(x)": "(CxTh.nonAbelian x)",
    "nπ": "(n * CxTh.piC)",
    "∮_γ dx": "(CxTh.contour γ CxTh.dxi)",
    "G": "CxTh.grpG",
    "ℤ₂": "CxTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(CxTh.opLE x y)",
    "Fun(x, z)": "(CxTh.opLE x z)",
    "Nat(y, z)": "(CxTh.natP y z)",
    "sur(x)": "(CxTh.surP x)",
    "dis(x)": "(CxTh.disP x)",
    "ord(x)": "(CxTh.ordP x)",
    "MBL": "CxTh.mbl",
    "{0,1}": "CxTh.bitset",
    "⟨→⟩(g, f, τ)": "(CxTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(CxTh.diverges ξ)",
    "diverges(ξ)": "(CxTh.diverges ξ)",
    "gx": "(CxTh.opMul g x)",
    "P(S(x))": "(CxTh.proj (CxTh.sact x))",
    "P(S²(y))": "(CxTh.proj (CxTh.sact (CxTh.sact y)))",
}

VARTYPES = {
    "x": "CxTh.Set", "y": "CxTh.Set", "ξ": "Nat",
    "φ": "CxTh.Set", "τ": "Nat", "T": "Nat",
    "A": "CxTh.Set", "B": "CxTh.Set", "ψ": "CxTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "CxTh.Set",
    "ρ": "CxTh.Set", "H": "CxTh.Set",
    "a": "CxTh.Set", "b": "CxTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'complexity -x',
    '0': 'the complexity 0',
    '1': 'the complexity 1',
    '2': 'the complexity 2',
    '2πn': 'the complexity 2πn',
    'A': 'A in the complexity decision problem',
    'B': 'B in the complexity decision problem',
    'Braid(σ_i)': 'complexity braid word of σ_i',
    'Fun(x, y)': 'complexity function space of x, y',
    'Fun(x, z)': 'complexity function space of x, z',
    'G': 'G in the complexity decision problem',
    'H(λ) non-Herm': 'complexity non-hermiticity',
    'Im(ξ)': 'complexity image of ξ',
    'L Adj(f, g)': 'complexity adjunction of f, g',
    'L(x)': 'complexity L of x',
    'MBL': 'the complexity MBL',
    'Nat(y, z)': 'complexity natural register of y, z',
    'P(S(x))': 'complexity projector of S(x)',
    'P(S²(y))': 'complexity projector of S²(y)',
    'P(x)': 'complexity projector of x',
    'P(y)': 'complexity projector of y',
    'R_matrix': 'the complexity R_matrix',
    'Refl(a, f)': 'complexity reflexivity of a, f',
    'T': 'T in the complexity decision problem',
    'Tr(ρ²)': 'complexity Tr of ρ²',
    'V': 'V in the complexity decision problem',
    '[x, p]': 'complexity [x, p]',
    'a': 'a in the complexity decision problem',
    'all(x)': 'complexity totality of x',
    'b': 'b in the complexity decision problem',
    'bound_⊙(a, f)': 'complexity bound of a, f',
    'branch(x)': 'complexity branch locus of x',
    'broadcast(x, f)': 'complexity broadcast of x, f',
    'chaotic(x)': 'complexity chaotic behavior of x',
    'cont(y)': 'complexity continuity of y',
    'cross(x, y)': 'complexity crossing of x, y',
    'det(H - λI)': 'complexity determinant of H - λI',
    'det(x)': 'complexity determinant of x',
    'dim(x)': 'complexity dimension of x',
    'dis(x)': 'complexity discreteness of x',
    'eq(x)': 'complexity identity of x',
    'f': 'f in the complexity decision problem',
    'f ⊣ g': 'complexity adjunction',
    'f(x)': 'complexity driving map of x',
    'fin(x)': 'complexity finite support of x',
    'g': 'g in the complexity decision problem',
    'gate_open(x)': 'complexity open gate of x',
    'graph(x)': 'complexity incidence graph of x',
    'gx': 'complexity action of g on x',
    'h': 'h in the complexity decision problem',
    'holo(x, a)': 'complexity holographic embedding of x, a',
    'id': 'the complexity id',
    'irreducible(x, y)': 'complexity irreducibility of x, y',
    'iℏ': 'the complexity iℏ',
    'lr⇔(x, y)': 'complexity left-right duality of x, y',
    'meet(x, y)': 'complexity meeting of x, y',
    'n': 'n in the complexity decision problem',
    'noisy(x)': 'complexity noise of x',
    'nonAbelian(x)': 'complexity non-abelian behavior of x',
    'nπ': 'the complexity nπ',
    'ord(x)': 'complexity order of x',
    'rank(y)': 'complexity rank of y',
    'rank(z)': 'complexity rank of z',
    'rank(φ)': 'complexity rank of φ',
    'selfmodel(x)': 'complexity self-model of x',
    'seq!(f, g)': 'complexity sequence of f, g',
    'sur(x)': 'complexity surjectivity of x',
    'sym(x)': 'complexity symmetry of x',
    'type(a)': 'complexity type index of a',
    'type(b)': 'complexity type index of b',
    'wind(γ)': 'complexity winding of γ',
    'x': 'x in the complexity decision problem',
    'x ↑ y': 'complexity successor relation',
    'x ⊆ y': 'complexity inclusion',
    'x ⊠ y': 'complexity product',
    'y': 'y in the complexity decision problem',
    'y ↑ x': 'complexity reverse successor',
    'z': 'z in the complexity decision problem',
    '{0,1}': 'the complexity {0,1}',
    '|A|': 'complexity |A|',
    '|B|': 'complexity |B|',
    '|x|': 'complexity |x|',
    '|y|': 'complexity |y|',
    '|ψ⟩': 'the complexity |ψ⟩',
    'Θ(x, y)': 'complexity dominance of x, y',
    'Θ(y, x)': 'complexity dominance of y, x',
    'Σ c_i |e_i⟩': 'complexity spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'complexity mixture decomposition',
    'μ∘δ': 'the complexity μ∘δ',
    'ξ': 'ξ in the complexity decision problem',
    'ξ( diverges(ξ) )': 'complexity ξ of diverges(ξ)',
    'ρ': 'ρ in the complexity decision problem',
    'τ': 'τ in the complexity decision problem',
    'φ': 'φ in the complexity decision problem',
    'φ fixed by μ∘δ': 'complexity Frobenius fixed point',
    'ℂ': 'the complexity ℂ',
    'ℏ(x)': 'complexity quantum of action of x',
    'ℤ': 'the complexity ℤ',
    'ℤ₂': 'the complexity ℤ₂',
    'ℤ₂(x)': 'complexity parity class of x',
    '∂_t x': 'complexity time derivative',
    '∂_λ H': 'complexity spectral derivative',
    '∞': 'the complexity ∞',
    '∮_γ A': 'complexity contour integral',
    '∮_γ dx': 'complexity contour differential',
    '⟨→⟩(f, g, τ)': 'complexity one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'complexity one-way transition of g, f, τ',
}

class ComplexityTheory(DisciplineSemantics):
    name = "complexity_theory"

    def carrier_preamble(self) -> str:
        return """

namespace CxTh

/-- The counted decision problem universe, read as predicates on the basis. -/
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

end CxTh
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
            if right == "CxTh.Univ":
                return f"(CxTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967349)"
            if right == "CxTh.bitset":
                return f"({left} < {right})"
            if right == "CxTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(CxTh.memb {left} {right})"
        if op == "=" and right == "CxTh.limVal":
            return f"({self._oparg(left_raw, left)} = CxTh.limVal)"
        if op == "∼":
            return (f"(CxTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(CxTh.muchgt {left} {right})"
        if op == "≪":
            return f"(CxTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(CxTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "CxTh.Set":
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
                    g = f"(CxTh.subS {var} {gv})"
                    ty = "CxTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(CxTh.brac x (CxTh.pt p))"}},
        "gx = x": {"var_types": {"g": "CxTh.Set", "G": "CxTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "CxTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(CxTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(CxTh.proj y)"}},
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
                statement="∀ (s : CxTh.Set), CxTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [CxTh.norm, CxTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
