"""
Mathematical logic semantics — the FORMULA carrier: propositions as their own domain, connectives as the Boolean structure, par (de Morgan disjunction) as the multiplicative tensor, and the glut readings (chaotic = p ∧ ¬p) kept as declared forms. Frobenius μ∘δ = id HOLDS by or-idempotence; excluded middle is CONDITIONAL on decidability.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "LogicW.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(LogicW.liftProp f)", "g": "(LogicW.liftProp g)", "h": "(LogicW.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(LogicW.opNeg x)",
    "[x, p]": "(LogicW.brac x p)",
    "iℏ": "LogicW.ihbarOp",
    "cross(x, y)": "(LogicW.brac x y ≠ LogicW.scale0)",
    "meet(x, y)": "(LogicW.brac x y = LogicW.scale0)",
    "lr⇔(x, y)": "(x = LogicW.opNeg y)",
    "Θ(x, y)": "(LogicW.opLE x y)",
    "Θ(y, x)": "(LogicW.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(LogicW.dimF x = 1)",
    "ℏ(x)": "(x ≠ LogicW.emptyF)",
    "selfmodel(x)": "(LogicW.selfmodel x)",
    "ℤ₂(x)": "(LogicW.opNeg (LogicW.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(LogicW.rank x)",
    "|y|": "(LogicW.rank y)",
    "|A|": "(LogicW.rank A)",
    "|B|": "(LogicW.rank B)",
    "rank(φ)": "(LogicW.rank φ)",
    "φ fixed by μ∘δ": "(LogicW.norm φ = φ)",
    "μ∘δ": "LogicW.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(LogicW.wind γ)",
    "∮_γ A": "(LogicW.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(LogicW.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "LogicW.limVal",
    "rank(y)": "(LogicW.rank y)",
    "rank(z)": "(LogicW.rank z)",
    "dim(x)": "(LogicW.rank x)",
    "fin(x)": "(LogicW.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(LogicW.nonHerm H)",
    "det(H - λI)": "(LogicW.detOp H)",
    "∂_λ H": "(LogicW.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(LogicW.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(LogicW.mixDecomp ρ)",
    "Tr(ρ²)": "(LogicW.traceSq ρ)",
    "P(x)": "(LogicW.projval x)",
    "P(y)": "(LogicW.proj y)",
    "det(x)": "(LogicW.proj x)",
    "∂_t x": "(LogicW.ddt x)",
    "f(x)": "(LogicW.fapply x)",
    "Im(ξ)": "(LogicW.imOf ξ)",
    "Im(ξ) → ∞": "(LogicW.limitInf (LogicW.imOf ξ))",
    "noisy(x)": "(LogicW.noisy x)",
    "chaotic(x)": "(LogicW.chaotic x)",
    "all(x)": "(LogicW.allP x)",
    "broadcast(x, f)": "(LogicW.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(LogicW.marr f g τ)",
    "graph(x)": "(LogicW.graphP x)",
    "branch(x)": "(LogicW.branchP x)",
    "x ⊠ y": "(LogicW.tensP x y)",
    "irreducible(x, y)": "(LogicW.irrP x y)",
    "x ⊆ y": "(LogicW.opLE x y)",
    "y ⊆ x": "(LogicW.opLE y x)",
    "x ↑ y": "(LogicW.ladder x y)",
    "y ↑ x": "(LogicW.ladder y x)",
    "f ⊣ g": "(LogicW.adjP f g)",
    "L Adj(f, g)": "(LogicW.adjP f g)",
    "Refl(a, f)": "(LogicW.reflP a f)",
    "holo(x, a)": "(LogicW.holoP x a)",
    "bound_⊙(a, f)": "(LogicW.bnd a f)",
    "cont(y)": "(LogicW.contP y)",
    "sym(x)": "(LogicW.symP x)",
    "type(a)": "(LogicW.typeOf a)",
    "type(b)": "(LogicW.typeOf b)",
    "Braid(σ_i)": "(LogicW.braid1 LogicW.shiftUp)",
    "R_matrix": "LogicW.rmat",
    "nonAbelian(x)": "(LogicW.nonAbelian x)",
    "nπ": "(n * LogicW.piC)",
    "∮_γ dx": "(LogicW.contour γ LogicW.dxi)",
    "G": "LogicW.grpG",
    "ℤ₂": "LogicW.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(LogicW.opLE x y)",
    "Fun(x, z)": "(LogicW.opLE x z)",
    "Nat(y, z)": "(LogicW.natP y z)",
    "sur(x)": "(LogicW.surP x)",
    "dis(x)": "(LogicW.disP x)",
    "ord(x)": "(LogicW.ordP x)",
    "MBL": "LogicW.mbl",
    "{0,1}": "LogicW.bitset",
    "⟨→⟩(g, f, τ)": "(LogicW.marr g f τ)",
    "ξ( diverges(ξ) )": "(LogicW.diverges ξ)",
    "diverges(ξ)": "(LogicW.diverges ξ)",
    "gx": "(LogicW.opMul g x)",
    "P(S(x))": "(LogicW.proj (LogicW.sact x))",
    "P(S²(y))": "(LogicW.proj (LogicW.sact (LogicW.sact y)))",
}

VARTYPES = {
    "x": "LogicW.Form", "y": "LogicW.Form", "ξ": "Nat",
    "φ": "LogicW.Form", "τ": "Nat", "T": "Nat",
    "A": "LogicW.Form", "B": "LogicW.Form", "ψ": "LogicW.Form", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "LogicW.Form",
    "ρ": "LogicW.Form", "H": "LogicW.Form",
    "a": "LogicW.Form", "b": "LogicW.Form",
}


class MathematicalLogic(DisciplineSemantics):
    name = "mathematical_logic"

    def carrier_preamble(self) -> str:
        return """

namespace LogicW

/-- The carrier: propositions themselves, under the classical connective
    structure with paraconsistent glut readings kept available. -/
abbrev Form := Prop

/-- dim(p): the measured truth dimension 0/1. -/
noncomputable def dimF (p : Prop) : Nat :=
  if @decide p (Classical.propDecidable p) then 1 else 0

/-- The universal true formula. -/
def univF : Form := True
abbrev Univ := univF

/-- The one-step shift: double negation as the successor reading. -/
def shiftUp : Form := ¬¬True

/-- The large-cardinality bound. -/
def limVal : Nat := 4294967295

/-- The empty (false) formula. -/
def emptyF : Form := False

/-- Union: disjunction. -/
def unionF (a b : Form) : Form := a ∨ b

/-- Intersection: conjunction. -/
def interF (a b : Form) : Form := a ∧ b

/-- Complement: negation. -/
def complF (a : Form) : Form := ¬ a

/-- Implication as the subset order. -/
def subF (a b : Form) : Prop := a → b

/-- iℏ: the nonzero structural constant as a true formula. -/
def ihbarOp : Form := True

/-- scale0: the false formula. -/
def scale0 : Form := False

/-- opNeg: negation. -/
def opNeg (a : Form) : Form := ¬ a

/-- opAdd: disjunction as the additive structure. -/
def opAdd (a b : Form) : Form := a ∨ b

/-- opMul: conjunction as the multiplicative structure. -/
def opMul (a b : Form) : Form := a ∧ b

/-- brac: the paraconsistent conjunction p ∧ ¬q. -/
def brac (a b : Form) : Form := a ∧ ¬ b

/-- pt(p): the p-fold point formula (p-position marker). -/
def pt : Nat → Form := fun p => if p = 0 then False else ∀ (n : Nat), n < p → True

/-- opLE: implication order. -/
def opLE (a b : Form) : Prop := a → b

/-- selfmodel: a formula carries its own model. -/
def selfmodel (a : Form) : Prop := a = a

/-- rank: the truth dimension of a formula. -/
noncomputable def rank (a : Form) : Nat := dimF a

/-- norm (μ ∘ δ): the closure bank — idempotent disjunction with the carry. -/
def norm (a : Form) : Form := a ∨ a

/-- contour / winding on point stamps. -/
def contour (γ : Nat) (a : Form) : Nat := γ
def wind (γ : Nat) : Nat := γ - 2 * (γ / 2)

/-- limitInf on point stamps. -/
def limitInf (m : Nat) : Prop := 10 ≤ m

/-- ∼ / ≫ / ≪ on stamps. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1
def muchgt (a b : Nat) : Prop := b + 10 ≤ a
def muchlt (a b : Nat) : Prop := a + 10 ≤ b

/-- bound_⊙(a, f): f entails a (f is inside a's theory). -/
def bnd (a f : Form) : Prop := f → a

/-- ⊠: par — the de Morgan disjunction ¬(¬x ∧ ¬y). -/
def parF (x y : Form) : Form := ¬(¬ x ∧ ¬ y)
def otimes (x y : Form) : Form := parF x y
def tensP (x y : Form) : Prop := ¬(¬ x ∧ ¬ y)

/-- graph(x): x's own proof graph is inhabited iff x is provable. -/
def graphP (x : Form) : Prop := x

/-- branch(x): x has a genuine alternative branch. -/
def branchP (x : Form) : Prop := ¬(x → False)

/-- irreducible(x, y): x ∧ ¬y is consistent (no reduction). -/
def irrP (x y : Form) : Prop := ¬(interF x y = univF)

/-- cont(y): y is bounded — decidable. -/
def contP (y : Form) : Prop := y ∨ ¬ y

/-- f ⊣ g: propositional adjunction (g → f). -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x implies ¬y (a raising to the complement). -/
def ladder (x y : Form) : Prop := x → ¬ y

/-- sym(x): x commutes with its own negation (involution reading). -/
def symP (x : Form) : Prop := complF (complF x) = x

/-- Tr(ρ²): squared truth dimension. -/
noncomputable def traceSq (x : Form) : Nat := dimF x * dimF x

/-- P(x): projector value in {0,1} — the truth dimension itself. -/
noncomputable def projval (x : Form) : Nat := dimF x

/-- proj: x is a fixed point of double negation. -/
def proj (x : Form) : Prop := complF (complF x) = x

/-- noisy(x): x is undecided (glut gap). -/
def noisy (x : Form) : Prop := ¬(x ∨ ¬ x)

/-- ∂_t x: negation (the next dialectical stage). -/
def ddt (x : Form) : Form := ¬ x

/-- The declared driving map: x itself. -/
def fapply (x : Form) : Form := x

/-- Im(ξ): identity on the stamp register. -/
def imOf (ξ : Nat) : Nat := ξ

/-- all(x): x is decided. -/
def allP (x : Form) : Prop := x ∨ ¬ x

/-- broadcast: p carried into x's theory. -/
def broadcast (x : Form) (p : Prop) : Prop := p → x

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at stamp τ. -/
def marr (p q : Prop) (t : Nat) : Prop := p ∧ ¬q

/-- chaotic(x): the glut — x together with its own negation. -/
def chaotic (x : Form) : Prop := x ∧ ¬ x

/-- diverges(ξ). -/
def diverges (m : Nat) : Prop := 10 ≤ m

/-- typeOf: the truth dimension. -/
noncomputable def typeOf (x : Form) : Nat := dimF x

/-- sact: the classical completion of x. -/
def sact (x : Form) : Form := x ∨ ¬ x

/-- Braid(σ): the par-associativity word on the true formula. -/
def oneF : Form := True
def braid1 (s : Form) : Prop :=
  parF (parF s oneF) s ↔ parF (parF oneF s) oneF

/-- R_matrix: the declared R-matrix entry. -/
def rmat : Nat := 1

/-- nonAbelian(x): x does not commute with its own gluing. -/
def nonAbelian (x : Form) : Prop := ¬(interF x univF = interF univF x)

/-- π in the discrete world. -/
def piC : Nat := 3

/-- det(H - λI): characteristic value from the truth dimension. -/
def lamI : Nat := 7
noncomputable def detOp (h : Form) : Nat := dimF h - lamI

/-- ∂_λ H. -/
noncomputable def devH (h : Form) : Nat := dimF h

/-- H(λ) non-Herm: the truth dimension is odd. -/
def nonHerm (h : Form) : Prop := dimF h % 2 = 1

/-- dx: the unit measure formula. -/
def dxi : Form := True

/-- ℤ₂ parity. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- the two-point measurement set. -/
def bitset : Nat := 2

/-- Spectral reconstruction: x alongside its complement (full split). -/
def supDecomp (v : Form) : Form := unionF v (complF v)

/-- Mixed-state reconstruction: the glut core x ∧ ¬x. -/
def mixDecomp (v : Form) : Form := interF v (complF v)

/-- Membership: v ∈ x when v together with x is consistent. -/
def memb (v x : Form) : Prop := interF v x ≠ emptyF

/-- natP. -/
def natP (a b : Form) : Prop := dimF a ≤ 4294967295 ∧ dimF b ≤ 4294967295

/-- fin(x): decidable. -/
def finP (x : Form) : Prop := x ∨ ¬ x

/-- sur(x): x is inhabited. -/
def surP (x : Form) : Prop := x

/-- dis(x): x is at most single-truth. -/
def disP (x : Form) : Prop := dimF x ≤ 1

/-- ord(x): x is its own order fixed point. -/
def ordP (x : Form) : Prop := subF (interF x x) x

/-- MBL. -/
def mbl : Prop := ∀ x : Form, x ∨ ¬ x

/-- Refl(a, f): implication reflexivity at a. -/
def reflP (a f : Form) : Prop := a → a

/-- holo(x, a): x embeds into a. -/
def holoP (x a : Form) : Prop := x → a

/-- The whole structural group: the true formula. -/
def grpG : Form := univF

def liftProp (p : Prop) : Prop := p

end LogicW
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
            if right == "LogicW.Univ":
                return f"(LogicW.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967296)"
            if right == "LogicW.bitset":
                return f"({left} < {right})"
            if right == "LogicW.z2set":
                return f"({left} % 2 = 0)"
            return f"(LogicW.memb {left} {right})"
        if op == "=" and right == "LogicW.limVal":
            return f"({self._oparg(left_raw, left)} = LogicW.limVal)"
        if op == "∼":
            return (f"(LogicW.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(LogicW.muchgt {left} {right})"
        if op == "≪":
            return f"(LogicW.muchlt {left} {right})"
        if op == "⊂":
            return f"(LogicW.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "LogicW.Form":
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
                    g = f"(LogicW.subF {var} {gv})"
                    ty = "LogicW.Form" if guard == "G" \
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
        "[x, p] = i\u210f": {"terms": {"[x, p]": "(LogicW.brac x (LogicW.pt p))", "i\u210f": "LogicW.ihbarOp"}},
        "gx = x": {"var_types": {"g": "LogicW.Form", "G": "LogicW.Form"}},
        "bound_⊙(a, f)": {"var_types": {"f": "LogicW.Form"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(LogicW.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(LogicW.proj y)"}},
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
                statement="∀ (p : LogicW.Form), LogicW.norm p = p",
                statement_proof="fun p => propext ⟨fun h => Or.elim h id id, fun h => Or.inl h⟩")
        if law == "excluded_middle":
            return LawStatus("conditional",
                statement="∀ (p : Prop), Decidable p → (p ∨ ¬p)",
                statement_proof='fun p d => @Decidable.em p d')
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
