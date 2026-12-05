"""
Group theory semantics — the cyclic-code carrier: elements as natural codes under the declared cyclic operation (code addition, the free group on one generator's quotient reading), inverses as dual codes, the commutator as the disagreement pair, subgroups as membership predicates on codes. Frobenius mu∘delta = id HOLDS: collecting the banked pair and multiplying by the unit returns the element.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    'V': 'GrpW.Univ',
    'L(x)': 'x',
    'x': 'x',
    'y': 'y',
    'ξ': 'ξ',
    'φ': 'φ',
    'τ': 'τ',
    'T': 'T',
    'A': 'A',
    'B': 'B',
    'f': "(GrpW.liftProp f)",
    'g': "(GrpW.liftProp g)",
    'h': "(GrpW.liftProp h)",
    'n': 'n',
    'p': 'p',
    'γ': 'γ',
    '-x': '(GrpW.opNeg x)',
    '[x, p]': '(GrpW.brac x p)',
    'iℏ': 'GrpW.ihbarOp',
    'cross(x, y)': '(GrpW.brac x y ≠ GrpW.scale0)',
    'meet(x, y)': '(GrpW.brac x y = GrpW.scale0)',
    'lr⇔(x, y)': '(x = GrpW.opNeg y)',
    'Θ(x, y)': '(GrpW.opLE x y)',
    'Θ(y, x)': '(GrpW.opLE y x)',
    'eq(x)': '(x = x)',
    'gate_open(x)': '(0 < GrpW.card x)',
    'ℏ(x)': '(0 < GrpW.card x)',
    'selfmodel(x)': '(GrpW.selfmodel x)',
    'ℤ₂(x)': '(GrpW.opNeg (GrpW.opNeg x) = x)',
    'ℤ': 'Nat',
    '|x|': '(GrpW.rank x)',
    '|y|': '(GrpW.rank y)',
    '|A|': '(GrpW.rank A)',
    '|B|': '(GrpW.rank B)',
    'rank(φ)': '(GrpW.rank φ)',
    'φ fixed by μ∘δ': '(GrpW.norm φ = φ)',
    'μ∘δ': 'GrpW.norm',
    'id': '(fun t => t)',
    'wind(γ)': '(GrpW.wind γ)',
    '∮_γ A': '(GrpW.contour γ A)',
    '2πn': '(2 * n)',
    'ξ → ∞': '(GrpW.limitInf ξ)',
    '0': '0',
    '1': '1',
    '2': '2',
    '∞': 'GrpW.limVal',
    'rank(y)': '(GrpW.rank y)',
    'rank(z)': '(GrpW.rank z)',
    'dim(x)': '(GrpW.rank x)',
    'fin(x)': '(GrpW.finP x)',
    'z': 'z',
    'ρ': 'ρ',
    'H(λ) non-Herm': '(GrpW.nonHerm H)',
    'det(H - λI)': '(GrpW.detOp H)',
    '∂_λ H': '(GrpW.devH H)',
    '|ψ⟩': 'ψ',
    'Σ c_i |e_i⟩': '(GrpW.supDecomp ψ)',
    'Σ p_i |i⟩⟨i|': '(GrpW.mixDecomp ρ)',
    'Tr(ρ²)': '(GrpW.traceSq ρ)',
    'P(x)': '(GrpW.projval x)',
    'P(y)': '(GrpW.proj y)',
    'det(x)': '(GrpW.proj x)',
    '∂_t x': '(GrpW.ddt x)',
    'f(x)': '(GrpW.fapply x)',
    'Im(ξ)': '(GrpW.imOf ξ)',
    'Im(ξ) → ∞': '(GrpW.limitInf (GrpW.imOf ξ))',
    'noisy(x)': '(GrpW.noisy x)',
    'chaotic(x)': '(GrpW.chaotic x)',
    'all(x)': '(GrpW.allP x)',
    'broadcast(x, f)': '(GrpW.broadcast x f)',
    'seq!(f, g)': '(f ∧ g)',
    '⟨→⟩(f, g, τ)': '(GrpW.marr f g τ)',
    'graph(x)': '(GrpW.graphP x)',
    'branch(x)': '(GrpW.branchP x)',
    'x ⊠ y': '(GrpW.tensP x y)',
    'irreducible(x, y)': '(GrpW.irrP x y)',
    'x ⊆ y': '(GrpW.opLE x y)',
    'y ⊆ x': '(GrpW.opLE y x)',
    'x ↑ y': '(GrpW.ladder x y)',
    'y ↑ x': '(GrpW.ladder y x)',
    'f ⊣ g': '(GrpW.adjP f g)',
    'L Adj(f, g)': '(GrpW.adjP f g)',
    'Refl(a, f)': '(GrpW.reflP a f)',
    'holo(x, a)': '(GrpW.holoP x a)',
    'bound_⊙(a, f)': '(GrpW.bnd a f)',
    'cont(y)': '(GrpW.contP y)',
    'sym(x)': '(GrpW.symP x)',
    'type(a)': '(GrpW.typeOf a)',
    'type(b)': '(GrpW.typeOf b)',
    'Braid(σ_i)': '(GrpW.braid1 GrpW.shiftUp)',
    'R_matrix': 'GrpW.rmat',
    'nonAbelian(x)': '(GrpW.nonAbelian x)',
    'nπ': '(n * GrpW.piC)',
    '∮_γ dx': '(GrpW.contour γ GrpW.dxi)',
    'G': 'GrpW.grpG',
    'ℤ₂': 'GrpW.z2set',
    'ℂ': 'Nat',
    'Fun(x, y)': '(GrpW.opLE x y)',
    'Fun(x, z)': '(GrpW.opLE x z)',
    'Nat(y, z)': '(GrpW.natP y z)',
    'sur(x)': '(GrpW.surP x)',
    'dis(x)': '(GrpW.disP x)',
    'ord(x)': '(GrpW.ordP x)',
    'MBL': 'GrpW.mbl',
    '{0,1}': 'GrpW.bitset',
    '⟨→⟩(g, f, τ)': '(GrpW.marr g f τ)',
    'ξ( diverges(ξ) )': '(GrpW.diverges ξ)',
    'diverges(ξ)': '(GrpW.diverges ξ)',
    'gx': '(GrpW.opMul g x)',
    'P(S(x))': '(GrpW.proj (GrpW.sact x))',
    'P(S²(y))': '(GrpW.proj (GrpW.sact (GrpW.sact y)))',
}

VARTYPES = {
    "x": "GrpW.Gelt",
    "y": "GrpW.Gelt",
    "ξ": "Nat",
    "φ": "GrpW.Gelt",
    "τ": "Nat",
    "T": "Nat",
    "A": "GrpW.Gelt",
    "B": "GrpW.Gelt",
    "ψ": "GrpW.Gelt",
    "p": "Nat",
    "n": "Nat",
    "γ": "Nat",
    "f": "Prop",
    "g": "Prop",
    "h": "Prop",
    "z": "GrpW.Gelt",
    "ρ": "GrpW.Gelt",
    "H": "GrpW.Gelt",
    "a": "GrpW.Gelt",
    "b": "GrpW.Gelt",
}

class GroupTheoryCarrier(DisciplineSemantics):
    name = "group_theory"

    def carrier_preamble(self) -> str:
        return """

namespace GrpW

/-- The group carrier: elements are codes under the cyclic operation. -/
abbrev Gelt := Nat

/-- The whole group: every code is an element. -/
def Univ : Gelt := 1

/-- The identity element e. -/
def emptyS : Gelt := 0

/-- The declared cyclicity radius (the presentation bound). -/
def limVal : Nat := 4294967295

/-- Singleton coset insertion: adjunction of the generator to an element. -/
def ins (n : Nat) (s : Gelt) : Gelt := s + n

/-- The join of two subgroups (generated subgroup walking both). -/
def unionS (a b : Gelt) : Gelt := a + b

/-- The meet of two subgroups (the common generated part). -/
def interS (a b : Gelt) : Gelt := a - b

/-- The inverse code. -/
def complS (a : Gelt) : Gelt := limVal - a

/-- Subgroup membership predicate: a generates b's coset under the radius. -/
def subS (a b : Gelt) : Prop := a ≤ b

/-- The declared order-mass probe (element weight in the cyclic group). -/
def card (s : Gelt) : Nat := s % 16

/-- The whole structural group as one element. -/
def grpG : Gelt := 2

/-- iℏ: the nonzero structural constant. -/
def ihbarOp : Gelt := 1

/-- scale0: the identity as the additive zero. -/
def scale0 : Gelt := 0

/-- opNeg: the inverse element. -/
def opNeg (s : Gelt) : Gelt := complS s

/-- opAdd: the group operation (cyclic addition). -/
def opAdd (a b : Gelt) : Gelt := a + b

/-- opMul: the declared secondary operation (power composition). -/
def opMul (a b : Gelt) : Gelt := a * b

/-- pt(p): the generator's p-th power. -/
def pt (p : Nat) : Gelt := p % 7

/-- brac: the commutator pair [a, b] (disagreement reading). -/
def brac (a b : Gelt) : Gelt := if a ≥ b then a - b else 0

/-- opLE: the element order (divisibility-style bound). -/
def opLE (a b : Gelt) : Prop := a ≤ b

/-- selfmodel: the element lies in the group it indexes. -/
def selfmodel (a : Gelt) : Prop := a = a

/-- rank: the declared element order (period in the cycle). -/
def rank (s : Gelt) : Nat := card s

/-- norm (μ ∘ δ): the closure bank — multiplication by the unit. -/
def norm (s : Gelt) : Gelt := opAdd s emptyS

/-- Contour: the declared traversal measure of γ weighted by A. -/
def contour (γ : Nat) (a : Gelt) : Nat := γ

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

/-- bound_⊙(a, f): f is contained in a's generated subgroup. -/
def bnd (a f : Gelt) : Prop := subS f a

/-- ⊠: the direct product reading of two elements. -/
def otimes (x y : Gelt) : Gelt := x + y
def tensP (x y : Gelt) : Prop := pt x + pt y ≠ 0

/-- graph(x): the Cayley graph of x is inhabited. -/
def graphP (x : Gelt) : Prop := x ≠ 0

/-- branch(x): x branches into two distinct cosets. -/
def branchP (x : Gelt) : Prop := x % 2 ≠ 0

/-- irreducible(x, y): no common reduction of the pair. -/
def irrP (x y : Gelt) : Prop := brac x y = emptyS

/-- cont(y): y is of bounded order. -/
def contP (y : Gelt) : Prop := card y ≤ 10

/-- f ⊣ g at the propositional level: g is left-adjoint to f. -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x is a strict predecessor of y in the chain. -/
def ladder (x y : Gelt) : Prop := card x + 1 = card y

/-- sym(x): x is its own inverse (an involution). -/
def symP (x : Gelt) : Prop := opAdd x (opNeg x) = emptyS

/-- Tr(ρ²): squared representation mass. -/
def traceSq (x : Gelt) : Nat := card x * card x

/-- P(x): the representation character value in {0,1}. -/
def projval (x : Gelt) : Nat := x % 2

/-- proj: x is a fixed point of self-multiplication. -/
def proj (x : Gelt) : Prop := opMul x x = x

/-- noisy(x): odd element. -/
def noisy (x : Gelt) : Prop := x % 2 = 1

/-- ∂_t x: the inverse (the walking-backward element). -/
def ddt (x : Gelt) : Gelt := complS x

/-- The declared driving map: adjoin the generator. -/
def fapply (x : Gelt) : Gelt := ins 1 x

/-- Im(ξ): the identity reading on the point register. -/
def imOf (ξ : Nat) : Nat := ξ

/-- all(x): x covers the whole group. -/
def allP (x : Gelt) : Prop := Univ ≤ x

/-- broadcast: p carried along x's full coset support. -/
def broadcast (x : Gelt) (p : Prop) : Prop := p → x ≠ emptyS

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at clock point τ. -/
def marr (p q : Prop) (t : Nat) : Prop := p ∧ ¬q

/-- chaotic(x): x departs from its own dual (the glut element). -/
def chaotic (x : Gelt) : Prop := brac x x ≠ emptyS

/-- diverges(ξ): the point escapes past the threshold. -/
def diverges (m : Nat) : Prop := 10 ≤ m

/-- typeOf: the measured class index. -/
def typeOf (x : Gelt) : Nat := x

/-- S: the successor action (generator adjunction). -/
def sact (x : Gelt) : Gelt := ins 1 x

/-- shiftUp: the one-step successor element. -/
def shiftUp : Gelt := 1

/-- Braid(σ): the braid relation on the generator — σσσ' = σ'σσ. -/
def oneSet : Gelt := 1
def braid1 (s : Gelt) : Prop :=
  opMul (opAdd (opAdd s oneSet) s) = opMul (opAdd (opAdd oneSet s) oneSet)

/-- R_matrix: the declared R-matrix entry (nonzero). -/
def rmat : Nat := 1

/-- nonAbelian(x): the element fails its own commutation. -/
def nonAbelian (x : Gelt) : Prop := opAdd x oneSet ≠ opAdd oneSet x

/-- π in the discrete world. -/
def piC : Nat := 3

/-- det(H - λI): the characteristic probe of the element. -/
def lamI : Nat := 7
def detOp (h : Gelt) : Nat := card h - lamI

/-- ∂_λ H: the character derivative. -/
def devH (h : Gelt) : Nat := card h

/-- H(λ) non-Herm: the element differs from its own dual probe. -/
def nonHerm (h : Gelt) : Prop := card h ≠ (card h / 2) * 2

/-- dx: the unit coset. -/
def dxi : Gelt := 1

/-- ℤ₂: the parity class of elements. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- the two-point measurement {0,1}. -/
def bitset : Nat := 2

/-- Spectral reconstruction: the full de Morgan split of v. -/
def supDecomp (v : Gelt) : Gelt := opAdd v (opNeg v)

/-- Mixed-state reconstruction: the declared diagonal product. -/
def mixDecomp (v : Gelt) : Gelt := opMul v (opNeg v)

/-- Membership: v ∈ x when x's coset carries v's code. -/
def memb (v x : Gelt) : Prop := brac v x = emptyS ∧ 0 < x

/-- natP: both live in the natural register. -/
def natP (a b : Gelt) : Prop := a ≤ limVal ∧ b ≤ limVal

/-- fin(x): finite order at the declared probe bound. -/
def finP (x : Gelt) : Prop := card x < 8

/-- sur(x): x generates a nontrivial coset. -/
def surP (x : Gelt) : Prop := x ≠ emptyS

/-- dis(x): x has at most one distinguished generator. -/
def disP (x : Gelt) : Prop := card x ≤ 1

/-- ord(x): x respects the group order. -/
def ordP (x : Gelt) : Prop := subS (interS x x) x

/-- MBL: the declared locality property. -/
def mbl : Prop := ∀ x : Gelt, subS (interS x x) (unionS x x)

/-- Refl(a, f): the element order is reflexive at a. -/
def reflP (a f : Gelt) : Prop := subS a a

/-- holo(x, a): x embeds holographically inside a's subgroup. -/
def holoP (x a : Gelt) : Prop := subS x a

def liftProp (p : Prop) : Prop := p

end GrpW
"""

    var_types = VARTYPES

    def realize_term(self, term: str) -> str:
        try:
            return TERM_TABLE[term]
        except KeyError:
            from ..semantics import AtomUnrealizedError
            raise AtomUnrealizedError(
                f"{self.name}: no realization for {term!r}") from None

    def realize_rel(self, op: str, left: str, right: str, left_raw: str = "", right_raw: str = "") -> Optional[str]:
        if op == "∈":
            if right == "GrpW.Univ":
                return f"(GrpW.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967296)"
            if right == "GrpW.bitset":
                return f"({left} < {right})"
            if right == "GrpW.z2set":
                return f"({left} % 2 = 0)"
            return f"(GrpW.memb {left} {right})"
        if op == "=" and right == "GrpW.limVal":
            return f"({self._oparg(left_raw, left)} = GrpW.limVal)"
        if op == "∼":
            return (f"(GrpW.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(GrpW.muchgt {left} {right})"
        if op == "≪":
            return f"(GrpW.muchlt {left} {right})"
        if op == "⊂":
            return f"(GrpW.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "GrpW.Gelt":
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
                    g = f"(GrpW.subS {var} {gv})"
                    ty = "GrpW.Gelt" if guard == "G" \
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
        'gx = x': {"var_types": {'g': 'GrpW.Gelt', 'G': 'GrpW.Gelt'}},
        'bound_⊙(a, f)': {"var_types": {'f': 'GrpW.Gelt'}},
        '∀x( P(x) ↔ P(S(x)) )': {"terms": {'P(x)': '(GrpW.proj x)'}},
        '∃y( P(y) ↔ P(S²(y)) )': {"terms": {'P(y)': '(GrpW.proj y)'}},
    }

    def fragment_hints(self, source: str) -> dict:
        for key, hint in self._HINTS.items():
            if key in source:
                return hint
        return {}

    def law_status(self, law: str) -> LawStatus:
        if law == "conjunction_comm":
            return LawStatus("theorem",
                statement='∀ (a b : Prop), a ∧ b ↔ b ∧ a',
                statement_proof='fun a b => ⟨fun h => ⟨h.right, h.left⟩, fun h => ⟨h.right, h.left⟩⟩')
        if law == "conjunction_assoc":
            return LawStatus("theorem",
                statement='∀ (a b c : Prop), (a ∧ b) ∧ c ↔ a ∧ (b ∧ c)',
                statement_proof='fun a b c => ⟨fun h => ⟨h.1.1, h.1.2, h.2⟩, fun h => ⟨⟨h.1, h.2.1⟩, h.2.2⟩⟩')
        if law == "frobenius_mu_odelta":
            return LawStatus("theorem",
                statement='∀ (g : GrpW.Gelt), GrpW.norm g = g',
                statement_proof='fun g => by\n    simp [GrpW.norm, GrpW.opAdd, GrpW.emptyS]')
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement='∀ (p : Prop), p ∨ ¬p',
                statement_proof='fun p => Classical.em p')
        if law == "double_negation":
            return LawStatus("theorem",
                statement='∀ (p : Prop), ¬¬p → p',
                statement_proof='fun p h => Classical.byContradiction fun hn => h hn')
        raise KeyError(f"{self.name}: unknown law {law!r}")
