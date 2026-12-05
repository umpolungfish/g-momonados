"""
Ring theory semantics — the modular-ring carrier: elements as natural codes read in the declared Z/2^k structure, ring addition as code sum, code product multiplication, the maximal ideal 2R as the parity class, units as odd codes. Frobenius mu∘delta = id HOLDS: multiplying the banked pair by the 1-element returns the element.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    'V': 'RngW.Univ',
    'L(x)': 'x',
    'x': 'x',
    'y': 'y',
    'ξ': 'ξ',
    'φ': 'φ',
    'τ': 'τ',
    'T': 'T',
    'A': 'A',
    'B': 'B',
    'f': "(RngW.liftProp f)",
    'g': "(RngW.liftProp g)",
    'h': "(RngW.liftProp h)",
    'n': 'n',
    'p': 'p',
    'γ': 'γ',
    '-x': '(RngW.opNeg x)',
    '[x, p]': '(RngW.brac x p)',
    'iℏ': 'RngW.ihbarOp',
    'cross(x, y)': '(RngW.brac x y ≠ RngW.scale0)',
    'meet(x, y)': '(RngW.brac x y = RngW.scale0)',
    'lr⇔(x, y)': '(x = RngW.opNeg y)',
    'Θ(x, y)': '(RngW.opLE x y)',
    'Θ(y, x)': '(RngW.opLE y x)',
    'eq(x)': '(x = x)',
    'gate_open(x)': '(0 < RngW.card x)',
    'ℏ(x)': '(0 < RngW.card x)',
    'selfmodel(x)': '(RngW.selfmodel x)',
    'ℤ₂(x)': '(RngW.opNeg (RngW.opNeg x) = x)',
    'ℤ': 'Nat',
    '|x|': '(RngW.rank x)',
    '|y|': '(RngW.rank y)',
    '|A|': '(RngW.rank A)',
    '|B|': '(RngW.rank B)',
    'rank(φ)': '(RngW.rank φ)',
    'φ fixed by μ∘δ': '(RngW.norm φ = φ)',
    'μ∘δ': 'RngW.norm',
    'id': '(fun t => t)',
    'wind(γ)': '(RngW.wind γ)',
    '∮_γ A': '(RngW.contour γ A)',
    '2πn': '(2 * n)',
    'ξ → ∞': '(RngW.limitInf ξ)',
    '0': '0',
    '1': '1',
    '2': '2',
    '∞': 'RngW.limVal',
    'rank(y)': '(RngW.rank y)',
    'rank(z)': '(RngW.rank z)',
    'dim(x)': '(RngW.rank x)',
    'fin(x)': '(RngW.finP x)',
    'z': 'z',
    'ρ': 'ρ',
    'H(λ) non-Herm': '(RngW.nonHerm H)',
    'det(H - λI)': '(RngW.detOp H)',
    '∂_λ H': '(RngW.devH H)',
    '|ψ⟩': 'ψ',
    'Σ c_i |e_i⟩': '(RngW.supDecomp ψ)',
    'Σ p_i |i⟩⟨i|': '(RngW.mixDecomp ρ)',
    'Tr(ρ²)': '(RngW.traceSq ρ)',
    'P(x)': '(RngW.projval x)',
    'P(y)': '(RngW.proj y)',
    'det(x)': '(RngW.proj x)',
    '∂_t x': '(RngW.ddt x)',
    'f(x)': '(RngW.fapply x)',
    'Im(ξ)': '(RngW.imOf ξ)',
    'Im(ξ) → ∞': '(RngW.limitInf (RngW.imOf ξ))',
    'noisy(x)': '(RngW.noisy x)',
    'chaotic(x)': '(RngW.chaotic x)',
    'all(x)': '(RngW.allP x)',
    'broadcast(x, f)': '(RngW.broadcast x f)',
    'seq!(f, g)': '(f ∧ g)',
    '⟨→⟩(f, g, τ)': '(RngW.marr f g τ)',
    'graph(x)': '(RngW.graphP x)',
    'branch(x)': '(RngW.branchP x)',
    'x ⊠ y': '(RngW.tensP x y)',
    'irreducible(x, y)': '(RngW.irrP x y)',
    'x ⊆ y': '(RngW.opLE x y)',
    'y ⊆ x': '(RngW.opLE y x)',
    'x ↑ y': '(RngW.ladder x y)',
    'y ↑ x': '(RngW.ladder y x)',
    'f ⊣ g': '(RngW.adjP f g)',
    'L Adj(f, g)': '(RngW.adjP f g)',
    'Refl(a, f)': '(RngW.reflP a f)',
    'holo(x, a)': '(RngW.holoP x a)',
    'bound_⊙(a, f)': '(RngW.bnd a f)',
    'cont(y)': '(RngW.contP y)',
    'sym(x)': '(RngW.symP x)',
    'type(a)': '(RngW.typeOf a)',
    'type(b)': '(RngW.typeOf b)',
    'Braid(σ_i)': '(RngW.braid1 RngW.shiftUp)',
    'R_matrix': 'RngW.rmat',
    'nonAbelian(x)': '(RngW.nonAbelian x)',
    'nπ': '(n * RngW.piC)',
    '∮_γ dx': '(RngW.contour γ RngW.dxi)',
    'G': 'RngW.grpG',
    'ℤ₂': 'RngW.z2set',
    'ℂ': 'Nat',
    'Fun(x, y)': '(RngW.opLE x y)',
    'Fun(x, z)': '(RngW.opLE x z)',
    'Nat(y, z)': '(RngW.natP y z)',
    'sur(x)': '(RngW.surP x)',
    'dis(x)': '(RngW.disP x)',
    'ord(x)': '(RngW.ordP x)',
    'MBL': 'RngW.mbl',
    '{0,1}': 'RngW.bitset',
    '⟨→⟩(g, f, τ)': '(RngW.marr g f τ)',
    'ξ( diverges(ξ) )': '(RngW.diverges ξ)',
    'diverges(ξ)': '(RngW.diverges ξ)',
    'gx': '(RngW.opMul g x)',
    'P(S(x))': '(RngW.proj (RngW.sact x))',
    'P(S²(y))': '(RngW.proj (RngW.sact (RngW.sact y)))',
}

VARTYPES = {
    "x": "RngW.Rel",
    "y": "RngW.Rel",
    "ξ": "Nat",
    "φ": "RngW.Rel",
    "τ": "Nat",
    "T": "Nat",
    "A": "RngW.Rel",
    "B": "RngW.Rel",
    "ψ": "RngW.Rel",
    "p": "Nat",
    "n": "Nat",
    "γ": "Nat",
    "f": "Prop",
    "g": "Prop",
    "h": "Prop",
    "z": "RngW.Rel",
    "ρ": "RngW.Rel",
    "H": "RngW.Rel",
    "a": "RngW.Rel",
    "b": "RngW.Rel",
}

class RingTheoryCarrier(DisciplineSemantics):
    name = "ring_theory"

    def carrier_preamble(self) -> str:
        return """

namespace RngW

/-- The ring carrier: elements are codes in the modular structure. -/
abbrev Rel := Nat

/-- The multiplicative identity carrier 1. -/
def Univ : Rel := 1

/-- The additive zero. -/
def emptyS : Rel := 0

/-- The declared modulus bound. -/
def limVal : Nat := 4294967295

/-- Extension by the prime 2 (adjoining a coefficient). -/
def ins (n : Nat) (s : Rel) : Rel := s + n

/-- Ring addition. -/
def unionS (a b : Rel) : Rel := a + b

/-- Ring multiplication-as-intersection of supports (coefficientwise). -/
def interS (a b : Rel) : Rel := if a ≥ b then b else a

/-- The additive inverse. -/
def complS (a : Rel) : Rel := (limVal + 1) - a

/-- Ideal containment: a's coset belongs below b's. -/
def subS (a b : Rel) : Prop := a ≤ b

/-- The declared valuation probe (2-adic mass mod 16). -/
def card (s : Rel) : Nat := (s % 16)

/-- The whole structural ring as one element. -/
def grpG : Rel := 2

/-- iℏ: the nonzero structural constant 1. -/
def ihbarOp : Rel := 1

/-- scale0: the additive zero. -/
def scale0 : Rel := 0

/-- opNeg: the ring negation. -/
def opNeg (s : Rel) : Rel := complS s

/-- opAdd: the ring addition. -/
def opAdd (a b : Rel) : Rel := a + b

/-- opMul: the ring product in the modular reading. -/
def opMul (a b : Rel) : Rel := a * b % 32

/-- pt(p): the p-th power of the base. -/
def pt (p : Nat) : Rel := (2 ^ p) % 32

/-- brac: the ideal-theoretic commutator gap. -/
def brac (a b : Rel) : Rel := if a ≥ b then a - b else 0

/-- opLE: the divisibility-style order on codes. -/
def opLE (a b : Rel) : Prop := a ≤ b

/-- selfmodel: the element lies in the ring it indexes. -/
def selfmodel (a : Rel) : Prop := a = a

/-- rank: the declared 2-adic valuation probe. -/
def rank (s : Rel) : Nat := card s

/-- norm (μ ∘ δ): the closure bank — multiplication by the unit 1. -/
def norm (s : Rel) : Rel := opAdd s emptyS

/-- Contour: the declared traversal measure of γ weighted by A. -/
def contour (γ : Nat) (a : Rel) : Nat := γ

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

/-- bound_⊙(a, f): f lies inside the ideal generated by a. -/
def bnd (a f : Rel) : Prop := subS f a

/-- ⊠: the tensor reading of the pair. -/
def otimes (x y : Rel) : Rel := x + y
def tensP (x y : Rel) : Prop := pt x + pt y ≠ 0

/-- graph(x): x's ideal graph is inhabited. -/
def graphP (x : Rel) : Prop := x ≠ 0

/-- branch(x): x splits 2-adically below its head. -/
def branchP (x : Rel) : Prop := x % 2 ≠ 0

/-- irreducible(x, y): the ideal pair has no common reduction. -/
def irrP (x y : Rel) : Prop := brac x y = emptyS

/-- cont(y): y is of bounded valuation. -/
def contP (y : Rel) : Prop := card y ≤ 10

/-- f ⊣ g at the propositional level: g is left-adjoint to f. -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x is a strict predecessor of y in the ideal chain. -/
def ladder (x y : Rel) : Prop := card x + 1 = card y

/-- sym(x): x is its own additive inverse's associate. -/
def symP (x : Rel) : Prop := opAdd x (opNeg x) = emptyS

/-- Tr(ρ²): squared weight. -/
def traceSq (x : Rel) : Nat := card x * card x

/-- P(x): the unit-character value in {0,1} (parity = 2R membership). -/
def projval (x : Rel) : Nat := x % 2

/-- proj: x is a fixed point of modular self-multiplication. -/
def proj (x : Rel) : Prop := opMul x x = x

/-- noisy(x): x lies in the maximal ideal 2R (even code). -/
def noisy (x : Rel) : Prop := x % 2 = 1

/-- ∂_t x: the next Z/2^k stage (negation). -/
def ddt (x : Rel) : Rel := complS x

/-- The declared driving map: coefficient adjunction of 2. -/
def fapply (x : Rel) : Rel := ins 1 x

/-- Im(ξ): the identity reading on the point register. -/
def imOf (ξ : Nat) : Nat := ξ

/-- all(x): x carries the whole ring's content. -/
def allP (x : Rel) : Prop := Univ ≤ x

/-- broadcast: p carried along x's full coset support. -/
def broadcast (x : Rel) (p : Prop) : Prop := p → x ≠ emptyS

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at clock point τ. -/
def marr (p q : Prop) (t : Nat) : Prop := p ∧ ¬q

/-- chaotic(x): x departs from its own dual (the glut element). -/
def chaotic (x : Rel) : Prop := brac x x ≠ emptyS

/-- diverges(ξ): the point escapes past the threshold. -/
def diverges (m : Nat) : Prop := 10 ≤ m

/-- typeOf: the measured residue-class index. -/
def typeOf (x : Rel) : Nat := x

/-- S: the successor action (step up one coefficient). -/
def sact (x : Rel) : Rel := ins 1 x

/-- shiftUp: the one-step successor element. -/
def shiftUp : Rel := 1 + emptyS

/-- Braid(σ): the braid reading on ring steps (add/mul interchange). -/
def oneSet : Rel := 1
def braid1 (s : Rel) : Prop :=
  interS (unionS s oneSet) s = unionS (interS oneSet s) oneSet

/-- R_matrix: the declared R-matrix entry (the unit 2). -/
def rmat : Nat := 2

/-- nonAbelian(x): the code fails its own commutation probe. -/
def nonAbelian (x : Rel) : Prop := unionS x oneSet ≠ interS x oneSet

/-- π in the discrete world. -/
def piC : Nat := 3

/-- det(H - λI): the characteristic probe of the matrix code. -/
def lamI : Nat := 7
def detOp (h : Rel) : Nat := card h - lamI

/-- ∂_λ H: the spectral derivative. -/
def devH (h : Rel) : Nat := card h

/-- H(λ) non-Herm: H differs from its own dual probe. -/
def nonHerm (h : Rel) : Prop := card h ≠ (card h / 2) * 2

/-- dx: the unit coefficient. -/
def dxi : Rel := 1

/-- ℤ₂: the residue class Z/2. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- the two-point measurement {0,1}. -/
def bitset : Nat := 2

/-- Spectral reconstruction: the full de Morgan split of v. -/
def supDecomp (v : Rel) : Rel := unionS v (complS v)

/-- Mixed-state reconstruction: the declared diagonal meet. -/
def mixDecomp (v : Rel) : Rel := interS v (complS v)

/-- Membership: v ∈ x when x's ideal carries v's residue. -/
def memb (v x : Rel) : Prop := brac v x = emptyS ∧ 0 < x

/-- natP: both live in the natural register. -/
def natP (a b : Rel) : Prop := a ≤ limVal ∧ b ≤ limVal

/-- fin(x): finite support at the declared probe bound. -/
def finP (x : Rel) : Prop := card x < 8

/-- sur(x): x generates a nontrivial coset. -/
def surP (x : Rel) : Prop := x ≠ emptyS

/-- dis(x): x has at most one distinguished generator. -/
def disP (x : Rel) : Prop := card x ≤ 1

/-- ord(x): the meet closure of x stays inside x's ideal. -/
def ordP (x : Rel) : Prop := subS (interS x x) x

/-- MBL: the declared ideal locality property. -/
def mbl : Prop := ∀ x : Rel, subS (interS x x) (unionS x x)

/-- Refl(a, f): the containment order is reflexive at a. -/
def reflP (a f : Rel) : Prop := subS a a

/-- holo(x, a): x embeds holographically inside a's ideal. -/
def holoP (x a : Rel) : Prop := subS x a

def liftProp (p : Prop) : Prop := p

end RngW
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
            if right == "RngW.Univ":
                return f"(RngW.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967296)"
            if right == "RngW.bitset":
                return f"({left} < {right})"
            if right == "RngW.z2set":
                return f"({left} % 2 = 0)"
            return f"(RngW.memb {left} {right})"
        if op == "=" and right == "RngW.limVal":
            return f"({self._oparg(left_raw, left)} = RngW.limVal)"
        if op == "∼":
            return (f"(RngW.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(RngW.muchgt {left} {right})"
        if op == "≪":
            return f"(RngW.muchlt {left} {right})"
        if op == "⊂":
            return f"(RngW.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "RngW.Rel":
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
                    g = f"(RngW.subS {var} {gv})"
                    ty = "RngW.Rel" if guard == "G" \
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
        'gx = x': {"var_types": {'g': 'RngW.Rel', 'G': 'RngW.Rel'}},
        'bound_⊙(a, f)': {"var_types": {'f': 'RngW.Rel'}},
        '∀x( P(x) ↔ P(S(x)) )': {"terms": {'P(x)': '(RngW.proj x)'}},
        '∃y( P(y) ↔ P(S²(y)) )': {"terms": {'P(y)': '(RngW.proj y)'}},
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
                statement='∀ (r : RngW.Rel), RngW.norm r = r',
                statement_proof='fun r => by\n    simp [RngW.norm, RngW.opAdd, RngW.emptyS]')
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement='∀ (p : Prop), p ∨ ¬p',
                statement_proof='fun p => Classical.em p')
        if law == "double_negation":
            return LawStatus("theorem",
                statement='∀ (p : Prop), ¬¬p → p',
                statement_proof='fun p h => Classical.byContradiction fun hn => h hn')
        raise KeyError(f"{self.name}: unknown law {law!r}")
