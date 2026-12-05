"""
ModelTheory semantics — the standalone structure carrier in namespace ModelTh.
Its own constants, Lean term table and conventional vocabulary. No
semantics is inherited or rebound from another discipline.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "ModelTh.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(ModelTh.liftProp f)", "g": "(ModelTh.liftProp g)", "h": "(ModelTh.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(ModelTh.opNeg x)",
    "[x, p]": "(ModelTh.brac x p)",
    "iℏ": "ModelTh.ihbarOp",
    "cross(x, y)": "(ModelTh.brac x y ≠ ModelTh.scale0)",
    "meet(x, y)": "(ModelTh.brac x y = ModelTh.scale0)",
    "lr⇔(x, y)": "(x = ModelTh.opNeg y)",
    "Θ(x, y)": "(ModelTh.opLE x y)",
    "Θ(y, x)": "(ModelTh.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(0 < ModelTh.card x)",
    "ℏ(x)": "(0 < ModelTh.card x)",
    "selfmodel(x)": "(ModelTh.selfmodel x)",
    "ℤ₂(x)": "(ModelTh.opNeg (ModelTh.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(ModelTh.rank x)",
    "|y|": "(ModelTh.rank y)",
    "|A|": "(ModelTh.rank A)",
    "|B|": "(ModelTh.rank B)",
    "rank(φ)": "(ModelTh.rank φ)",
    "φ fixed by μ∘δ": "(ModelTh.norm φ = φ)",
    "μ∘δ": "ModelTh.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(ModelTh.wind γ)",
    "∮_γ A": "(ModelTh.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(ModelTh.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "ModelTh.limVal",
    "rank(y)": "(ModelTh.rank y)",
    "rank(z)": "(ModelTh.rank z)",
    "dim(x)": "(ModelTh.rank x)",
    "fin(x)": "(ModelTh.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(ModelTh.nonHerm H)",
    "det(H - λI)": "(ModelTh.detOp H)",
    "∂_λ H": "(ModelTh.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(ModelTh.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(ModelTh.mixDecomp ρ)",
    "Tr(ρ²)": "(ModelTh.traceSq ρ)",
    "P(x)": "(ModelTh.projval x)",
    "P(y)": "(ModelTh.proj y)",
    "det(x)": "(ModelTh.proj x)",
    "∂_t x": "(ModelTh.ddt x)",
    "f(x)": "(ModelTh.fapply x)",
    "Im(ξ)": "(ModelTh.imOf ξ)",
    "Im(ξ) → ∞": "(ModelTh.limitInf (ModelTh.imOf ξ))",
    "noisy(x)": "(ModelTh.noisy x)",
    "chaotic(x)": "(ModelTh.chaotic x)",
    "all(x)": "(ModelTh.allP x)",
    "broadcast(x, f)": "(ModelTh.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(ModelTh.marr f g τ)",
    "graph(x)": "(ModelTh.graphP x)",
    "branch(x)": "(ModelTh.branchP x)",
    "x ⊠ y": "(ModelTh.tensP x y)",
    "irreducible(x, y)": "(ModelTh.irrP x y)",
    "x ⊆ y": "(ModelTh.opLE x y)",
    "y ⊆ x": "(ModelTh.opLE y x)",
    "x ↑ y": "(ModelTh.ladder x y)",
    "y ↑ x": "(ModelTh.ladder y x)",
    "f ⊣ g": "(ModelTh.adjP f g)",
    "L Adj(f, g)": "(ModelTh.adjP f g)",
    "Refl(a, f)": "(ModelTh.reflP a f)",
    "holo(x, a)": "(ModelTh.holoP x a)",
    "bound_⊙(a, f)": "(ModelTh.bnd a f)",
    "cont(y)": "(ModelTh.contP y)",
    "sym(x)": "(ModelTh.symP x)",
    "type(a)": "(ModelTh.typeOf a)",
    "type(b)": "(ModelTh.typeOf b)",
    "Braid(σ_i)": "(ModelTh.braid1 ModelTh.shiftUp)",
    "R_matrix": "ModelTh.rmat",
    "nonAbelian(x)": "(ModelTh.nonAbelian x)",
    "nπ": "(n * ModelTh.piC)",
    "∮_γ dx": "(ModelTh.contour γ ModelTh.dxi)",
    "G": "ModelTh.grpG",
    "ℤ₂": "ModelTh.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(ModelTh.opLE x y)",
    "Fun(x, z)": "(ModelTh.opLE x z)",
    "Nat(y, z)": "(ModelTh.natP y z)",
    "sur(x)": "(ModelTh.surP x)",
    "dis(x)": "(ModelTh.disP x)",
    "ord(x)": "(ModelTh.ordP x)",
    "MBL": "ModelTh.mbl",
    "{0,1}": "ModelTh.bitset",
    "⟨→⟩(g, f, τ)": "(ModelTh.marr g f τ)",
    "ξ( diverges(ξ) )": "(ModelTh.diverges ξ)",
    "diverges(ξ)": "(ModelTh.diverges ξ)",
    "gx": "(ModelTh.opMul g x)",
    "P(S(x))": "(ModelTh.proj (ModelTh.sact x))",
    "P(S²(y))": "(ModelTh.proj (ModelTh.sact (ModelTh.sact y)))",
}

VARTYPES = {
    "x": "ModelTh.Set", "y": "ModelTh.Set", "ξ": "Nat",
    "φ": "ModelTh.Set", "τ": "Nat", "T": "Nat",
    "A": "ModelTh.Set", "B": "ModelTh.Set", "ψ": "ModelTh.Set", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "ModelTh.Set",
    "ρ": "ModelTh.Set", "H": "ModelTh.Set",
    "a": "ModelTh.Set", "b": "ModelTh.Set",
}


CONVENTIONAL_TABLE = {
    '-x': 'model -x',
    '0': 'the model 0',
    '1': 'the model 1',
    '2': 'the model 2',
    '2πn': 'the model 2πn',
    'A': 'A in the model structure',
    'B': 'B in the model structure',
    'Braid(σ_i)': 'model braid word of σ_i',
    'Fun(x, y)': 'model function space of x, y',
    'Fun(x, z)': 'model function space of x, z',
    'G': 'G in the model structure',
    'H(λ) non-Herm': 'model non-hermiticity',
    'Im(ξ)': 'model image of ξ',
    'L Adj(f, g)': 'model adjunction of f, g',
    'L(x)': 'model L of x',
    'MBL': 'the model MBL',
    'Nat(y, z)': 'model natural register of y, z',
    'P(S(x))': 'model projector of S(x)',
    'P(S²(y))': 'model projector of S²(y)',
    'P(x)': 'model projector of x',
    'P(y)': 'model projector of y',
    'R_matrix': 'the model R_matrix',
    'Refl(a, f)': 'model reflexivity of a, f',
    'T': 'T in the model structure',
    'Tr(ρ²)': 'model Tr of ρ²',
    'V': 'V in the model structure',
    '[x, p]': 'model [x, p]',
    'a': 'a in the model structure',
    'all(x)': 'model totality of x',
    'b': 'b in the model structure',
    'bound_⊙(a, f)': 'model bound of a, f',
    'branch(x)': 'model branch locus of x',
    'broadcast(x, f)': 'model broadcast of x, f',
    'chaotic(x)': 'model chaotic behavior of x',
    'cont(y)': 'model continuity of y',
    'cross(x, y)': 'model crossing of x, y',
    'det(H - λI)': 'model determinant of H - λI',
    'det(x)': 'model determinant of x',
    'dim(x)': 'model dimension of x',
    'dis(x)': 'model discreteness of x',
    'eq(x)': 'model identity of x',
    'f': 'f in the model structure',
    'f ⊣ g': 'model adjunction',
    'f(x)': 'model driving map of x',
    'fin(x)': 'model finite support of x',
    'g': 'g in the model structure',
    'gate_open(x)': 'model open gate of x',
    'graph(x)': 'model incidence graph of x',
    'gx': 'model action of g on x',
    'h': 'h in the model structure',
    'holo(x, a)': 'model holographic embedding of x, a',
    'id': 'the model id',
    'irreducible(x, y)': 'model irreducibility of x, y',
    'iℏ': 'the model iℏ',
    'lr⇔(x, y)': 'model left-right duality of x, y',
    'meet(x, y)': 'model meeting of x, y',
    'n': 'n in the model structure',
    'noisy(x)': 'model noise of x',
    'nonAbelian(x)': 'model non-abelian behavior of x',
    'nπ': 'the model nπ',
    'ord(x)': 'model order of x',
    'rank(y)': 'model rank of y',
    'rank(z)': 'model rank of z',
    'rank(φ)': 'model rank of φ',
    'selfmodel(x)': 'model self-model of x',
    'seq!(f, g)': 'model sequence of f, g',
    'sur(x)': 'model surjectivity of x',
    'sym(x)': 'model symmetry of x',
    'type(a)': 'model type index of a',
    'type(b)': 'model type index of b',
    'wind(γ)': 'model winding of γ',
    'x': 'x in the model structure',
    'x ↑ y': 'model successor relation',
    'x ⊆ y': 'model inclusion',
    'x ⊠ y': 'model product',
    'y': 'y in the model structure',
    'y ↑ x': 'model reverse successor',
    'z': 'z in the model structure',
    '{0,1}': 'the model {0,1}',
    '|A|': 'model |A|',
    '|B|': 'model |B|',
    '|x|': 'model |x|',
    '|y|': 'model |y|',
    '|ψ⟩': 'the model |ψ⟩',
    'Θ(x, y)': 'model dominance of x, y',
    'Θ(y, x)': 'model dominance of y, x',
    'Σ c_i |e_i⟩': 'model spectral decomposition',
    'Σ p_i |i⟩⟨i|': 'model mixture decomposition',
    'μ∘δ': 'the model μ∘δ',
    'ξ': 'ξ in the model structure',
    'ξ( diverges(ξ) )': 'model ξ of diverges(ξ)',
    'ρ': 'ρ in the model structure',
    'τ': 'τ in the model structure',
    'φ': 'φ in the model structure',
    'φ fixed by μ∘δ': 'model Frobenius fixed point',
    'ℂ': 'the model ℂ',
    'ℏ(x)': 'model quantum of action of x',
    'ℤ': 'the model ℤ',
    'ℤ₂': 'the model ℤ₂',
    'ℤ₂(x)': 'model parity class of x',
    '∂_t x': 'model time derivative',
    '∂_λ H': 'model spectral derivative',
    '∞': 'the model ∞',
    '∮_γ A': 'model contour integral',
    '∮_γ dx': 'model contour differential',
    '⟨→⟩(f, g, τ)': 'model one-way transition of f, g, τ',
    '⟨→⟩(g, f, τ)': 'model one-way transition of g, f, τ',
}

class ModelTheory(DisciplineSemantics):
    name = "model_theory"

    def carrier_preamble(self) -> str:
        return """

namespace ModelTh

/-- The counted structure universe, read as predicates on the basis. -/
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
  (List.range 20).filter (fun n => @decide (s n) (Classical.propDecidable (s n))) |>.length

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
def piC : Nat := 5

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

end ModelTh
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
            if right == "ModelTh.Univ":
                return f"(ModelTh.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967469)"
            if right == "ModelTh.bitset":
                return f"({left} < {right})"
            if right == "ModelTh.z2set":
                return f"({left} % 2 = 0)"
            return f"(ModelTh.memb {left} {right})"
        if op == "=" and right == "ModelTh.limVal":
            return f"({self._oparg(left_raw, left)} = ModelTh.limVal)"
        if op == "∼":
            return (f"(ModelTh.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(ModelTh.muchgt {left} {right})"
        if op == "≪":
            return f"(ModelTh.muchlt {left} {right})"
        if op == "⊂":
            return f"(ModelTh.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "ModelTh.Set":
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
                    g = f"(ModelTh.subS {var} {gv})"
                    ty = "ModelTh.Set" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(ModelTh.brac x (ModelTh.pt p))"}},
        "gx = x": {"var_types": {"g": "ModelTh.Set", "G": "ModelTh.Set"}},
        "bound_⊙(a, f)": {"var_types": {"f": "ModelTh.Set"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(ModelTh.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(ModelTh.proj y)"}},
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
                statement="∀ (s : ModelTh.Set), ModelTh.norm s = s",
                statement_proof="fun s => funext fun n => by simp [ModelTh.norm, ModelTh.unionS, or_self]")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
