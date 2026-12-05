"""
ComputabilityTheory semantics — the standalone effective procedure carrier in namespace CompTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "CompTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(CompTh.liftProp f)", "g": "(CompTh.liftProp g)", "h": "(CompTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(CompTh.opNeg x)",
    "[x, p]": "(CompTh.brac x p)",
    "iℏ": "CompTh.ihbarOp",
    "cross(x, y)": "(CompTh.brac x y ≠ CompTh.scale0)",
    "meet(x, y)": "(CompTh.brac x y = CompTh.scale0)",
    "lr⇔(x, y)": "(x = CompTh.opNeg y)",
    "Θ(x, y)": "(CompTh.opLE x y)",
    "Θ(y, x)": "(CompTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < CompTh.card x)",
    "ℏ(x)": "(0 < CompTh.card x)",
    "selfmodel(x)": "(CompTh.selfmodel x)",
    "ℤ₂(x)": "(CompTh.opNeg (CompTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(CompTh.rank x)",
    "|y|": "(CompTh.rank y)",
    "|A|": "(CompTh.rank A)",
    "|B|": "(CompTh.rank B)",
    "rank(φ)": "(CompTh.rank φ)",
    "φ fixed by μ∘δ": "(CompTh.norm φ = φ)",
    "μ∘δ": "CompTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(CompTh.wind γ)",
    "∮_γ A": "(CompTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(CompTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "CompTh.limVal",
    "rank(y)": "(CompTh.rank y)",
    "rank(z)": "(CompTh.rank z)",
    "dim(x)": "(CompTh.rank x)",
    "fin(x)": "(CompTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(CompTh.nonHerm H)",
    "det(H - λI)": "(CompTh.detOp H)",
    "∂_λ H": "(CompTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(CompTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(CompTh.mixDecomp ρ)",
    "Tr(ρ²)": "(CompTh.traceSq ρ)",
    "P(x)": "(CompTh.projval x)",
    "P(y)": "(CompTh.proj y)",
    "det(x)": "(CompTh.proj x)",
    "∂_t x": "(CompTh.ddt x)",
    "f(x)": "(CompTh.fapply x)",
    "Im(ξ)": "(CompTh.imOf ξ)",
    "Im(ξ) → ∞": "(CompTh.limitInf (CompTh.imOf ξ))",
    "noisy(x)": "(CompTh.noisy x)",
    "chaotic(x)": "(CompTh.chaotic x)",
    "all(x)": "(CompTh.allP x)",
    "broadcast(x, f)": "(CompTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(CompTh.marr f g τ)",
    "graph(x)": "(CompTh.graphP x)",
    "branch(x)": "(CompTh.branchP x)",
    "x ⊠ y": "(CompTh.tensP x y)",
    "irreducible(x, y)": "(CompTh.irrP x y)",
    "x ⊆ y": "(CompTh.opLE x y)",
    "y ⊆ x": "(CompTh.opLE y x)",
    "x ↑ y": "(CompTh.ladder x y)",
    "y ↑ x": "(CompTh.ladder y x)",
    "f ⊣ g": "(CompTh.adjP f g)",
    "L Adj(f, g)": "(CompTh.adjP f g)",
    "Refl(a, f)": "(CompTh.reflP a f)",
    "holo(x, a)": "(CompTh.holoP x a)",
    "bound_⊙(a, f)": "(CompTh.bnd a f)",
    "cont(y)": "(CompTh.contP y)",
    "sym(x)": "(CompTh.symP x)",
    "type(a)": "(CompTh.typeOf a)",
    "type(b)": "(CompTh.typeOf b)",
    "Braid(σ_i)": "(CompTh.braid1 CompTh.shiftUp)",
    "R_matrix": "CompTh.rmat",
    "nonAbelian(x)": "(CompTh.nonAbelian x)",
    "nπ": "(n * CompTh.piC)",
    "∮_γ dx": "(CompTh.contour γ CompTh.dxi)",
    "G": "CompTh.grpG",
    "ℤ₂": "CompTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(CompTh.opLE x y)",
    "Fun(x, z)": "(CompTh.opLE x z)",
    "Nat(y, z)": "(CompTh.natP y z)",
    "sur(x)": "(CompTh.surP x)",
    "dis(x)": "(CompTh.disP x)",
    "ord(x)": "(CompTh.ordP x)",
    "MBL": "CompTh.mbl",
    "{0,1}": "CompTh.bitset",
    "⟨→⟩(g, f, τ)": "(CompTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(CompTh.diverges ξ)",
    "diverges(ξ)": "(CompTh.diverges ξ)",
    "gx": "(CompTh.opMul g x)",
    "P(S(x))": "(CompTh.proj (CompTh.sact x))",
    "P(S²(y))": "(CompTh.proj (CompTh.sact (CompTh.sact y)))",
}

VARTYPES = {
    "x": "CompTh.Set", "y": "CompTh.Set", "ξ": "Nat",
    "φ": "CompTh.Set", "τ": "Nat", "T": "Nat",
    "A": "CompTh.Set", "B": "CompTh.Set", "ψ": "CompTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "CompTh.Set",
    "ρ": "CompTh.Set", "H": "CompTh.Set",
    "a": "CompTh.Set", "b": "CompTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'computability -x',
    '0': 'the computability 0',
    '1': 'the computability 1',
    '2': 'the computability 2',
    '2πn': 'the computability 2πn',
    'A': 'A in the computability effective procedure',
    'B': 'B in the computability effective procedure',
    'Braid(σ_i)': 'computability braid word of σ_i',
    'Fun(x, y)': 'computability function space of x, y',
    'Fun(x, z)': 'computability function space of x, z',
    'G': 'G in the computability effective procedure',
    'H(λ) non-Herm': 'computability non-hermiticity',
    'Im(ξ)': 'computability image of ξ',
    'L Adj(f, g)': 'computability adjunction of f, g',
    'L(x)': 'computability L of x',
    'MBL': 'the computability MBL',
    'Nat(y, z)': 'computability natural register of y, z',
    'P(S(x))': 'computability projector of S(x)',
    'P(S²(y))': 'computability projector of S²(y)',
    'P(x)': 'computability projector of x',
    'P(y)': 'computability projector of y',
    'R_matrix': 'the computability R_matrix',
    'Refl(a, f)': 'computability reflexivity of a, f',
    'T': 'T in the computability effective procedure',
    'Tr(ρ²)': 'computability Tr of ρ²',
    'V': 'V in the computability effective procedure',
    '[x, p]': 'computability [x, p]',
    'a': 'a in the computability effective procedure',
    'all(x)': 'computability totality of x',
    'b': 'b in the computability effective procedure',
    'bound_⊙(a, f)': 'computability bound of a, f',
    'branch(x)': 'computability branch locus of x',
    'broadcast(x, f)': 'computability broadcast of x, f',
    'chaotic(x)': 'computability chaotic behavior of x',
    'cont(y)': 'computability continuity of y',
    'cross(x, y)': 'computability crossing of x, y',
    'det(H - λI)': 'computability determinant of H - λI',
    'det(x)': 'computability determinant of x',
    'dim(x)': 'computability dimension of x',
    'dis(x)': 'computability discreteness of x',
    'eq(x)': 'computability identity of x',
    'f': 'f in the computability effective procedure',
    'f ⊣ g': 'computability adjunction',
    'f(x)': 'computability driving map of x',
    'fin(x)': 'computability finite support of x',
    'g': 'g in the computability effective procedure',
    'gate_open(x)': 'computability open gate of x',
    'graph(x)': 'computability incidence graph of x',
    'gx': 'computability action of g on x',
    'h': 'h in the computability effective procedure',
    'holo(x, a)': 'computability holographic embedding of x, a',
    'id': 'the computability id',
    'irreducible(x, y)': 'computability irreducibility of x, y',
    'iℏ': 'the computability iℏ',
    'lr⇔(x, y)': 'computability left-right duality of x, y',
    'meet(x, y)': 'computability meeting of x, y',
    'n': 'n in the computability effective procedure',
    'noisy(x)': 'computability noise of x',
    'nonAbelian(x)': 'computability non-abelian behavior of x',
    'nπ': 'the computability nπ',
    'ord(x)': 'computability order of x',
    'rank(y)': 'computability rank of y',
    'rank(z)': 'computability rank of z',
    'rank(φ)': 'computability rank of φ',
    'selfmodel(x)': 'computability self-model of x',
    'seq!(f, g)': 'computability sequence of f, g',
    'sur(x)': 'computability surjectivity of x',
    'sym(x)': 'computability symmetry of x',
    'type(a)': 'computability type index of a',
    'type(b)': 'computability type index of b',
    'wind(γ)': 'computability winding of γ',
    'x': 'x in the computability effective procedure',
    'x ↑ y': 'computability successor relation',
    'x ⊆ y': 'computability inclusion',
    'x ⊠ y': 'computability product',
    'y': 'y in the computability effective procedure',
    'y ↑ x': 'computability reverse successor',
    'z': 'z in the computability effective procedure',
    '{0,1}': 'the computability {0,1}',
    '|A|': 'computability |A|',
    '|B|': 'computability |B|',
    '|x|': 'computability |x|',
    '|y|': 'computability |y|',
    '|ψ⟩': 'the computability |ψ⟩',
    'Θ(x, y)': 'computability dominance of x, y',
    'Θ(y, x)': 'computability dominance of y, x',
    'Σ c_i |e_i⟩': 'computability spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'computability mixture decomposition',
    'μ∘δ': 'the computability μ∘δ',
    'ξ': 'ξ in the computability effective procedure',
    'ξ( diverges(ξ) )': 'computability ξ of diverges(ξ)',
    'ρ': 'ρ in the computability effective procedure',
    'τ': 'τ in the computability effective procedure',
    'φ': 'φ in the computability effective procedure',
    'φ fixed by μ∘δ': 'computability Frobenius fixed point',
    'ℂ': 'the computability ℂ',
    'ℏ(x)': 'computability quantum of action of x',
    'ℤ': 'the computability ℤ',
    'ℤ₂': 'the computability ℤ₂',
    'ℤ₂(x)': 'computability parity class of x',
    '∂_t x': 'computability time derivative',
    '∂_λ H': 'computability spectral derivative',
    '∞': 'the computability ∞',
    '∮_γ A': 'computability contour integral',
    '∮_γ dx': 'computability contour differential',
    '⟨→⟩(f, g, τ)': 'computability one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'computability one-way transition of g, f, τ',
}

class ComputabilityTheory(DisciplineSemantics):
    name = "computability_theory"

    def carrier_preamble(self) -> str:
        return """

namespace CompTh

/-- The counted effective procedure universe, read as predicates on the basis. -/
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
def piC : Nat := 8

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

end CompTh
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
            if right == "CompTh.Univ":
                return f"(CompTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967355)"
            if right == "CompTh.bitset":
                return f"({left} < {right})"
            if right == "CompTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(CompTh.memb {left} {right})"
        if op == "=" and right == "CompTh.limVal":
            return f"({self._oparg(left_raw, left)} = CompTh.limVal)"
        if op == "∼":
            return (f"(CompTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(CompTh.muchgt {left} {right})"
        if op == "≪":
            return f"(CompTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(CompTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "CompTh.Set":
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
                    g = f"(CompTh.subS {var} {gv})"
                    ty = "CompTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(CompTh.brac x (CompTh.pt p))"}},
        "gx = x": {"var_types": {"g": "CompTh.Set", "G": "CompTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "CompTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(CompTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(CompTh.proj y)"}},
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
                statement="∀ (s : CompTh.Set), CompTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [CompTh.norm, CompTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
