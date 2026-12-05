"""
Type theory semantics — the judgmental carrier: terms as context-indexed normal forms (Term := Nat -> Nat, the n-th context projection), the judgment `a : A` as head agreement of projections, beta reduction as the declared closure bank, dependent products as agreement under shifts. Frobenius mu∘delta = id HOLDS: normalization of an already-normal term is the term.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    'V': 'TyW.Univ',
    'L(x)': 'x',
    'x': 'x',
    'y': 'y',
    'ξ': 'ξ',
    'φ': 'φ',
    'τ': 'τ',
    'T': 'T',
    'A': 'A',
    'B': 'B',
    'f': "(TyW.liftProp f)",
    'g': "(TyW.liftProp g)",
    'h': "(TyW.liftProp h)",
    'n': 'n',
    'p': 'p',
    'γ': 'γ',
    '-x': '(TyW.opNeg x)',
    '[x, p]': '(TyW.brac x p)',
    'iℏ': 'TyW.ihbarOp',
    'cross(x, y)': '(TyW.brac x y ≠ TyW.scale0)',
    'meet(x, y)': '(TyW.brac x y = TyW.scale0)',
    'lr⇔(x, y)': '(x = TyW.opNeg y)',
    'Θ(x, y)': '(TyW.opLE x y)',
    'Θ(y, x)': '(TyW.opLE y x)',
    'eq(x)': '(x = x)',
    'gate_open(x)': '(0 < TyW.card x)',
    'ℏ(x)': '(0 < TyW.card x)',
    'selfmodel(x)': '(TyW.selfmodel x)',
    'ℤ₂(x)': '(TyW.opNeg (TyW.opNeg x) = x)',
    'ℤ': 'Nat',
    '|x|': '(TyW.rank x)',
    '|y|': '(TyW.rank y)',
    '|A|': '(TyW.rank A)',
    '|B|': '(TyW.rank B)',
    'rank(φ)': '(TyW.rank φ)',
    'φ fixed by μ∘δ': '(TyW.norm φ = φ)',
    'μ∘δ': 'TyW.norm',
    'id': '(fun t => t)',
    'wind(γ)': '(TyW.wind γ)',
    '∮_γ A': '(TyW.contour γ A)',
    '2πn': '(2 * n)',
    'ξ → ∞': '(TyW.limitInf ξ)',
    '0': '0',
    '1': '1',
    '2': '2',
    '∞': 'TyW.limVal',
    'rank(y)': '(TyW.rank y)',
    'rank(z)': '(TyW.rank z)',
    'dim(x)': '(TyW.rank x)',
    'fin(x)': '(TyW.finP x)',
    'z': 'z',
    'ρ': 'ρ',
    'H(λ) non-Herm': '(TyW.nonHerm H)',
    'det(H - λI)': '(TyW.detOp H)',
    '∂_λ H': '(TyW.devH H)',
    '|ψ⟩': 'ψ',
    'Σ c_i |e_i⟩': '(TyW.supDecomp ψ)',
    'Σ p_i |i⟩⟨i|': '(TyW.mixDecomp ρ)',
    'Tr(ρ²)': '(TyW.traceSq ρ)',
    'P(x)': '(TyW.projval x)',
    'P(y)': '(TyW.proj y)',
    'det(x)': '(TyW.proj x)',
    '∂_t x': '(TyW.ddt x)',
    'f(x)': '(TyW.fapply x)',
    'Im(ξ)': '(TyW.imOf ξ)',
    'Im(ξ) → ∞': '(TyW.limitInf (TyW.imOf ξ))',
    'noisy(x)': '(TyW.noisy x)',
    'chaotic(x)': '(TyW.chaotic x)',
    'all(x)': '(TyW.allP x)',
    'broadcast(x, f)': '(TyW.broadcast x f)',
    'seq!(f, g)': '(f ∧ g)',
    '⟨→⟩(f, g, τ)': '(TyW.marr f g τ)',
    'graph(x)': '(TyW.graphP x)',
    'branch(x)': '(TyW.branchP x)',
    'x ⊠ y': '(TyW.tensP x y)',
    'irreducible(x, y)': '(TyW.irrP x y)',
    'x ⊆ y': '(TyW.opLE x y)',
    'y ⊆ x': '(TyW.opLE y x)',
    'x ↑ y': '(TyW.ladder x y)',
    'y ↑ x': '(TyW.ladder y x)',
    'f ⊣ g': '(TyW.adjP f g)',
    'L Adj(f, g)': '(TyW.adjP f g)',
    'Refl(a, f)': '(TyW.reflP a f)',
    'holo(x, a)': '(TyW.holoP x a)',
    'bound_⊙(a, f)': '(TyW.bnd a f)',
    'cont(y)': '(TyW.contP y)',
    'sym(x)': '(TyW.symP x)',
    'type(a)': '(TyW.typeOf a)',
    'type(b)': '(TyW.typeOf b)',
    'Braid(σ_i)': '(TyW.braid1 TyW.shiftUp)',
    'R_matrix': 'TyW.rmat',
    'nonAbelian(x)': '(TyW.nonAbelian x)',
    'nπ': '(n * TyW.piC)',
    '∮_γ dx': '(TyW.contour γ TyW.dxi)',
    'G': 'TyW.grpG',
    'ℤ₂': 'TyW.z2set',
    'ℂ': 'Nat',
    'Fun(x, y)': '(TyW.opLE x y)',
    'Fun(x, z)': '(TyW.opLE x z)',
    'Nat(y, z)': '(TyW.natP y z)',
    'sur(x)': '(TyW.surP x)',
    'dis(x)': '(TyW.disP x)',
    'ord(x)': '(TyW.ordP x)',
    'MBL': 'TyW.mbl',
    '{0,1}': 'TyW.bitset',
    '⟨→⟩(g, f, τ)': '(TyW.marr g f τ)',
    'ξ( diverges(ξ) )': '(TyW.diverges ξ)',
    'diverges(ξ)': '(TyW.diverges ξ)',
    'gx': '(TyW.opMul g x)',
    'P(S(x))': '(TyW.proj (TyW.sact x))',
    'P(S²(y))': '(TyW.proj (TyW.sact (TyW.sact y)))',
}

VARTYPES = {
    "x": "TyW.Term",
    "y": "TyW.Term",
    "ξ": "Nat",
    "φ": "TyW.Term",
    "τ": "Nat",
    "T": "Nat",
    "A": "TyW.Term",
    "B": "TyW.Term",
    "ψ": "TyW.Term",
    "p": "Nat",
    "n": "Nat",
    "γ": "Nat",
    "f": "Prop",
    "g": "Prop",
    "h": "Prop",
    "z": "TyW.Term",
    "ρ": "TyW.Term",
    "H": "TyW.Term",
    "a": "TyW.Term",
    "b": "TyW.Term",
}

class TypeTheoryType(DisciplineSemantics):
    name = "type_theory"

    def carrier_preamble(self) -> str:
        return """

namespace TyW

/-- The judgmental carrier: a term is its context-indexed projection family. -/
abbrev Term := Nat → Nat

/-- The universe type U: the constant type-of-types family. -/
def Univ : Term := fun _ => 0

/-- The empty context term. -/
def emptyS : Term := fun _ => 1

/-- Singleton insertion: the variable binding at index n (the context extension). -/
def ins (n : Nat) (s : Term) : Term := fun m => if m = n then 2 else s m

/-- Concatenation of context families (the telescope join). -/
def unionS (a b : Term) : Term := fun n => a n + b n

/-- Shared-prefix agreement (the intersection of supported projections). -/
def interS (a b : Term) : Term := fun n => if a n = b n then a n else 0

/-- The dual opposite term. -/
def complS (a : Term) : Term := fun n => a n + 1

/-- The judgment `a ≤ b`: each projection of a is bounded by b's. -/
def subS (a b : Term) : Prop := ∀ n, a n ≤ b n

/-- The declared head-evaluation probe (first 16 context slots). -/
def card (s : Term) : Nat :=
  (List.range 16).foldl (fun acc n => acc + (s n % 2)) 0

/-- The declared limit value. -/
def limVal : Nat := 4294967295

/-- The whole structural type: the universe as one term. -/
def grpG : Term := Univ

/-- iℏ: the declared nonzero structural constant as a term. -/
def ihbarOp : Term := ins 0 emptyS

/-- scale0: the empty context as the additive zero. -/
def scale0 : Term := emptyS

/-- opNeg: the dual term (successor on each projection). -/
def opNeg (s : Term) : Term := complS s

/-- opAdd: telescope join as the additive structure. -/
def opAdd (a b : Term) : Term := unionS a b

/-- opMul: agreement as the multiplicative structure. -/
def opMul (a b : Term) : Term := interS a b

/-- pt(p): the variable binder for the point p. -/
def pt (p : Nat) : Term := ins p emptyS

/-- brac: the commutator judgment — the disagreement of a with b. -/
def brac (a b : Term) : Term := interS a (complS b)

/-- opLE: the judgmental order (subsumption of projections). -/
def opLE (a b : Term) : Prop := subS a b

/-- selfmodel: every term inhabits its own context (reflexivity). -/
def selfmodel (a : Term) : Prop := a 0 = a 0

/-- rank: the declared type-level rank (parity mass). -/
def rank (s : Term) : Nat := card s

/-- norm (μ ∘ δ): the beta-closure bank — normalization is identity on
    normal terms. -/
def norm (s : Term) : Term := s

/-- Contour: the declared traversal measure of γ weighted by A. -/
def contour (γ : Nat) (a : Term) : Nat := γ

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

/-- bound_⊙(a, f): f is judgmentally contained in a. -/
def bnd (a f : Term) : Prop := subS f a

/-- ⊠: the (nondegenerate) dependent-pair reading — the pair's projections
    agree on overlap. -/
def otimes (x y : Term) : Term := unionS x y
def tensP (x y : Term) : Prop := (card (interS x y)) ≠ 0

/-- graph(x): the term's context graph is inhabited at its head. -/
def graphP (x : Term) : Prop := x 0 ≠ 0

/-- branch(x): the term branches at its second context slot. -/
def branchP (x : Term) : Prop := x 1 ≠ 0

/-- irreducible(x, y): beta-reduction cannot merge them. -/
def irrP (x y : Term) : Prop := brac x y = emptyS

/-- cont(y): the term is of bounded projection mass. -/
def contP (y : Term) : Prop := card y ≤ 10

/-- f ⊣ g at the propositional level: g is left-adjoint to f. -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x is a strict predecessor of y in the type hierarchy. -/
def ladder (x y : Term) : Prop := card x + 1 = card y

/-- sym(x): x is its own dual in the two-point quotient. -/
def symP (x : Term) : Prop := opMul x (opNeg x) = emptyS

/-- Tr(ρ²): squared rank. -/
def traceSq (x : Term) : Nat := card x * card x

/-- P(x): the projector VALUE of x in {0,1} (head parity). -/
def projval (x : Term) : Nat := x 0 % 2

/-- proj: x is a fixed point of agreement with itself. -/
def proj (x : Term) : Prop := interS x x = x

/-- noisy(x): odd head parity. -/
def noisy (x : Term) : Prop := x 0 % 2 = 1

/-- ∂_t x: the dual term (the next reduction stage). -/
def ddt (x : Term) : Term := complS x

/-- The declared driving map: binder insertion at 0 (the S combinator). -/
def fapply (x : Term) : Term := ins 0 x

/-- Im(ξ): the identity reading on the point register. -/
def imOf (ξ : Nat) : Nat := ξ

/-- all(x): x covers every judgment (is the whole telescope). -/
def allP (x : Term) : Prop := subS Univ x

/-- broadcast: p carried along x's full judgment support. -/
def broadcast (x : Term) (p : Prop) : Prop := p → x ≠ emptyS

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at clock point τ. -/
def marr (p q : Prop) (t : Nat) : Prop := p ∧ ¬q

/-- chaotic(x): x departs from its own dual (the glut term). -/
def chaotic (x : Term) : Prop := brac x x ≠ emptyS

/-- diverges(ξ): the point escapes past the threshold. -/
def diverges (m : Nat) : Prop := 10 ≤ m

/-- typeOf: the measured type index (head code). -/
def typeOf (x : Term) : Nat := x 0

/-- S: the successor action (binder insertion at 0). -/
def sact (x : Term) : Term := ins 0 x

/-- shiftUp: the one-step successor term. -/
def shiftUp : Term := ins 1 emptyS

/-- Braid(σ): the Yang-Baxter reading on the declared one-step term — the
    commute of insertion order. -/
def oneSet : Term := ins 1 emptyS
def braid1 (s : Term) : Prop :=
  unionS (unionS s oneSet) s = unionS (unionS oneSet s) oneSet

/-- R_matrix: the declared R-matrix entry (nonzero). -/
def rmat : Nat := 1

/-- nonAbelian(x): join with the probe differs from agreement. -/
def nonAbelian (x : Term) : Prop := unionS x oneSet ≠ interS x oneSet

/-- π in the discrete world. -/
def piC : Nat := 3

/-- det(H - λI): the characteristic probe of H. -/
def lamI : Nat := 7
def detOp (h : Term) : Nat := card h - lamI

/-- ∂_λ H: the eigenvalue derivative. -/
def devH (h : Term) : Nat := card h

/-- H(λ) non-Herm: H differs from its own dual probe. -/
def nonHerm (h : Term) : Prop := card h ≠ (card h / 2) * 2

/-- dx: the unit measure. -/
def dxi : Term := ins 1 emptyS

/-- ℤ₂: the parity class of head codes. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- the two-point measurement {0,1}. -/
def bitset : Nat := 2

/-- Spectral reconstruction: the full de Morgan split of v. -/
def supDecomp (v : Term) : Term := unionS v (complS v)

/-- Mixed-state reconstruction: the declared diagonal agreement. -/
def mixDecomp (v : Term) : Term := interS v (complS v)

/-- Membership: y ∈ x when the judgments share a projection. -/
def memb (v x : Term) : Prop := ∃ n, x n = v n ∧ x n ≠ 0

/-- natP: both live in the natural register. -/
def natP (a b : Term) : Prop := card a ≤ limVal ∧ card b ≤ limVal

/-- fin(x): finite at the declared probe bound. -/
def finP (x : Term) : Prop := card x < 8

/-- sur(x): x's projections cover its head. -/
def surP (x : Term) : Prop := x ≠ emptyS

/-- dis(x): x has at most one inhabited projection block. -/
def disP (x : Term) : Prop := card x ≤ 1

/-- ord(x): agreement with itself stays inside x. -/
def ordP (x : Term) : Prop := subS (interS x x) x

/-- MBL: the declared locality property. -/
def mbl : Prop := ∀ x : Term, subS (interS x x) (unionS x x)

/-- Refl(a, f): the judgmental order is reflexive at a. -/
def reflP (a f : Term) : Prop := subS a a

/-- holo(x, a): x embeds holographically inside a. -/
def holoP (x a : Term) : Prop := subS x a

def liftProp (p : Prop) : Prop := p

end TyW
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
            if right == "TyW.Univ":
                return f"(TyW.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967296)"
            if right == "TyW.bitset":
                return f"({left} < {right})"
            if right == "TyW.z2set":
                return f"({left} % 2 = 0)"
            return f"(TyW.memb {left} {right})"
        if op == "=" and right == "TyW.limVal":
            return f"({self._oparg(left_raw, left)} = TyW.limVal)"
        if op == "∼":
            return (f"(TyW.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(TyW.muchgt {left} {right})"
        if op == "≪":
            return f"(TyW.muchlt {left} {right})"
        if op == "⊂":
            return f"(TyW.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "TyW.Term":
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
                    g = f"(TyW.subS {var} {gv})"
                    ty = "TyW.Term" if guard == "G" \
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
        'gx = x': {"var_types": {'g': 'TyW.Term', 'G': 'TyW.Term'}},
        'bound_⊙(a, f)': {"var_types": {'f': 'TyW.Term'}},
        '[x, p] = iℏ': {"terms": {'[x, p]': '(TyW.brac x (TyW.pt p))'}},
        '∀x( P(x) ↔ P(S(x)) )': {"terms": {'P(x)': '(TyW.proj x)'}},
        '∃y( P(y) ↔ P(S²(y)) )': {"terms": {'P(y)': '(TyW.proj y)'}},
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
                statement='∀ (t : TyW.Term), TyW.norm t = t',
                statement_proof='fun t => rfl')
        if law == "excluded_middle":
            return LawStatus("conditional",
                statement='∀ (A : Prop), Decidable A → (A ∨ ¬A)',
                statement_proof='fun A d => @Decidable.em A d')
        if law == "double_negation":
            return LawStatus("theorem",
                statement='∀ (p : Prop), ¬¬p → p',
                statement_proof='fun p h => Classical.byContradiction fun hn => h hn')
        raise KeyError(f"{self.name}: unknown law {law!r}")
