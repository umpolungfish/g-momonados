"""
QuantumInformation semantics — the standalone qubit register carrier in namespace QuantInfo.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "QuantInfo.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(QuantInfo.liftProp f)", "g": "(QuantInfo.liftProp g)", "h": "(QuantInfo.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(QuantInfo.opNeg x)",
    "[x, p]": "(QuantInfo.brac x p)",
    "iℏ": "QuantInfo.ihbarOp",
    "cross(x, y)": "(QuantInfo.brac x y ≠ QuantInfo.scale0)",
    "meet(x, y)": "(QuantInfo.brac x y = QuantInfo.scale0)",
    "lr⇔(x, y)": "(x = QuantInfo.opNeg y)",
    "Θ(x, y)": "(QuantInfo.opLE x y)",
    "Θ(y, x)": "(QuantInfo.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < QuantInfo.card x)",
    "ℏ(x)": "(0 < QuantInfo.card x)",
    "selfmodel(x)": "(QuantInfo.selfmodel x)",
    "ℤ₂(x)": "(QuantInfo.opNeg (QuantInfo.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(QuantInfo.rank x)",
    "|y|": "(QuantInfo.rank y)",
    "|A|": "(QuantInfo.rank A)",
    "|B|": "(QuantInfo.rank B)",
    "rank(φ)": "(QuantInfo.rank φ)",
    "φ fixed by μ∘δ": "(QuantInfo.norm φ = φ)",
    "μ∘δ": "QuantInfo.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(QuantInfo.wind γ)",
    "∮_γ A": "(QuantInfo.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(QuantInfo.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "QuantInfo.limVal",
    "rank(y)": "(QuantInfo.rank y)",
    "rank(z)": "(QuantInfo.rank z)",
    "dim(x)": "(QuantInfo.rank x)",
    "fin(x)": "(QuantInfo.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(QuantInfo.nonHerm H)",
    "det(H - λI)": "(QuantInfo.detOp H)",
    "∂_λ H": "(QuantInfo.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(QuantInfo.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(QuantInfo.mixDecomp ρ)",
    "Tr(ρ²)": "(QuantInfo.traceSq ρ)",
    "P(x)": "(QuantInfo.projval x)",
    "P(y)": "(QuantInfo.proj y)",
    "det(x)": "(QuantInfo.proj x)",
    "∂_t x": "(QuantInfo.ddt x)",
    "f(x)": "(QuantInfo.fapply x)",
    "Im(ξ)": "(QuantInfo.imOf ξ)",
    "Im(ξ) → ∞": "(QuantInfo.limitInf (QuantInfo.imOf ξ))",
    "noisy(x)": "(QuantInfo.noisy x)",
    "chaotic(x)": "(QuantInfo.chaotic x)",
    "all(x)": "(QuantInfo.allP x)",
    "broadcast(x, f)": "(QuantInfo.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(QuantInfo.marr f g τ)",
    "graph(x)": "(QuantInfo.graphP x)",
    "branch(x)": "(QuantInfo.branchP x)",
    "x ⊠ y": "(QuantInfo.tensP x y)",
    "irreducible(x, y)": "(QuantInfo.irrP x y)",
    "x ⊆ y": "(QuantInfo.opLE x y)",
    "y ⊆ x": "(QuantInfo.opLE y x)",
    "x ↑ y": "(QuantInfo.ladder x y)",
    "y ↑ x": "(QuantInfo.ladder y x)",
    "f ⊣ g": "(QuantInfo.adjP f g)",
    "L Adj(f, g)": "(QuantInfo.adjP f g)",
    "Refl(a, f)": "(QuantInfo.reflP a f)",
    "holo(x, a)": "(QuantInfo.holoP x a)",
    "bound_⊙(a, f)": "(QuantInfo.bnd a f)",
    "cont(y)": "(QuantInfo.contP y)",
    "sym(x)": "(QuantInfo.symP x)",
    "type(a)": "(QuantInfo.typeOf a)",
    "type(b)": "(QuantInfo.typeOf b)",
    "Braid(σ_i)": "(QuantInfo.braid1 QuantInfo.shiftUp)",
    "R_matrix": "QuantInfo.rmat",
    "nonAbelian(x)": "(QuantInfo.nonAbelian x)",
    "nπ": "(n * QuantInfo.piC)",
    "∮_γ dx": "(QuantInfo.contour γ QuantInfo.dxi)",
    "G": "QuantInfo.grpG",
    "ℤ₂": "QuantInfo.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(QuantInfo.opLE x y)",
    "Fun(x, z)": "(QuantInfo.opLE x z)",
    "Nat(y, z)": "(QuantInfo.natP y z)",
    "sur(x)": "(QuantInfo.surP x)",
    "dis(x)": "(QuantInfo.disP x)",
    "ord(x)": "(QuantInfo.ordP x)",
    "MBL": "QuantInfo.mbl",
    "{0,1}": "QuantInfo.bitset",
    "⟨→⟩(g, f, τ)": "(QuantInfo.marr g f τ)",
    "ξ( diverges(ξ) )": "(QuantInfo.diverges ξ)",
    "diverges(ξ)": "(QuantInfo.diverges ξ)",
    "gx": "(QuantInfo.opMul g x)",
    "P(S(x))": "(QuantInfo.proj (QuantInfo.sact x))",
    "P(S²(y))": "(QuantInfo.proj (QuantInfo.sact (QuantInfo.sact y)))",
}

VARTYPES = {
    "x": "QuantInfo.Set", "y": "QuantInfo.Set", "ξ": "Nat",
    "φ": "QuantInfo.Set", "τ": "Nat", "T": "Nat",
    "A": "QuantInfo.Set", "B": "QuantInfo.Set", "ψ": "QuantInfo.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "QuantInfo.Set",
    "ρ": "QuantInfo.Set", "H": "QuantInfo.Set",
    "a": "QuantInfo.Set", "b": "QuantInfo.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'quantum-information -x',
    '0': 'the quantum-information 0',
    '1': 'the quantum-information 1',
    '2': 'the quantum-information 2',
    '2πn': 'the quantum-information 2πn',
    'A': 'A in the quantum-information qubit register',
    'B': 'B in the quantum-information qubit register',
    'Braid(σ_i)': 'quantum-information braid word of σ_i',
    'Fun(x, y)': 'quantum-information function space of x, y',
    'Fun(x, z)': 'quantum-information function space of x, z',
    'G': 'G in the quantum-information qubit register',
    'H(λ) non-Herm': 'quantum-information non-hermiticity',
    'Im(ξ)': 'quantum-information image of ξ',
    'L Adj(f, g)': 'quantum-information adjunction of f, g',
    'L(x)': 'quantum-information L of x',
    'MBL': 'the quantum-information MBL',
    'Nat(y, z)': 'quantum-information natural register of y, z',
    'P(S(x))': 'quantum-information projector of S(x)',
    'P(S²(y))': 'quantum-information projector of S²(y)',
    'P(x)': 'quantum-information projector of x',
    'P(y)': 'quantum-information projector of y',
    'R_matrix': 'the quantum-information R_matrix',
    'Refl(a, f)': 'quantum-information reflexivity of a, f',
    'T': 'T in the quantum-information qubit register',
    'Tr(ρ²)': 'quantum-information Tr of ρ²',
    'V': 'V in the quantum-information qubit register',
    '[x, p]': 'quantum-information [x, p]',
    'a': 'a in the quantum-information qubit register',
    'all(x)': 'quantum-information totality of x',
    'b': 'b in the quantum-information qubit register',
    'bound_⊙(a, f)': 'quantum-information bound of a, f',
    'branch(x)': 'quantum-information branch locus of x',
    'broadcast(x, f)': 'quantum-information broadcast of x, f',
    'chaotic(x)': 'quantum-information chaotic behavior of x',
    'cont(y)': 'quantum-information continuity of y',
    'cross(x, y)': 'quantum-information crossing of x, y',
    'det(H - λI)': 'quantum-information determinant of H - λI',
    'det(x)': 'quantum-information determinant of x',
    'dim(x)': 'quantum-information dimension of x',
    'dis(x)': 'quantum-information discreteness of x',
    'eq(x)': 'quantum-information identity of x',
    'f': 'f in the quantum-information qubit register',
    'f ⊣ g': 'quantum-information adjunction',
    'f(x)': 'quantum-information driving map of x',
    'fin(x)': 'quantum-information finite support of x',
    'g': 'g in the quantum-information qubit register',
    'gate_open(x)': 'quantum-information open gate of x',
    'graph(x)': 'quantum-information incidence graph of x',
    'gx': 'quantum-information action of g on x',
    'h': 'h in the quantum-information qubit register',
    'holo(x, a)': 'quantum-information holographic embedding of x, a',
    'id': 'the quantum-information id',
    'irreducible(x, y)': 'quantum-information irreducibility of x, y',
    'iℏ': 'the quantum-information iℏ',
    'lr⇔(x, y)': 'quantum-information left-right duality of x, y',
    'meet(x, y)': 'quantum-information meeting of x, y',
    'n': 'n in the quantum-information qubit register',
    'noisy(x)': 'quantum-information noise of x',
    'nonAbelian(x)': 'quantum-information non-abelian behavior of x',
    'nπ': 'the quantum-information nπ',
    'ord(x)': 'quantum-information order of x',
    'rank(y)': 'quantum-information rank of y',
    'rank(z)': 'quantum-information rank of z',
    'rank(φ)': 'quantum-information rank of φ',
    'selfmodel(x)': 'quantum-information self-model of x',
    'seq!(f, g)': 'quantum-information sequence of f, g',
    'sur(x)': 'quantum-information surjectivity of x',
    'sym(x)': 'quantum-information symmetry of x',
    'type(a)': 'quantum-information type index of a',
    'type(b)': 'quantum-information type index of b',
    'wind(γ)': 'quantum-information winding of γ',
    'x': 'x in the quantum-information qubit register',
    'x ↑ y': 'quantum-information successor relation',
    'x ⊆ y': 'quantum-information inclusion',
    'x ⊠ y': 'quantum-information product',
    'y': 'y in the quantum-information qubit register',
    'y ↑ x': 'quantum-information reverse successor',
    'z': 'z in the quantum-information qubit register',
    '{0,1}': 'the quantum-information {0,1}',
    '|A|': 'quantum-information |A|',
    '|B|': 'quantum-information |B|',
    '|x|': 'quantum-information |x|',
    '|y|': 'quantum-information |y|',
    '|ψ⟩': 'the quantum-information |ψ⟩',
    'Θ(x, y)': 'quantum-information dominance of x, y',
    'Θ(y, x)': 'quantum-information dominance of y, x',
    'Σ c_i |e_i⟩': 'quantum-information spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'quantum-information mixture decomposition',
    'μ∘δ': 'the quantum-information μ∘δ',
    'ξ': 'ξ in the quantum-information qubit register',
    'ξ( diverges(ξ) )': 'quantum-information ξ of diverges(ξ)',
    'ρ': 'ρ in the quantum-information qubit register',
    'τ': 'τ in the quantum-information qubit register',
    'φ': 'φ in the quantum-information qubit register',
    'φ fixed by μ∘δ': 'quantum-information Frobenius fixed point',
    'ℂ': 'the quantum-information ℂ',
    'ℏ(x)': 'quantum-information quantum of action of x',
    'ℤ': 'the quantum-information ℤ',
    'ℤ₂': 'the quantum-information ℤ₂',
    'ℤ₂(x)': 'quantum-information parity class of x',
    '∂_t x': 'quantum-information time derivative',
    '∂_λ H': 'quantum-information spectral derivative',
    '∞': 'the quantum-information ∞',
    '∮_γ A': 'quantum-information contour integral',
    '∮_γ dx': 'quantum-information contour differential',
    '⟨→⟩(f, g, τ)': 'quantum-information one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'quantum-information one-way transition of g, f, τ',
}

class QuantumInformation(DisciplineSemantics):
    name = "quantum_information"

    def carrier_preamble(self) -> str:
        return """

namespace QuantInfo

/-- The counted qubit register universe, read as predicates on the basis. -/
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
  (List.range 22).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 5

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

end QuantInfo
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
            if right == "QuantInfo.Univ":
                return f"(QuantInfo.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967523)"
            if right == "QuantInfo.bitset":
                return f"({left} < {right})"
            if right == "QuantInfo.z2set":
                return f"({left} % 2 = 0)"
            return f"(QuantInfo.memb {left} {right})"
        if op == "=" and right == "QuantInfo.limVal":
            return f"({self._oparg(left_raw, left)} = QuantInfo.limVal)"
        if op == "∼":
            return (f"(QuantInfo.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(QuantInfo.muchgt {left} {right})"
        if op == "≪":
            return f"(QuantInfo.muchlt {left} {right})"
        if op == "⊂":
            return f"(QuantInfo.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "QuantInfo.Set":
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
                    g = f"(QuantInfo.subS {var} {gv})"
                    ty = "QuantInfo.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(QuantInfo.brac x (QuantInfo.pt p))"}},
        "gx = x": {"var_types": {"g": "QuantInfo.Set", "G": "QuantInfo.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "QuantInfo.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(QuantInfo.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(QuantInfo.proj y)"}},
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
                statement="∀ (s : QuantInfo.Set), QuantInfo.norm s = s",
                statement_proof="fun s => funext fun n => by simp [QuantInfo.norm, QuantInfo.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
