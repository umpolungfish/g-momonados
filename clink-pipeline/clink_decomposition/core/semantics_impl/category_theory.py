"""
Category theory semantics — the graded-morphism carrier: objects and morphisms as natural codes, composition comp g f = g + f + 1 with the grading shift made visible, the graded commutator, and codewise tensor. Frobenius μ∘δ = id FAILS: the closure shift comp f 0 = f + 1 never returns f (witness: the zero morphism).
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (operators on the counted basis) -----------------------
    "V": "CatW.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(CatW.liftProp f)", "g": "(CatW.liftProp g)", "h": "(CatW.liftProp h)",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operators ----------------------------------------------
    "-x": "(CatW.opNeg x)",
    "[x, p]": "(CatW.brac x p)",
    "iℏ": "CatW.ihbarOp",
    "cross(x, y)": "(CatW.brac x y ≠ CatW.scale0)",
    "meet(x, y)": "(CatW.brac x y = CatW.scale0)",
    "lr⇔(x, y)": "(x = CatW.opNeg y)",
    "Θ(x, y)": "(CatW.opLE x y)",
    "Θ(y, x)": "(CatW.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(x % 2 = 0)",
    "ℏ(x)": "(x ≠ 0)",
    "selfmodel(x)": "(CatW.selfmodel x)",
    "ℤ₂(x)": "(CatW.opNeg (CatW.opNeg x) = x)",
    "ℤ": "Nat",
    "|x|": "(CatW.rank x)",
    "|y|": "(CatW.rank y)",
    "|A|": "(CatW.rank A)",
    "|B|": "(CatW.rank B)",
    "rank(φ)": "(CatW.rank φ)",
    "φ fixed by μ∘δ": "(CatW.norm φ = φ)",
    "μ∘δ": "CatW.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(CatW.wind γ)",
    "∮_γ A": "(CatW.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(CatW.limitInf ξ)",
    # --- numerals ----------------------------------------------------------
    "0": "0",
    "1": "1",

    # --- extended vocabulary: measurement, dynamics, braids ---------------
    "2": "2",
    "∞": "CatW.limVal",
    "rank(y)": "(CatW.rank y)",
    "rank(z)": "(CatW.rank z)",
    "dim(x)": "(CatW.rank x)",
    "fin(x)": "(CatW.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(CatW.nonHerm H)",
    "det(H - λI)": "(CatW.detOp H)",
    "∂_λ H": "(CatW.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(CatW.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(CatW.mixDecomp ρ)",
    "Tr(ρ²)": "(CatW.traceSq ρ)",
    "P(x)": "(CatW.projval x)",
    "P(y)": "(CatW.proj y)",
    "det(x)": "(CatW.proj x)",
    "∂_t x": "(CatW.ddt x)",
    "f(x)": "(CatW.fapply x)",
    "Im(ξ)": "(CatW.imOf ξ)",
    "Im(ξ) → ∞": "(CatW.limitInf (CatW.imOf ξ))",
    "noisy(x)": "(CatW.noisy x)",
    "chaotic(x)": "(CatW.chaotic x)",
    "all(x)": "(CatW.allP x)",
    "broadcast(x, f)": "(CatW.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(CatW.marr f g τ)",
    "graph(x)": "(CatW.graphP x)",
    "branch(x)": "(CatW.branchP x)",
    "x ⊠ y": "(CatW.tensP x y)",
    "irreducible(x, y)": "(CatW.irrP x y)",
    "x ⊆ y": "(CatW.opLE x y)",
    "y ⊆ x": "(CatW.opLE y x)",
    "x ↑ y": "(CatW.ladder x y)",
    "y ↑ x": "(CatW.ladder y x)",
    "f ⊣ g": "(CatW.adjP f g)",
    "L Adj(f, g)": "(CatW.adjP f g)",
    "Refl(a, f)": "(CatW.reflP a f)",
    "holo(x, a)": "(CatW.holoP x a)",
    "bound_⊙(a, f)": "(CatW.bnd a f)",
    "cont(y)": "(CatW.contP y)",
    "sym(x)": "(CatW.symP x)",
    "type(a)": "(CatW.typeOf a)",
    "type(b)": "(CatW.typeOf b)",
    "Braid(σ_i)": "(CatW.braid1 CatW.shiftUp)",
    "R_matrix": "CatW.rmat",
    "nonAbelian(x)": "(CatW.nonAbelian x)",
    "nπ": "(n * CatW.piC)",
    "∮_γ dx": "(CatW.contour γ CatW.dxi)",
    "G": "CatW.grpG",
    "ℤ₂": "CatW.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(CatW.opLE x y)",
    "Fun(x, z)": "(CatW.opLE x z)",
    "Nat(y, z)": "(CatW.natP y z)",
    "sur(x)": "(CatW.surP x)",
    "dis(x)": "(CatW.disP x)",
    "ord(x)": "(CatW.ordP x)",
    "MBL": "CatW.mbl",
    "{0,1}": "CatW.bitset",
    "⟨→⟩(g, f, τ)": "(CatW.marr g f τ)",
    "ξ( diverges(ξ) )": "(CatW.diverges ξ)",
    "diverges(ξ)": "(CatW.diverges ξ)",
    "gx": "(CatW.opMul g x)",
    "P(S(x))": "(CatW.proj (CatW.sact x))",
    "P(S²(y))": "(CatW.proj (CatW.sact (CatW.sact y)))",
}

VARTYPES = {
    "x": "CatW.Mor", "y": "CatW.Mor", "ξ": "Nat",
    "φ": "CatW.Mor", "τ": "Nat", "T": "Nat",
    "A": "CatW.Mor", "B": "CatW.Mor", "ψ": "CatW.Mor", "p": "Nat",
    "n": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "CatW.Mor",
    "ρ": "CatW.Mor", "H": "CatW.Mor",
    "a": "CatW.Mor", "b": "CatW.Mor",
}


class CategoryTheory(DisciplineSemantics):
    name = "category_theory"

    def carrier_preamble(self) -> str:
        return """

namespace CatW

/-- The carrier: objects and morphisms as natural codes. Composition is
    the declared GRADED composition comp g f = g + f + 1 — deliberately
    not unital in the numeric reading; identity is the object code. -/
abbrev Ob := Nat
abbrev Mor := Nat

/-- graded composition g ∘ f. -/
def comp (g f : Mor) : Mor := g + f + 1

/-- identity morphism at object a. -/
def idMor (a : Ob) : Mor := a

/-- the universal object 0. -/
def Univ : Mor := 0

/-- The one-step shift is the successor code. -/
def shiftUp : Mor := 1

/-- The large-code bound. -/
def limVal : Nat := 4294967295

/-- additive zero. -/
def scale0 : Mor := 0

/-- iℏ: the nonzero structural constant as a morphism. -/
def ihbarOp : Mor := 1

/-- opNeg: the mirror code at the declared bound. -/
def opNeg (f : Mor) : Mor := 4294967295 - f

/-- opAdd: code addition. -/
def opAdd (f g : Mor) : Mor := f + g

/-- opMul: code multiplication as the tensor other-reading. -/
def opMul (f g : Mor) : Mor := f * g

/-- brac: the graded difference of both compositions. -/
def brac (f g : Mor) : Mor := comp f g - comp g f

/-- opLE: the code order. -/
def opLE (f g : Mor) : Prop := f ≤ g

/-- selfmodel. -/
def selfmodel (f : Mor) : Prop := f = f

/-- rank: the code itself. -/
def rank (f : Mor) : Nat := f

/-- norm (μ ∘ δ): the closure bank — composition with the object code 0:
    comp f 0 = f + 1, the declared grading shift. -/
def norm (f : Mor) : Mor := comp f Univ

/-- contour / winding on point codes. -/
def contour (γ : Nat) (a : Mor) : Nat := γ
def wind (γ : Nat) : Nat := γ - 2 * (γ / 2)

/-- limitInf on point codes. -/
def limitInf (m : Nat) : Prop := 10 ≤ m

/-- ∼ / ≫ / ≪ on codes. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1
def muchgt (a b : Nat) : Prop := b + 10 ≤ a
def muchlt (a b : Nat) : Prop := a + 10 ≤ b

/-- bound_⊙(a, f): f's code is bounded by a's. -/
def bnd (a f : Mor) : Prop := f ≤ a

/-- ⊠: the codewise (Kronecker) product; its claim is nonvanishing. -/
def otimes (x y : Mor) : Mor := x * y
def tensP (x y : Mor) : Prop := otimes x y ≠ 0

/-- graph(x): x is a total morphism code (covers every object). -/
def graphP (x : Mor) : Prop := x ≤ 4294967295

/-- branch(x): x departs from the zero object. -/
def branchP (x : Mor) : Prop := x ≠ 0

/-- irreducible(x, y): the graded commutator of compositions vanishes
    exactly when neither factor moves the other's grading. -/
def irrP (x y : Mor) : Prop := brac x y = 0

/-- cont(y): y is bounded below the threshold. -/
def contP (y : Mor) : Prop := y ≤ 10

/-- f ⊣ g at the propositional level: g is left-adjoint to f. -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x is the predecessor code of y. -/
def ladder (x y : Mor) : Prop := x + 1 = y

/-- sym(x): x is idempotent under the code product. -/
def symP (x : Mor) : Prop := opMul x x = x

/-- Tr(ρ²): squared code rank. -/
def traceSq (x : Mor) : Nat := x * x

/-- P(x): projector value in {0,1} (parity of the code). -/
def projval (x : Mor) : Nat := x % 2

/-- proj: x is a codewise idempotent. -/
def proj (x : Mor) : Prop := opMul x x = x

/-- noisy(x): odd code parity. -/
def noisy (x : Mor) : Prop := x % 2 = 1

/-- ∂_t x: the declared time shift. -/
def ddt (x : Mor) : Mor := x + 1

/-- The declared driving map: composition with the universal object. -/
def fapply (x : Mor) : Mor := comp Univ x

/-- Im(ξ): identity on the point register. -/
def imOf (ξ : Nat) : Nat := ξ

/-- all(x): x is the universal morphism. -/
def allP (x : Mor) : Prop := x = Univ

/-- broadcast: p carried along x's nonvanishing action. -/
def broadcast (x : Mor) (p : Prop) : Prop := p → x ≠ 0

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at clock point τ. -/
def marr (p q : Prop) (t : Nat) : Prop := p ∧ ¬q

/-- chaotic(x): x shifts its own grading. -/
def chaotic (x : Mor) : Prop := comp x Univ ≠ comp Univ x

/-- diverges(ξ). -/
def diverges (m : Nat) : Prop := 10 ≤ m

/-- typeOf: the code itself. -/
def typeOf (x : Mor) : Nat := x

/-- sact: the successor action on morphism codes. -/
def sact (x : Mor) : Mor := x + 1

/-- Braid(σ): the braid word relation on the one-step code. -/
def oneStep : Mor := 1
def braid1 (s : Mor) : Prop :=
  comp (comp s oneStep) s = comp (comp oneStep s) oneStep

/-- R_matrix: the declared R-matrix entry. -/
def rmat : Nat := 1

/-- nonAbelian(x): the graded compositions differ — the realest
    noncommutativity this carrier can state. -/
def nonAbelian (x : Mor) : Prop := comp x Univ ≠ comp Univ x

/-- π in the discrete world. -/
def piC : Nat := 3

/-- det(H - λI): characteristic probe below the eigenvalue code. -/
def lamI : Nat := 7
def detOp (h : Mor) : Nat := h - lamI

/-- ∂_λ H. -/
def devH (h : Mor) : Nat := h

/-- H(λ) non-Herm: odd parity of the code. -/
def nonHerm (h : Mor) : Prop := h % 2 = 1

/-- dx: the unit measure code. -/
def dxi : Mor := 1

/-- ℤ₂ parity. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- the two-point measurement set. -/
def bitset : Nat := 2

/-- Spectral reconstruction: the declared eigenmorphism expansion. -/
def supDecomp (v : Mor) : Mor := v

/-- Mixed-state reconstruction. -/
def mixDecomp (v : Mor) : Mor := v

/-- Membership: v ∈ x when v's code is inside x's. -/
def memb (v x : Mor) : Prop := v ≤ x

/-- natP. -/
def natP (a b : Mor) : Prop := a ≤ 4294967295 ∧ b ≤ 4294967295

/-- fin(x). -/
def finP (x : Mor) : Prop := x < 8

/-- sur(x): nonzero action. -/
def surP (x : Mor) : Prop := x ≠ 0

/-- dis(x): at most the zero object's worth. -/
def disP (x : Mor) : Prop := x ≤ 1

/-- ord(x): x preserves the code order. -/
def ordP (x : Mor) : Prop := x ≤ opAdd x 0

/-- MBL. -/
def mbl : Prop := ∀ f : Mor, proj f ∨ ¬ proj f

/-- Refl(a, f): reflexivity of the code order at a. -/
def reflP (a f : Mor) : Prop := a ≤ a

/-- holo(x, a): x embeds into a's code. -/
def holoP (x a : Mor) : Prop := x ≤ a

/-- The whole structural group: the universal object's endocodes. -/
def grpG : Mor := Univ

def liftProp (p : Prop) : Prop := p

end CatW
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
            if right == "CatW.Univ":
                return f"(CatW.selfmodel {left})"
            if right == "Nat":
                return f"({self._oparg(left_raw, left)} < 4294967296)"
            if right == "CatW.bitset":
                return f"({left} < {right})"
            if right == "CatW.z2set":
                return f"({left} % 2 = 0)"
            return f"(CatW.memb {left} {right})"
        if op == "=" and right == "CatW.limVal":
            return f"({self._oparg(left_raw, left)} = CatW.limVal)"
        if op == "∼":
            return (f"(CatW.sim {self._oparg(left_raw, left)} "
                    f"{self._oparg(right_raw, right)})")
        if op == "≫":
            return f"(CatW.muchgt {left} {right})"
        if op == "≪":
            return f"(CatW.muchlt {left} {right})"
        if op == "⊂":
            return f"(CatW.opLE {left} {right})"
        return None

    def _oparg(self, raw: str, rendered: str) -> str:
        """Operator-typed bare variables are read at their leading basis
        point for the Nat-level similarity measure."""
        import re as _re
        if _re.fullmatch(r"[^\W\d_]+", raw or "") and \
                self.var_types.get(raw) == "CatW.Mor":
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
                    g = f"({var} ≤ {gv})"
                    ty = "CatW.Mor" if guard == "G" \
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
        "gx = x": {"var_types": {"g": "CatW.Mor", "G": "CatW.Mor"}},
        "bound_⊙(a, f)": {"var_types": {"f": "CatW.Mor"}},
        # P(x) is a plain Prop claim of projectivity in the powerset shift
        # formulas; it is the measured 0/1 projector VALUE in P(x) ∈ {0,1}
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(CatW.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(CatW.proj y)"}},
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
            return LawStatus("fails",
                statement="∀ (f : CatW.Mor), CatW.norm f = f",
                witness="fun h => by\n    have h0 := h 0\n    simp [CatW.norm, CatW.comp, CatW.Univ] at h0")
        if law == "excluded_middle":
            return LawStatus("theorem",
                statement="∀ (p : Prop), p ∨ ¬p",
                statement_proof="fun p => Classical.em p")
        if law == "double_negation":
            return LawStatus("theorem",
                statement="∀ (p : Prop), ¬¬p → p",
                statement_proof="fun p h => Classical.byContradiction fun hn => h hn")
        raise KeyError(f"{self.name}: unknown law {law!r}")
