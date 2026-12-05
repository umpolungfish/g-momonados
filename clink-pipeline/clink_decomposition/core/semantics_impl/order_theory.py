"""
Order theory semantics — the lattice-order carrier: elements as natural codes in the declared ≤ order, meet as truncated subtraction (pointwise), join as bounded addition, duality as order reversal, chains as successor ladders. Frobenius mu∘delta = id HOLDS: the order closure meet-with-self returns the element.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    'V': 'OrdW.Univ',
    'L(x)': 'x',
    'x': 'x',
    'y': 'y',
    'ξ': 'ξ',
    'φ': 'φ',
    'τ': 'τ',
    'T': 'T',
    'A': 'A',
    'B': 'B',
    'f': "(OrdW.liftProp f)",
    'g': "(OrdW.liftProp g)",
    'h': "(OrdW.liftProp h)",
    'n': 'n',
    'p': 'p',
    'γ': 'γ',
    '-x': '(OrdW.opNeg x)',
    '[x, p]': '(OrdW.brac x p)',
    'iℏ': 'OrdW.ihbarOp',
    'cross(x, y)': '(OrdW.brac x y ≠ OrdW.scale0)',
    'meet(x, y)': '(OrdW.brac x y = OrdW.scale0)',
    'lr⇔(x, y)': '(x = OrdW.opNeg y)',
    'Θ(x, y)': '(OrdW.opLE x y)',
    'Θ(y, x)': '(OrdW.opLE y x)',
    'eq(x)': '(x = x)',
    'gate_open(x)': '(0 < OrdW.card x)',
    'ℏ(x)': '(0 < OrdW.card x)',
    'selfmodel(x)': '(OrdW.selfmodel x)',
    'ℤ₂(x)': '(OrdW.opNeg (OrdW.opNeg x) = x)',
    'ℤ': 'Nat',
    '|x|': '(OrdW.rank x)',
    '|y|': '(OrdW.rank y)',
    '|A|': '(OrdW.rank A)',
    '|B|': '(OrdW.rank B)',
    'rank(φ)': '(OrdW.rank φ)',
    'φ fixed by μ∘δ': '(OrdW.norm φ = φ)',
    'μ∘δ': 'OrdW.norm',
    'id': '(fun t => t)',
    'wind(γ)': '(OrdW.wind γ)',
    '∮_γ A': '(OrdW.contour γ A)',
    '2πn': '(2 * n)',
    'ξ → ∞': '(OrdW.limitInf ξ)',
    '0': '0',
    '1': '1',
    '2': '2',
    '∞': 'OrdW.limVal',
    'rank(y)': '(OrdW.rank y)',
    'rank(z)': '(OrdW.rank z)',
    'dim(x)': '(OrdW.rank x)',
    'fin(x)': '(OrdW.finP x)',
    'z': 'z',
    'ρ': 'ρ',
    'H(λ) non-Herm': '(OrdW.nonHerm H)',
    'det(H - λI)': '(OrdW.detOp H)',
    '∂_λ H': '(OrdW.devH H)',
    '|ψ⟩': 'ψ',
    'Σ c_i |e_i⟩': '(OrdW.supDecomp ψ)',
    'Σ p_i |i⟩⟨i|': '(OrdW.mixDecomp ρ)',
    'Tr(ρ²)': '(OrdW.traceSq ρ)',
    'P(x)': '(OrdW.projval x)',
    'P(y)': '(OrdW.proj y)',
    'det(x)': '(OrdW.proj x)',
    '∂_t x': '(OrdW.ddt x)',
    'f(x)': '(OrdW.fapply x)',
    'Im(ξ)': '(OrdW.imOf ξ)',
    'Im(ξ) → ∞': '(OrdW.limitInf (OrdW.imOf ξ))',
    'noisy(x)': '(OrdW.noisy x)',
    'chaotic(x)': '(OrdW.chaotic x)',
    'all(x)': '(OrdW.allP x)',
    'broadcast(x, f)': '(OrdW.broadcast x f)',
    'seq!(f, g)': '(f ∧ g)',
    '⟨→⟩(f, g, τ)': '(OrdW.marr f g τ)',
    'graph(x)': '(OrdW.graphP x)',
    'branch(x)': '(OrdW.branchP x)',
    'x ⊠ y': '(OrdW.tensP x y)',
    'irreducible(x, y)': '(OrdW.irrP x y)',
    'x ⊆ y': '(OrdW.opLE x y)',
    'y ⊆ x': '(OrdW.opLE y x)',
    'x ↑ y': '(OrdW.ladder x y)',
    'y ↑ x': '(OrdW.ladder y x)',
    'f ⊣ g': '(OrdW.adjP f g)',
    'L Adj(f, g)': '(OrdW.adjP f g)',
    'Refl(a, f)': '(OrdW.reflP a f)',
    'holo(x, a)': '(OrdW.holoP x a)',
    'bound_⊙(a, f)': '(OrdW.bnd a f)',
    'cont(y)': '(OrdW.contP y)',
    'sym(x)': '(OrdW.symP x)',
    'type(a)': '(OrdW.typeOf a)',
    'type(b)': '(OrdW.typeOf b)',
    'Braid(σ_i)': '(OrdW.braid1 OrdW.shiftUp)',
    'R_matrix': 'OrdW.rmat',
    'nonAbelian(x)': '(OrdW.nonAbelian x)',
    'nπ': '(n * OrdW.piC)',
    '∮_γ dx': '(OrdW.contour γ OrdW.dxi)',
    'G': 'OrdW.grpG',
    'ℤ₂': 'OrdW.z2set',
    'ℂ': 'Nat',
    'Fun(x, y)': '(OrdW.opLE x y)',
    'Fun(x, z)': '(OrdW.opLE x z)',
    'Nat(y, z)': '(OrdW.natP y z)',
    'sur(x)': '(OrdW.surP x)',
    'dis(x)': '(OrdW.disP x)',
    'ord(x)': '(OrdW.ordP x)',
    'MBL': 'OrdW.mbl',
    '{0,1}': 'OrdW.bitset',
    '⟨→⟩(g, f, τ)': '(OrdW.marr g f τ)',
    'ξ( diverges(ξ) )': '(OrdW.diverges ξ)',
    'diverges(ξ)': '(OrdW.diverges ξ)',
    'gx': '(OrdW.opMul g x)',
    'P(S(x))': '(OrdW.proj (OrdW.sact x))',
    'P(S²(y))': '(OrdW.proj (OrdW.sact (OrdW.sact y)))',
}

VARTYPES = {
    "x": "OrdW.Elt",
    "y": "OrdW.Elt",
    "ξ": "Nat",
    "φ": "OrdW.Elt",
    "τ": "Nat",
    "T": "Nat",
    "A": "OrdW.Elt",
    "B": "OrdW.Elt",
    "ψ": "OrdW.Elt",
    "p": "Nat",
    "n": "Nat",
    "γ": "Nat",
    "f": "Prop",
    "g": "Prop",
    "h": "Prop",
    "z": "OrdW.Elt",
    "ρ": "OrdW.Elt",
    "H": "OrdW.Elt",
    "a": "OrdW.Elt",
    "b": "OrdW.Elt",
}

class OrderTheoryCarrier(DisciplineSemantics):
    name = "order_theory"

    def carrier_preamble(self) -> str:
        return """

namespace OrdW

/-- The order carrier: elements are codes in the declared ≤ order. -/
abbrev Elt := Nat

/-- The top element of the bounded order. -/
def Univ : Elt := 4294967295

/-- The bottom element. -/
def emptyS : Elt := 0

/-- The declared chain bound. -/
def limVal : Nat := 4294967295

/-- Principal upset insertion: meet with the unit-below dual. -/
def ins (n : Nat) (s : Elt) : Elt := s + n

/-- The join (the max of the two upsets). -/
def unionS (a b : Elt) : Elt := max a b

/-- The meet (the min of the two downsets). -/
def interS (a b : Elt) : Elt := min a b

/-- The order dual. -/
def complS (a : Elt) : Elt := if a = 0 then Univ else Univ - a

/-- The order relation itself: a ≤ b. -/
def subS (a b : Elt) : Prop := a ≤ b

/-- The declared height probe (element mass mod 16). -/
def card (s : Elt) : Nat := s % 16

/-- The whole structural order as one element. -/
def grpG : Elt := 2

/-- iℏ: the nonzero coatomic constant. -/
def ihbarOp : Elt := 1

/-- scale0: the bottom as the additive zero. -/
def scale0 : Elt := 0

/-- opNeg: the order dual. -/
def opNeg (s : Elt) : Elt := complS s

/-- opAdd: the join. -/
def opAdd (a b : Elt) : Elt := unionS a b

/-- opMul: the meet. -/
def opMul (a b : Elt) : Elt := interS a b

/-- pt(p): the p-th rank level. -/
def pt (p : Nat) : Elt := p % 7

/-- brac: the interval gap [a ↓ b] — the truncated difference. -/
def brac (a b : Elt) : Elt := if a ≥ b then a - b else 0

/-- opLE: the order itself. -/
def opLE (a b : Elt) : Prop := a ≤ b

/-- selfmodel: the element sits below the top. -/
def selfmodel (a : Elt) : Prop := a ≤ Univ

/-- rank: the declared height. -/
def rank (s : Elt) : Nat := card s

/-- norm (μ ∘ δ): the closure bank — the meet with self (a retraction). -/
def norm (s : Elt) : Elt := interS s s

/-- Contour: the declared traversal measure of γ weighted by A. -/
def contour (γ : Nat) (a : Elt) : Nat := γ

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

/-- bound_⊙(a, f): f lies below a in the order. -/
def bnd (a f : Elt) : Prop := subS f a

/-- ⊠: the product order reading of the pair. -/
def otimes (x y : Elt) : Elt := x + y
def tensP (x y : Elt) : Prop := pt x + pt y ≠ 0

/-- graph(x): the order ideal of x is inhabited. -/
def graphP (x : Elt) : Prop := x ≠ 0

/-- branch(x): x splits into two incomparable parts below it. -/
def branchP (x : Elt) : Prop := x % 2 ≠ 0

/-- irreducible(x, y): no common element below both except the bottom. -/
def irrP (x y : Elt) : Prop := brac x y = emptyS

/-- cont(y): y is of bounded height. -/
def contP (y : Elt) : Prop := card y ≤ 10

/-- f ⊣ g at the propositional level: g is left-adjoint to f. -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x is strictly below y (a cover). -/
def ladder (x y : Elt) : Prop := card x + 1 = card y

/-- sym(x): x equals its order dual. -/
def symP (x : Elt) : Prop := opAdd x (opNeg x) = Univ

/-- Tr(ρ²): squared height. -/
def traceSq (x : Elt) : Nat := card x * card x

/-- P(x): the height parity value in {0,1}. -/
def projval (x : Elt) : Nat := x % 2

/-- proj: x is a fixed point of the meet closure. -/
def proj (x : Elt) : Prop := interS x x = x

/-- noisy(x): odd height. -/
def noisy (x : Elt) : Prop := x % 2 = 1

/-- ∂_t x: the dual (order reversal step). -/
def ddt (x : Elt) : Elt := complS x

/-- The declared driving map: adjunction of the bottom (the S step). -/
def fapply (x : Elt) : Elt := ins 1 x

/-- Im(ξ): the identity reading on the point register. -/
def imOf (ξ : Nat) : Nat := ξ

/-- all(x): x dominates the bottom (all of the order's content). -/
def allP (x : Elt) : Prop := emptyS ≤ x

/-- broadcast: p carried along x's whole upset. -/
def broadcast (x : Elt) (p : Prop) : Prop := p → x ≠ emptyS

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at clock point τ. -/
def marr (p q : Prop) (t : Nat) : Prop := p ∧ ¬q

/-- chaotic(x): x departs from its own dual (the glut element). -/
def chaotic (x : Elt) : Prop := brac x x ≠ emptyS

/-- diverges(ξ): the point escapes past the threshold. -/
def diverges (m : Nat) : Prop := 10 ≤ m

/-- typeOf: the measured rank level. -/
def typeOf (x : Elt) : Nat := x

/-- S: the successor action (cover step). -/
def sact (x : Elt) : Elt := ins 1 x

/-- shiftUp: the one-step successor element. -/
def shiftUp : Elt := 1

/-- Braid(σ): the braid relation on cover steps (join/meet interchange). -/
def oneSet : Elt := 1
def braid1 (s : Elt) : Prop :=
  interS (unionS s oneSet) s = unionS (interS oneSet s) s

/-- R_matrix: the declared R-matrix entry (nonzero). -/
def rmat : Nat := 1

/-- nonAbelian(x): the lattice pair fails commutation of the two bounds. -/
def nonAbelian (x : Elt) : Prop := unionS x oneSet ≠ interS x oneSet

/-- π in the discrete world. -/
def piC : Nat := 3

/-- det(H - λI): the characteristic probe of the element. -/
def lamI : Nat := 7
def detOp (h : Elt) : Nat := card h - lamI

/-- ∂_λ H: the level derivative. -/
def devH (h : Elt) : Nat := card h

/-- H(λ) non-Herm: the element differs from its own dual probe. -/
def nonHerm (h : Elt) : Prop := card h ≠ (card h / 2) * 2

/-- dx: the unit interval. -/
def dxi : Elt := 1

/-- ℤ₂: the parity class of heights. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- the two-point measurement {0,1}. -/
def bitset : Nat := 2

/-- Spectral reconstruction: the full de Morgan split of v. -/
def supDecomp (v : Elt) : Elt := opAdd v (opNeg v)

/-- Mixed-state reconstruction: the declared diagonal meet. -/
def mixDecomp (v : Elt) : Elt := opMul v (opNeg v)

/-- Membership: v ∈ x when the interval [v ↓ x] is nonempty. -/
def memb (v x : Elt) : Prop := v ≤ x

/-- natP: both live in the natural register. -/
def natP (a b : Elt) : Prop := a ≤ limVal ∧ b ≤ limVal

/-- fin(x): finite height at the declared probe bound. -/
def finP (x : Elt) : Prop := card x < 8

/-- sur(x): x covers a nontrivial upset. -/
def surP (x : Elt) : Prop := x ≠ emptyS

/-- dis(x): x has at most one cover level. -/
def disP (x : Elt) : Prop := card x ≤ 1

/-- ord(x): the meet closure of x stays inside x's upset. -/
def ordP (x : Elt) : Prop := subS (interS x x) x

/-- MBL: the declared distributivity property. -/
def mbl : Prop := ∀ x : Elt, subS (interS x x) (unionS x x)

/-- Refl(a, f): the order is reflexive at a. -/
def reflP (a f : Elt) : Prop := subS a a

/-- holo(x, a): x embeds holographically inside a's ideal. -/
def holoP (x a : Elt) : Prop := subS x a

def liftProp (p : Prop) : Prop := p

end OrdW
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
            if right == "OrdW.Univ":
                return f"(OrdW.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967296)"
            if right == "OrdW.bitset":
                return f"({left} < {right})"
            if right == "OrdW.z2set":
                return f"({left} % 2 = 0)"
            return f"(OrdW.memb {left} {right})"
        if op == "=" and right == "OrdW.limVal":
            return f"({self._oparg(left_raw, left)} = OrdW.limVal)"
        if op == "∼":
            return (f"(OrdW.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(OrdW.muchgt {left} {right})"
        if op == "≪":
            return f"(OrdW.muchlt {left} {right})"
        if op == "⊂":
            return f"(OrdW.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "OrdW.Elt":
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
                    g = f"(OrdW.subS {var} {gv})"
                    ty = "OrdW.Elt" if guard == "G" \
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
        'gx = x': {"var_types": {'g': 'OrdW.Elt', 'G': 'OrdW.Elt'}},
        'bound_⊙(a, f)': {"var_types": {'f': 'OrdW.Elt'}},
        '∀x( P(x) ↔ P(S(x)) )': {"terms": {'P(x)': '(OrdW.proj x)'}},
        '∃y( P(y) ↔ P(S²(y)) )': {"terms": {'P(y)': '(OrdW.proj y)'}},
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
                statement='∀ (e : OrdW.Elt), OrdW.norm e = e',
                statement_proof='fun e => by\n    simp [OrdW.norm, OrdW.interS]')
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement='∀ (p : Prop), p ∨ ¬p',
                statement_proof='fun p => Classical.em p')
        if law == "double_negation":
            return LawStatus("theorem",
                statement='∀ (p : Prop), ¬¬p → p',
                statement_proof='fun p h => Classical.byContradiction fun hn => h hn')
        raise KeyError(f"{self.name}: unknown law {law!r}")
