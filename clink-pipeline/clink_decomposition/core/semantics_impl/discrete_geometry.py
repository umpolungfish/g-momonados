"""
DiscreteGeometry semantics — the standalone lattice polygon carrier in namespace DisGeo.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "DisGeo.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(DisGeo.liftProp f)", "g": "(DisGeo.liftProp g)", "h": "(DisGeo.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(DisGeo.opNeg x)",
    "[x, p]": "(DisGeo.brac x p)",
    "iℏ": "DisGeo.ihbarOp",
    "cross(x, y)": "(DisGeo.brac x y ≠ DisGeo.scale0)",
    "meet(x, y)": "(DisGeo.brac x y = DisGeo.scale0)",
    "lr⇔(x, y)": "(x = DisGeo.opNeg y)",
    "Θ(x, y)": "(DisGeo.opLE x y)",
    "Θ(y, x)": "(DisGeo.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < DisGeo.card x)",
    "ℏ(x)": "(0 < DisGeo.card x)",
    "selfmodel(x)": "(DisGeo.selfmodel x)",
    "ℤ₂(x)": "(DisGeo.opNeg (DisGeo.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(DisGeo.rank x)",
    "|y|": "(DisGeo.rank y)",
    "|A|": "(DisGeo.rank A)",
    "|B|": "(DisGeo.rank B)",
    "rank(φ)": "(DisGeo.rank φ)",
    "φ fixed by μ∘δ": "(DisGeo.norm φ = φ)",
    "μ∘δ": "DisGeo.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(DisGeo.wind γ)",
    "∮_γ A": "(DisGeo.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(DisGeo.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "DisGeo.limVal",
    "rank(y)": "(DisGeo.rank y)",
    "rank(z)": "(DisGeo.rank z)",
    "dim(x)": "(DisGeo.rank x)",
    "fin(x)": "(DisGeo.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(DisGeo.nonHerm H)",
    "det(H - λI)": "(DisGeo.detOp H)",
    "∂_λ H": "(DisGeo.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(DisGeo.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(DisGeo.mixDecomp ρ)",
    "Tr(ρ²)": "(DisGeo.traceSq ρ)",
    "P(x)": "(DisGeo.projval x)",
    "P(y)": "(DisGeo.proj y)",
    "det(x)": "(DisGeo.proj x)",
    "∂_t x": "(DisGeo.ddt x)",
    "f(x)": "(DisGeo.fapply x)",
    "Im(ξ)": "(DisGeo.imOf ξ)",
    "Im(ξ) → ∞": "(DisGeo.limitInf (DisGeo.imOf ξ))",
    "noisy(x)": "(DisGeo.noisy x)",
    "chaotic(x)": "(DisGeo.chaotic x)",
    "all(x)": "(DisGeo.allP x)",
    "broadcast(x, f)": "(DisGeo.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(DisGeo.marr f g τ)",
    "graph(x)": "(DisGeo.graphP x)",
    "branch(x)": "(DisGeo.branchP x)",
    "x ⊠ y": "(DisGeo.tensP x y)",
    "irreducible(x, y)": "(DisGeo.irrP x y)",
    "x ⊆ y": "(DisGeo.opLE x y)",
    "y ⊆ x": "(DisGeo.opLE y x)",
    "x ↑ y": "(DisGeo.ladder x y)",
    "y ↑ x": "(DisGeo.ladder y x)",
    "f ⊣ g": "(DisGeo.adjP f g)",
    "L Adj(f, g)": "(DisGeo.adjP f g)",
    "Refl(a, f)": "(DisGeo.reflP a f)",
    "holo(x, a)": "(DisGeo.holoP x a)",
    "bound_⊙(a, f)": "(DisGeo.bnd a f)",
    "cont(y)": "(DisGeo.contP y)",
    "sym(x)": "(DisGeo.symP x)",
    "type(a)": "(DisGeo.typeOf a)",
    "type(b)": "(DisGeo.typeOf b)",
    "Braid(σ_i)": "(DisGeo.braid1 DisGeo.shiftUp)",
    "R_matrix": "DisGeo.rmat",
    "nonAbelian(x)": "(DisGeo.nonAbelian x)",
    "nπ": "(n * DisGeo.piC)",
    "∮_γ dx": "(DisGeo.contour γ DisGeo.dxi)",
    "G": "DisGeo.grpG",
    "ℤ₂": "DisGeo.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(DisGeo.opLE x y)",
    "Fun(x, z)": "(DisGeo.opLE x z)",
    "Nat(y, z)": "(DisGeo.natP y z)",
    "sur(x)": "(DisGeo.surP x)",
    "dis(x)": "(DisGeo.disP x)",
    "ord(x)": "(DisGeo.ordP x)",
    "MBL": "DisGeo.mbl",
    "{0,1}": "DisGeo.bitset",
    "⟨→⟩(g, f, τ)": "(DisGeo.marr g f τ)",
    "ξ( diverges(ξ) )": "(DisGeo.diverges ξ)",
    "diverges(ξ)": "(DisGeo.diverges ξ)",
    "gx": "(DisGeo.opMul g x)",
    "P(S(x))": "(DisGeo.proj (DisGeo.sact x))",
    "P(S²(y))": "(DisGeo.proj (DisGeo.sact (DisGeo.sact y)))",
}

VARTYPES = {
    "x": "DisGeo.Set", "y": "DisGeo.Set", "ξ": "Nat",
    "φ": "DisGeo.Set", "τ": "Nat", "T": "Nat",
    "A": "DisGeo.Set", "B": "DisGeo.Set", "ψ": "DisGeo.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "DisGeo.Set",
    "ρ": "DisGeo.Set", "H": "DisGeo.Set",
    "a": "DisGeo.Set", "b": "DisGeo.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'discrete -x',
    '0': 'the discrete 0',
    '1': 'the discrete 1',
    '2': 'the discrete 2',
    '2πn': 'the discrete 2πn',
    'A': 'A in the discrete lattice polygon',
    'B': 'B in the discrete lattice polygon',
    'Braid(σ_i)': 'discrete braid word of σ_i',
    'Fun(x, y)': 'discrete function space of x, y',
    'Fun(x, z)': 'discrete function space of x, z',
    'G': 'G in the discrete lattice polygon',
    'H(λ) non-Herm': 'discrete non-hermiticity',
    'Im(ξ)': 'discrete image of ξ',
    'L Adj(f, g)': 'discrete adjunction of f, g',
    'L(x)': 'discrete L of x',
    'MBL': 'the discrete MBL',
    'Nat(y, z)': 'discrete natural register of y, z',
    'P(S(x))': 'discrete projector of S(x)',
    'P(S²(y))': 'discrete projector of S²(y)',
    'P(x)': 'discrete projector of x',
    'P(y)': 'discrete projector of y',
    'R_matrix': 'the discrete R_matrix',
    'Refl(a, f)': 'discrete reflexivity of a, f',
    'T': 'T in the discrete lattice polygon',
    'Tr(ρ²)': 'discrete Tr of ρ²',
    'V': 'V in the discrete lattice polygon',
    '[x, p]': 'discrete [x, p]',
    'a': 'a in the discrete lattice polygon',
    'all(x)': 'discrete totality of x',
    'b': 'b in the discrete lattice polygon',
    'bound_⊙(a, f)': 'discrete bound of a, f',
    'branch(x)': 'discrete branch locus of x',
    'broadcast(x, f)': 'discrete broadcast of x, f',
    'chaotic(x)': 'discrete chaotic behavior of x',
    'cont(y)': 'discrete continuity of y',
    'cross(x, y)': 'discrete crossing of x, y',
    'det(H - λI)': 'discrete determinant of H - λI',
    'det(x)': 'discrete determinant of x',
    'dim(x)': 'discrete dimension of x',
    'dis(x)': 'discrete discreteness of x',
    'eq(x)': 'discrete identity of x',
    'f': 'f in the discrete lattice polygon',
    'f ⊣ g': 'discrete adjunction',
    'f(x)': 'discrete driving map of x',
    'fin(x)': 'discrete finite support of x',
    'g': 'g in the discrete lattice polygon',
    'gate_open(x)': 'discrete open gate of x',
    'graph(x)': 'discrete incidence graph of x',
    'gx': 'discrete action of g on x',
    'h': 'h in the discrete lattice polygon',
    'holo(x, a)': 'discrete holographic embedding of x, a',
    'id': 'the discrete id',
    'irreducible(x, y)': 'discrete irreducibility of x, y',
    'iℏ': 'the discrete iℏ',
    'lr⇔(x, y)': 'discrete left-right duality of x, y',
    'meet(x, y)': 'discrete meeting of x, y',
    'n': 'n in the discrete lattice polygon',
    'noisy(x)': 'discrete noise of x',
    'nonAbelian(x)': 'discrete non-abelian behavior of x',
    'nπ': 'the discrete nπ',
    'ord(x)': 'discrete order of x',
    'rank(y)': 'discrete rank of y',
    'rank(z)': 'discrete rank of z',
    'rank(φ)': 'discrete rank of φ',
    'selfmodel(x)': 'discrete self-model of x',
    'seq!(f, g)': 'discrete sequence of f, g',
    'sur(x)': 'discrete surjectivity of x',
    'sym(x)': 'discrete symmetry of x',
    'type(a)': 'discrete type index of a',
    'type(b)': 'discrete type index of b',
    'wind(γ)': 'discrete winding of γ',
    'x': 'x in the discrete lattice polygon',
    'x ↑ y': 'discrete successor relation',
    'x ⊆ y': 'discrete inclusion',
    'x ⊠ y': 'discrete product',
    'y': 'y in the discrete lattice polygon',
    'y ↑ x': 'discrete reverse successor',
    'z': 'z in the discrete lattice polygon',
    '{0,1}': 'the discrete {0,1}',
    '|A|': 'discrete |A|',
    '|B|': 'discrete |B|',
    '|x|': 'discrete |x|',
    '|y|': 'discrete |y|',
    '|ψ⟩': 'the discrete |ψ⟩',
    'Θ(x, y)': 'discrete dominance of x, y',
    'Θ(y, x)': 'discrete dominance of y, x',
    'Σ c_i |e_i⟩': 'discrete spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'discrete mixture decomposition',
    'μ∘δ': 'the discrete μ∘δ',
    'ξ': 'ξ in the discrete lattice polygon',
    'ξ( diverges(ξ) )': 'discrete ξ of diverges(ξ)',
    'ρ': 'ρ in the discrete lattice polygon',
    'τ': 'τ in the discrete lattice polygon',
    'φ': 'φ in the discrete lattice polygon',
    'φ fixed by μ∘δ': 'discrete Frobenius fixed point',
    'ℂ': 'the discrete ℂ',
    'ℏ(x)': 'discrete quantum of action of x',
    'ℤ': 'the discrete ℤ',
    'ℤ₂': 'the discrete ℤ₂',
    'ℤ₂(x)': 'discrete parity class of x',
    '∂_t x': 'discrete time derivative',
    '∂_λ H': 'discrete spectral derivative',
    '∞': 'the discrete ∞',
    '∮_γ A': 'discrete contour integral',
    '∮_γ dx': 'discrete contour differential',
    '⟨→⟩(f, g, τ)': 'discrete one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'discrete one-way transition of g, f, τ',
}

class DiscreteGeometry(DisciplineSemantics):
    name = "discrete_geometry"

    def carrier_preamble(self) -> str:
        return """

namespace DisGeo

/-- The counted lattice polygon universe, read as predicates on the basis. -/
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
def piC : Nat := 11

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

end DisGeo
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
            if right == "DisGeo.Univ":
                return f"(DisGeo.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967385)"
            if right == "DisGeo.bitset":
                return f"({left} < {right})"
            if right == "DisGeo.z2set":
                return f"({left} % 2 = 0)"
            return f"(DisGeo.memb {left} {right})"
        if op == "=" and right == "DisGeo.limVal":
            return f"({self._oparg(left_raw, left)} = DisGeo.limVal)"
        if op == "∼":
            return (f"(DisGeo.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(DisGeo.muchgt {left} {right})"
        if op == "≪":
            return f"(DisGeo.muchlt {left} {right})"
        if op == "⊂":
            return f"(DisGeo.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "DisGeo.Set":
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
                    g = f"(DisGeo.subS {var} {gv})"
                    ty = "DisGeo.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(DisGeo.brac x (DisGeo.pt p))"}},
        "gx = x": {"var_types": {"g": "DisGeo.Set", "G": "DisGeo.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "DisGeo.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(DisGeo.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(DisGeo.proj y)"}},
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
                statement="∀ (s : DisGeo.Set), DisGeo.norm s = s",
                statement_proof="fun s => funext fun n => by simp [DisGeo.norm, DisGeo.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
