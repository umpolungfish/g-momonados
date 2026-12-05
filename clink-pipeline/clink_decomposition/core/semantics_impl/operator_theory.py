"""
Operator theory semantics — pilot discipline language #2.

Carrier: endomorphisms of the integers, `Op = Nat -> Int` (operators on a
counted basis), with pointwise addition `opAdd`, composition `opMul`, the
commutator `brac f g = f∘g - g∘f`, scalar operators `scale c`, the identity
`Univ`, and the additive inverse `opNeg`. Core Lean only.

Reading of "+" is OPERATOR ADDITION. Its laws diverge measurably from the
other pilot languages: addition here is commutative (theorem) but NOT
idempotent (fails, witness: the constant-one operator), and the Frobenius
closure μ∘δ holds by identity (norm is declared as the roundtrip itself).
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "OpTheory.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(OpTheory.liftProp f)", "g": "(OpTheory.liftProp g)", "h": "(OpTheory.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(OpTheory.opNeg x)",
    "[x, p]": "(OpTheory.brac x p)",
    "iℏ": "OpTheory.ihbarOp",
    "cross(x, y)": "(OpTheory.brac x y ≠ OpTheory.scale0)",
    "meet(x, y)": "(OpTheory.brac x y = OpTheory.scale0)",
    "lr⇔(x, y)": "(x = OpTheory.opNeg y)",
    "Θ(x, y)": "(OpTheory.opLE x y)",
    "Θ(y, x)": "(OpTheory.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "((x 0) % 2 = 0)",
    "ℏ(x)": "((x 0) ≠ 0)",
    "selfmodel(x)": "(OpTheory.selfmodel x)",
    "ℤ₂(x)": "(OpTheory.opNeg (OpTheory.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(OpTheory.rank x)",
    "|y|": "(OpTheory.rank y)",
    "|A|": "(OpTheory.rank A)",
    "|B|": "(OpTheory.rank B)",
    "rank(φ)": "(OpTheory.rank φ)",
    "φ fixed by μ∘δ": "(OpTheory.norm φ = φ)",
    "μ∘δ": "OpTheory.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(OpTheory.wind γ)",
    "∮_γ A": "(OpTheory.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(OpTheory.limitInf (ξ 0))",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "OpTheory.limVal",
    "rank(y)": "(OpTheory.rank y)",
    "rank(z)": "(OpTheory.rank z)",
    "dim(x)": "(OpTheory.rank x)",
    "fin(x)": "(OpTheory.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(OpTheory.nonHerm H)",
    "det(H - λI)": "(OpTheory.detOp H)",
    "∂_λ H": "(OpTheory.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(OpTheory.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(OpTheory.mixDecomp ρ)",
    "Tr(ρ²)": "(OpTheory.traceSq ρ)",
    "P(x)": "(OpTheory.projval x)",
    "P(y)": "(OpTheory.proj y)",
    "det(x)": "(OpTheory.proj x)",
    "∂_t x": "(OpTheory.ddt x)",
    "f(x)": "(OpTheory.fapply x)",
    "Im(ξ)": "(OpTheory.imOf ξ)",
    "Im(ξ) → ∞": "(OpTheory.limitInf (OpTheory.imOf ξ))",
    "noisy(x)": "(OpTheory.noisy x)",
    "chaotic(x)": "(OpTheory.chaotic x)",
    "all(x)": "(OpTheory.allP x)",
    "broadcast(x, f)": "(OpTheory.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(OpTheory.marr f g τ)",
    "graph(x)": "(OpTheory.graphP x)",
    "branch(x)": "(OpTheory.branchP x)",
    "x ⊠ y": "(OpTheory.tensP x y)",
    "irreducible(x, y)": "(OpTheory.irrP x y)",
    "x ⊆ y": "(OpTheory.opLE x y)",
    "y ⊆ x": "(OpTheory.opLE y x)",
    "x ↑ y": "(OpTheory.ladder x y)",
    "y ↑ x": "(OpTheory.ladder y x)",
    "f ⊣ g": "(OpTheory.adjP f g)",
    "L Adj(f, g)": "(OpTheory.adjP f g)",
    "Refl(a, f)": "(OpTheory.reflP a f)",
    "holo(x, a)": "(OpTheory.holoP x a)",
    "bound_⊙(a, f)": "(OpTheory.bnd a f)",
    "cont(y)": "(OpTheory.contP y)",
    "sym(x)": "(OpTheory.symP x)",
    "type(a)": "(OpTheory.typeOf a)",
    "type(b)": "(OpTheory.typeOf b)",
    "Braid(σ_i)": "(OpTheory.braid1 OpTheory.shiftUp)",
    "R_matrix": "OpTheory.rmat",
    "nonAbelian(x)": "(OpTheory.nonAbelian x)",
    "nπ": "(n * OpTheory.piC)",
    "∮_γ dx": "(OpTheory.contour γ OpTheory.dxi)",
    "G": "OpTheory.grpG",
    "ℤ₂": "OpTheory.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(OpTheory.opLE x y)",
    "Fun(x, z)": "(OpTheory.opLE x z)",
    "Nat(y, z)": "(OpTheory.natP y z)",
    "sur(x)": "(OpTheory.surP x)",
    "dis(x)": "(OpTheory.disP x)",
    "ord(x)": "(OpTheory.ordP x)",
    "MBL": "OpTheory.mbl",
    "{0,1}": "OpTheory.bitset",
    "⟨→⟩(g, f, τ)": "(OpTheory.marr g f τ)",
    "ξ( diverges(ξ) )": "(OpTheory.diverges ξ)",
    "diverges(ξ)": "(OpTheory.diverges ξ)",
    "gx": "(OpTheory.opMul g x)",
    "P(S(x))": "(OpTheory.proj (OpTheory.sact x))",
    "P(S²(y))": "(OpTheory.proj (OpTheory.sact (OpTheory.sact y)))",
}

VARTYPES = {
    "x": "OpTheory.Op", "y": "OpTheory.Op", "ξ": "OpTheory.Op",
    "φ": "OpTheory.Op", "τ": "OpTheory.Op", "T": "OpTheory.Op",
    "A": "OpTheory.Op", "B": "OpTheory.Op", "ψ": "OpTheory.Op", "p": "OpTheory.Op",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "OpTheory.Op",
    "ρ": "OpTheory.Op", "H": "OpTheory.Op",
    "a": "OpTheory.Op", "b": "OpTheory.Op",
}


class OperatorTheory(DisciplineSemantics):
    name = "operator_theory"

    def carrier_preamble(self) -> str:
        return """
namespace OpTheory

/-- The carrier: endomorphisms of a countable index set. -/
abbrev Op := Nat → Nat

/-- "+" as POINTWISE OPERATOR ADDITION. -/
def opAdd (f g : Op) : Op := fun t => f t + g t

/-- Composition. -/
def opMul (f g : Op) : Op := fun t => f (g t)

/-- The commutator bracket [f, g] = f∘g − g∘f (truncated subtraction). -/
def brac (f g : Op) : Op := fun t => f (g t) - g (f t)

/-- Scalar operator. -/
def scale (c : Nat) : Op := fun _ => c
def scale0 : Op := scale 0

/-- The nonzero structural constant iℏ as a scalar operator. -/
def ihbarOp : Op := scale 1

/-- The identity operator. -/
def Univ : Op := fun t => t

/-- Additive inverse: the mirror operator at the declared complement bound. -/
def opNeg (f : Op) : Op := fun t => 4294967295 - f t

/-- Declared: self-modeling. -/
def selfmodel (f : Op) : Prop := f = f

/-- Declared: the pointwise order. -/
def opLE (f g : Op) : Prop := ∀ t, f t ≤ g t

/-- Declared: the rank of an operator (its action on the 0th basis). -/
def rank (f : Op) : Nat := f 0

/-- Declared closure bank (μ ∘ δ): the roundtrip on the carried operator. -/
def norm (f : Op) : Op := f

/-- Declared: winding and contour measure. -/
def contour (γ : Nat) (a : Op) : Nat := γ
def wind (γ : Nat) : Nat := γ - 2 * (γ / 2)

/-- Declared: "much greater than" on operator ranks. -/
def muchgt (a b : Op) : Prop := (b 0) + 10 ≤ (a 0)

/-- Declared: order-of-magnitude similarity. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- Declared: divergence to the limit at the declared threshold. -/
def limitInf (m : Nat) : Prop := 10 ≤ m

/-- fin(x): finiteness at the declared bound. -/
def finP (f : Op) : Prop := (f 0) < 8

/-- The declared limit value (saturated index). -/
def limVal : Nat := 4294967295

/-- The whole structural group: realized as the identity frame. -/
def grpG : Op := Univ

/-- bound_⊙(a, f): a bounds the action of f pointwise. -/
def bnd (a f : Op) : Prop := ∀ t, f t ≤ a t

/-- ⊠ operationally: the pointwise (Kronecker) product. -/
def otimes (f g : Op) : Op := fun t => f t * g t

/-- x ⊠ y as a claim: the tensor product acts nontrivially. -/
def tensP (x y : Op) : Prop := (otimes x y 0) ≠ 0

/-- graph(x): x's action graph covers the whole basis (surjective). -/
def graphP (f : Op) : Prop := ∀ t, ∃ s, f s = t

/-- branch(x): x's action branches off its first basis value. -/
def branchP (f : Op) : Prop := ∃ t, f t ≠ f 0

/-- irreducible(x, y): their commutator does not vanish. -/
def irrP (x y : Op) : Prop := brac x y ≠ scale0

/-- cont(y): y is continuous at the declared bound (Lipschitz 1). -/
def contP (f : Op) : Prop := (f 1) ≤ (f 0) + 1

/-- f ⊣ g at the propositional level: g is left-adjoint to f. -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x raises y's acting state by one (ladder operator). -/
def ladder (x y : Op) : Prop := (x (y 0)) = (y 0) + 1

/-- sym(x): x is an involution — its square is the identity. -/
def symP (f : Op) : Prop := opMul f f = Univ

/-- Tr(ρ²): the squared trace at the declared basis point. -/
def traceSq (f : Op) : Nat := (f 0) * (f 0)

/-- P(x): projector value of x in {0,1}. -/
def projval (p : Op) : Nat := (p 0) % 2

/-- P(y): y is a projector (idempotent under composition). -/
def proj (p : Op) : Prop := opMul p p = p

/-- noisy(x): x acts differently on the first two basis states. -/
def noisy (f : Op) : Prop := (f 0) ≠ (f 1)

/-- ∂_t x: the forward difference (discrete time derivative). -/
def ddt (f : Op) : Op := fun t => f (t + 1) - f t

/-- The declared driving operator f, applied to x: ∂_t x = f(x). -/
def fapply (x : Op) : Op := opAdd x (scale 1)

/-- Im(ξ): the imaginary part read at the second basis state. -/
def imOf (v : Op) : Nat := v 1

/-- all(x): x acts uniformly across the whole basis. -/
def allP (f : Op) : Prop := ∀ t, f t = f 0

/-- broadcast: f broadcast through x's whole basis support. -/
def broadcast (x : Op) (p : Prop) : Prop := p → ∀ t, (x t) = (x 0)

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at clock τ. -/
def marr (p q : Prop) (t : Op) : Prop := p ∧ ¬q

/-- chaotic(x): sensitivity — x∘x departs from x's action. -/
def chaotic (f : Op) : Prop := (f (f 0)) ≠ (f 0)

/-- diverges(ξ): escape to the declared limit. -/
def diverges (f : Op) : Prop := limitInf (f 0)

/-- typeOf: the measured type index of an operator. -/
def typeOf (f : Op) : Nat := f 0

/-- shiftUp: the standard shift — the braid partner σ_{i+1}. -/
def shiftUp : Op := fun t => t + 1

/-- S: the successor action on an operator (shift composed left). -/
def sact (x : Op) : Op := opMul shiftUp x

/-- Braid(σ): σ satisfies the braid relation with the shift:
    σ ∘ shift ∘ σ = shift ∘ σ ∘ shift. -/
def braid1 (s : Op) : Prop :=
  opMul (opMul s shiftUp) s = opMul (opMul shiftUp s) shiftUp

/-- R_matrix: the declared R-matrix entry (nonzero). -/
def rmat : Nat := 1

/-- nonAbelian(x): x does not commute with the shift. -/
def nonAbelian (f : Op) : Prop := brac f shiftUp ≠ scale0

/-- π in the discrete world: the declared constant. -/
def piC : Nat := 3

/-- Operator subtraction. -/
def opSub (f g : Op) : Op := fun t => f t - g t

/-- λI: the scalar-eigenvalue operator. -/
def lamI : Op := scale 7

/-- det(H - λI): the characteristic value of H. -/
def detOp (h : Op) : Nat := (opSub h lamI) 0

/-- ∂_λ H: the eigenvalue derivative. -/
def devH (h : Op) : Nat := (opSub h lamI) 1

/-- H(λ) non-Herm: asymmetry of the first two matrix entries. -/
def nonHerm (h : Op) : Prop := (h 0) ≠ (h 1)

/-- dx: the integration measure. -/
def dxi : Op := scale 1

/-- ℤ₂: the parity class as a predicate. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- Spectral reconstruction: the declared eigenbasis expansion. -/
def supDecomp (v : Op) : Op := fun t => v t

/-- Mixed-state reconstruction: the declared diagonal ensemble. -/
def mixDecomp (v : Op) : Op := fun t => v t

/-- natP: y and z live in the natural-number register. -/
def natP (a b : Op) : Prop := (a 0) ≤ 4294967295 ∧ (b 0) ≤ 4294967295

/-- sur(x): x's action graph is surjective. -/
def surP (f : Op) : Prop := graphP f

/-- dis(x): x is discrete (locally constant on the first two states). -/
def disP (f : Op) : Prop := (f 0) = (f 1)

/-- ord(x): x is order-preserving (monotone on the basis). -/
def ordP (f : Op) : Prop := ∀ t, (f t) ≤ (f (t + 1))

/-- MBL: the declared many-body-localization property. -/
def mbl : Prop := ∀ f : Op, f (f 0) = f 0

/-- bitset: the two-point measurement set {0,1} as its upper bound. -/
def bitset : Nat := 2

/-- Refl(a, f): the declared order is reflexive at a. -/
def reflP (a f : Op) : Prop := opLE a a

/-- holo(x, a): x embeds holographically below a. -/
def holoP (x a : Op) : Prop := opLE x a

/-- "much less than" on operator ranks. -/
def muchlt (a b : Op) : Prop := (a 0) + 10 ≤ (b 0)

/-- Membership in an operator's support: v ∈ x when x acts
    nontrivially at v's leading basis point. -/
def memb (v x : Op) : Prop := (x (v 0)) ≠ 0

def liftProp (p : Prop) : Prop := p

end OpTheory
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
            if right == "OpTheory.Univ":
                return f"(OpTheory.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967296)"
            if right == "OpTheory.bitset":
                return f"({left} < {right})"
            if right == "OpTheory.z2set":
                return f"({left} % 2 = 0)"
            return f"(OpTheory.memb {left} {right})"
        if op == "=" and right == "OpTheory.limVal":
            return f"({self._oparg(left_raw, left)} = OpTheory.limVal)"
        if op == "∼":
            return (f"(OpTheory.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(OpTheory.muchgt {left} {right})"
        if op == "≪":
            return f"(OpTheory.muchlt {left} {right})"
        if op == "⊂":
            return f"(OpTheory.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                (self.var_types.get(raw) or "").endswith(".Op"):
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
                    g = f"({var} 0) ≤ ({gv} 0)"
                    ty = "OpTheory.Op" if guard == "G" \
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
        "gx = x": {"var_types": {"g": "OpTheory.Op", "G": "OpTheory.Op"}},
        "bound_⊙(a, f)": {"var_types": {"f": "OpTheory.Op"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(OpTheory.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(OpTheory.proj y)"}},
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
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        if law == "frobenius_mu_odelta":
            # the closure bank is the roundtrip itself: the Frobenius law
            # holds by identity in this language (contrast: fails in lattice)
            return LawStatus("theorem",
                statement="∀ (f : OpTheory.Op), OpTheory.norm f = f",
                statement_proof="fun _ => rfl")
        raise KeyError(f"{self.name}: unknown law {law!r}")
