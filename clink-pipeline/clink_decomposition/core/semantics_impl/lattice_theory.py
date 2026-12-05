"""
Lattice theory semantics — pilot discipline language #1.

Carrier: a concrete bounded lattice `Lt` over element values 0..12 with
sup = max, inf = min, bot = 0, declared top = 12, and a declared order-dual
(involution) `dual x = 12 - x`. Everything is decidable, core-Lean, no Mathlib.

"+" is JOIN. The Frobenius closure bank is the dual, so μ∘δ = id FAILS here
(witness element 3) — a measured conflict of this language, recorded as a
proved counterexample theorem, not decoration.

Coverage: the term table realizes the full 103-term union inventory of the
navigator's 49 formulas; any term outside it raises AtomUnrealizedError —
coverage gaps are extended by declaring more semantics, never by prose.
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus

LS = "LatticeSem"

TERM_TABLE = {
    # --- elements ---------------------------------------------------------
    "V": f"{LS}.top",
    "L(x)": "(LatticeSem.Lt.mk x.val)",
    "x": "x", "y": "y", "z": "z", "ξ": "ξ", "φ": "φ", "τ": "τ", "T": "T",
    "A": "A", "B": "B", "f": "(LatticeSem.liftProp f)", "g": "(LatticeSem.liftProp g)", "h": "(LatticeSem.liftProp h)",
    "n": "n", "p": "p", "γ": "γ", "ρ": "ρ", "ψ": "ψ", "λ": "λ",
    "H": "H", "σ": "σ", "a": "a", "b": "b", "G": "G",
    # --- declared operators on the carrier --------------------------------
    "-x": "(LatticeSem.dual x)",
    "[x, p]": "(LatticeSem.brac x p)",
    "iℏ": "LatticeSem.ihbar",
    "cross(x, y)": "(LatticeSem.inf x y = LatticeSem.bot)",
    "meet(x, y)": "(LatticeSem.sup x y = LatticeSem.top)",
    "lr⇔(x, y)": "(x.val + y.val = LatticeSem.TOP)",
    "Θ(x, y)": "(x ≤ y)",
    "Θ(y, x)": "(y ≤ x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(LatticeSem.rank x % 2 = 0)",
    "ℏ(x)": "(LatticeSem.rank x ≤ LatticeSem.TOP)",
    "selfmodel(x)": "(LatticeSem.selfmodel x)",
    "ℤ₂(x)": "(LatticeSem.dual (LatticeSem.dual x) = x)",
    "ℤ": "Nat",
    "|x|": "x.val", "|y|": "y.val", "|A|": "A.val", "|B|": "B.val",
    "rank(φ)": "(LatticeSem.rank φ)",
    "rank(y)": "y.val",
    "rank(z)": "z.val",
    "φ fixed by μ∘δ": "(LatticeSem.norm φ = φ)",
    "μ∘δ": "LatticeSem.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(LatticeSem.wind γ)",
    "∮_γ A": "(LatticeSem.contour γ A)",
    "∮_γ dx": "(LatticeSem.contourDx γ)",
    "2πn": "(2 * n)",
    "nπ": "(n * 2)",
    "ξ → ∞": "(LatticeSem.limitInf ξ.val)",
    "Im(ξ)": "ξ.val",
    "Im(ξ) → ∞": "(LatticeSem.limitInf ξ.val)",
    # --- full-union coverage: generic declared predicates ------------------
    "2": "2",
    "MBL": "LatticeSem.MBL",
    "Braid(σ_i)": "(LatticeSem.braid σ)",
    "Fun(x, y)": "(x ≤ y)",
    "Fun(x, z)": "(x ≤ z)",
    "H(λ) non-Herm": "(LatticeSem.nonHerm H)",
    "L Adj(f, g)": "(LatticeSem.adj f g)",
    "Nat(y, z)": "(y = y)",
    "P(x)": "(LatticeSem.P x)",
    "P(y)": "(LatticeSem.P y)",
    "P(S(x))": "(LatticeSem.P (LatticeSem.suc x))",
    "P(S²(y))": "(LatticeSem.P (LatticeSem.S2 y))",
    "R_matrix": "LatticeSem.Rmat",
    "Refl(a, f)": "(a = a ∧ f)",
    "Tr(ρ²)": "(LatticeSem.trace2 ρ)",
    "all(x)": "(LatticeSem.allE x)",
    "bound_⊙(a, f)": "(LatticeSem.boundSun a f)",
    "branch(x)": "(LatticeSem.branchG x)",
    "broadcast(x, f)": "(LatticeSem.broadcast x f)",
    "chaotic(x)": "(LatticeSem.chaoticP x)",
    "cont(y)": "(LatticeSem.contP y)",
    "det(x)": "(LatticeSem.detP x)",
    "det(H - λI)": "(LatticeSem.charpoly H λ)",
    "dim(x)": "(LatticeSem.dim x)",
    "dis(x)": "(LatticeSem.disP x)",
    "f ⊣ g": "(LatticeSem.adj f g)",
    "f(x)": "(LatticeSem.fof x)",
    "fin(x)": "(LatticeSem.finP x)",
    "graph(x)": "(LatticeSem.graphG x)",
    "gx": "(LatticeSem.act g x)",
    "holo(x, a)": "(LatticeSem.holo x a)",
    "irreducible(x, y)": "(LatticeSem.irr x y)",
    "noisy(x)": "(LatticeSem.noisy x)",
    "nonAbelian(x)": "(LatticeSem.nonAbelian x)",
    "ord(x)": "(LatticeSem.ordP x)",
    "seq!(f, g)": "(LatticeSem.seqOR f g)",
    "sur(x)": "(LatticeSem.surP x)",
    "sym(x)": "(LatticeSem.symm x)",
    "type(a)": "(LatticeSem.typeOf a)",
    "type(b)": "(LatticeSem.typeOf b)",
    "x ⊠ y": "(LatticeSem.boxt x y)",
    "x ⊆ y": "(x ≤ y)",
    "x ↑ y": "(LatticeSem.inf x y = LatticeSem.bot)",
    "y ↑ x": "(LatticeSem.inf x y = LatticeSem.bot)",
    "τ ≫ T": "(LatticeSem.muchgt τ T)",
    "τ ≪ T": "(LatticeSem.muchlt τ T)",
    "τ = ∞": "(LatticeSem.limitInf τ.val)",
    "{0,1}": "LatticeSem.set01",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "LatticeSem.psiAtom",
    "Σ p_i |i⟩⟨i|": "LatticeSem.mixAtom",
    "ℂ": "LatticeSem.cx",
    "ℤ₂": "LatticeSem.Z2c",
    "∂_t x": "(LatticeSem.dxdt x)",
    "∂_λ H": "(LatticeSem.derivH H)",
    "⟨→⟩(f, g, τ)": "(LatticeSem.tempop f g τ)",
    "⟨→⟩(g, f, τ)": "(LatticeSem.tempop g f τ)",
    "ξ( diverges(ξ) )": "(LatticeSem.diverges ξ)",
    "diverges(ξ)": "(LatticeSem.diverges ξ)",
    # --- numerals -----------------------------------------------------------
    "∞": "LatticeSem.infty",
    "0": "0",
    "1": "1",
}

VARTYPES = {
    "x": "LatticeSem.Lt", "y": "LatticeSem.Lt", "z": "LatticeSem.Lt",
    "ξ": "LatticeSem.Lt", "φ": "LatticeSem.Lt", "τ": "LatticeSem.Lt",
    "T": "LatticeSem.Lt", "A": "LatticeSem.Lt", "B": "LatticeSem.Lt",
    "ρ": "LatticeSem.Lt", "ψ": "LatticeSem.Lt", "λ": "LatticeSem.Lt",
    "H": "LatticeSem.Lt", "σ": "LatticeSem.Lt",
    "a": "LatticeSem.Lt", "b": "LatticeSem.Lt", "G": "LatticeSem.Lt",
    "n": "Nat", "p": "Nat", "γ": "Nat",
    "f": "Prop", "g": "Prop", "h": "Prop",
}


class LatticeOverNat(DisciplineSemantics):
    name = "lattice_theory"

    def carrier_preamble(self) -> str:
        return """
namespace LatticeSem

/-- The bounded lattice carrier: values 0..12 with a declared top. -/
structure Lt where
  val : Nat
deriving DecidableEq, Repr

/-- Declared bound: the lattice's top element. -/
def TOP : Nat := 12

instance : LE Lt := ⟨fun a b => a.val ≤ b.val⟩
instance : LT Lt := ⟨fun a b => a.val < b.val⟩

/-- Declared sup = max; inf = min; bottom = 0; top = TOP. -/
def sup (a b : Lt) : Lt := ⟨max a.val b.val⟩
def inf (a b : Lt) : Lt := ⟨min a.val b.val⟩
def bot : Lt := ⟨0⟩
def top : Lt := ⟨TOP⟩

/-- Declared order-dual (involution): the complement. -/
def dual (a : Lt) : Lt := ⟨TOP - a.val⟩

/-- Declared: self-modeling — an element is inside the universe. -/
def selfmodel (a : Lt) : Prop := a.val ≤ TOP

/-- Declared: commutator bracket of element value and index. -/
def brac (a : Lt) (b : Nat) : Nat := a.val * b - b * a.val

/-- Declared: the nonzero structural constant iℏ. -/
def ihbar : Nat := 1

/-- Declared: the closure operator bank (μ ∘ δ as declared dual). -/
def norm (a : Lt) : Lt := ⟨TOP - a.val⟩

/-- Declared: "much greater than" / "much less than" (≫ / ≪). -/
def muchgt (a b : Lt) : Prop := b.val + 10 ≤ a.val
def muchlt (a b : Lt) : Prop := a.val + 10 ≤ b.val

/-- Declared: order-of-magnitude similarity (∼) on ranks. -/
def sim (a b : Nat) : Prop := (a - b) ≤ 1 ∧ (b - a) ≤ 1

/-- Declared: divergence to the limit (ξ → ∞) at the declared threshold. -/
def limitInf (m : Nat) : Prop := 10 ≤ m

/-- Declared: contour measure of path γ weighted by A. -/
def contour (γ : Nat) (a : Lt) : Nat := γ

/-- Declared: baseline contour (∮ γ dx). -/
def contourDx (γ : Nat) : Nat := 0

/-- Declared: winding of path γ. -/
def wind (γ : Nat) : Nat := γ - 2 * (γ / 2)

/-- Declared: the height/rank of an element. -/
def rank (a : Lt) : Nat := a.val

/-! ### Generic declared predicates completing language coverage -/

/-- Declared: dimension of an element = its height. -/
def dim (a : Lt) : Nat := rank a

/-- Declared: the universe predicate P. -/
def P (a : Lt) : Prop := selfmodel a

/-- Declared: successor elements. -/
def suc (a : Lt) : Lt := ⟨a.val + 1⟩
def S2 (a : Lt) : Lt := ⟨a.val + 2⟩

/-- Declared: braid / non-commutativity / ordering signatures. -/
def braid (a : Lt) : Prop := a.val % 2 = 1
def nonAbelian (a : Lt) : Prop := a.val % 3 ≠ 0
def Rmat : Nat := 4

/-- Declared: adjacency and step operators on propositions. -/
def adj (f g : Prop) : Prop := (f → g) ∧ (g → f)
def tempop (f g : Prop) (τ : Lt) : Prop := f → g
def seqOR (f g : Prop) : Prop := f ∨ g
def broadcast (x : Lt) (f : Prop) : Prop := f ∧ selfmodel x
def boundSun (a : Lt) (f : Prop) : Prop := selfmodel a ∧ f

/-- Declared: structural predicates. -/
def allE (a : Lt) : Prop := a = top
def graphG (a : Lt) : Prop := a.val % 2 = 0
def branchG (a : Lt) : Prop := a.val % 2 = 1
def contP (a : Lt) : Prop := selfmodel a
def noisy (a : Lt) : Prop := a.val % 2 = 1
def diverges (a : Lt) : Prop := limitInf a.val
def symm (a : Lt) : Prop := dual a = a
def disP (a : Lt) : Prop := inf a (dual a) = bot
def ordP (a : Lt) : Prop := a.val = TOP
def chaoticP (a : Lt) : Prop := limitInf (wind a.val * 2)
def MBL : Prop := True
def finP (a : Lt) : Prop := a.val < TOP
def surP (a : Lt) : Prop := 2 ≤ rank a
def irr (x y : Lt) : Prop := inf x y ≠ bot
def holo (x a : Lt) : Prop := x.val ≤ a.val
def typeOf (a : Lt) : Nat := a.val

/-- Declared: the group action (meet with g) and its fixpoint reading. -/
def act (g x : Lt) : Lt := inf g x

/-- Declared: the infinite marker inside the bound lattice. -/
def infty : Lt := ⟨10⟩

/-- Declared: eigenvalue marker λ as a lattice point. -/
def lam : Lt := ⟨7⟩

/-- Declared: trace / determinant / characteristic polynomial. -/
def trace2 (a : Lt) : Nat := a.val * a.val
def detX (a : Lt) : Nat := a.val
def detP (a : Lt) : Prop := detX a ≠ 0
def charpoly (h l : Lt) : Nat := h.val - l.val
def nonHerm (a : Lt) : Prop := a.val ≠ 6
def derivH (h : Lt) : Nat := h.val

/-- Declared: time derivative and generating field map. -/
def dxdt (a : Lt) : Nat := a.val
def fof (a : Lt) : Nat := a.val

/-- Declared: basis decomposition and mixture elements. -/
def psiAtom : Lt := ⟨8⟩
def mixAtom : Lt := ⟨9⟩

/-- Declared: the complex scope and the classical Boolean predicate test. -/
def cx (a : Lt) : Prop := selfmodel a
def set01 (q : Prop) : Prop := q ∨ ¬q
def Z2c (m : Nat) : Prop := m % 2 = 0

/-- Declared: box-plus as the prop "the two elements do not cross". -/
def boxt (x y : Lt) : Prop := inf x y = bot ∨ sup x y = top

def liftProp (p : Prop) : Prop := p

end LatticeSem
"""

    var_types = VARTYPES

    # Lean reserves λ; the carrier-side name is lam
    renames = {"λ": "LatticeSem.lam"}

    def realize_term(self, term: str) -> str:
        try:
            return TERM_TABLE[term]
        except KeyError:
            from ..semantics import AtomUnrealizedError
            raise AtomUnrealizedError(
                f"{self.name}: no realization for {term!r}") from None

    _PRED_SETS = ("LatticeSem.set01", "LatticeSem.cx", "LatticeSem.Z2c")

    def _proj(self, raw: str, rendered: str) -> str:
        """Project an element operand to its rank for Nat-level relations."""
        if self.var_types.get(raw) == "LatticeSem.Lt":
            return f"{rendered}.val"
        return rendered

    def realize_rel(self, op: str, left: str, right: str,
                    left_raw: str = "", right_raw: str = "") -> Optional[str]:
        if op == "∼":
            return (f"(LatticeSem.sim {self._proj(left_raw, left)} "
                    f"{self._proj(right_raw, right)})")
        if op == "∈":
            if right == "LatticeSem.top":
                return f"({left} ≤ LatticeSem.top)"
            if right == "Nat":
                return f"({left} < 4294967296)"   # n ∈ ℤ : bounded declared
            for pred in self._PRED_SETS:
                if right.endswith(pred):
                    return f"({right} {left})"
            return f"({left} ≤ {right})"
        if op == "∼":
            return f"(LatticeSem.sim {left} {right})"
        if op == "≫":
            return f"(LatticeSem.muchgt {left} {right})"
        if op == "≪":
            return f"(LatticeSem.muchlt {left} {right})"
        if op == "⊂":
            return f"({left} ≤ {right})"
        return None

    def _quant_glued(self, var_text: str, kind: str, body: str) -> Optional[str]:
        """Glued prefix quantifiers: ¬∃sym(x), ¬∃ξ( diverges(ξ) ). The glued
        binder carries its own atomic predicate; the quant binds it."""
        import re
        if "(" not in var_text:
            return None
        if var_text.count("(") == 1:
            atom = var_text                      # e.g. sym(x)
        else:
            atom = var_text[var_text.index("(") + 1:var_text.rindex(")")].strip().strip("_")
            # e.g. diverges(ξ)
        rendered = self.realize_term(atom)
        m = re.search(r"\(([^()]{1,2})\)", atom)
        arg = m.group(1) if m else ""
        if not arg:
            return None
        slug = "zq"
        rendered = re.sub(rf"(?<![\w]){re.escape(arg)}(?![\w])", slug, rendered)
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
                # a guarded binder's type comes from its guard variable;
                # an unguarded binder's type comes from its own name
                if guard is not None:
                    ty = "LatticeSem.Lt" if guard == "G" \
                        else self.var_types.get(guard)
                else:
                    ty = self.var_types.get(var)
                if ty is None:
                    return None
                if guard is not None:
                    g = f"(LatticeSem.act {var} {guard} = {guard} ∨ {var} = {guard})" \
                        if guard == "G" \
                        else (f"{var}.val < {guard}.val" if "Lt" in ty
                              else f"({var} ≤ {guard})")
                    out = f"(∃ {var} : {ty}, {g} ∧ {out})" if kind == "∃" \
                        else f"(∀ {var} : {ty}, {g} → {out})"
                else:
                    out = f"({kind} {var} : {ty}, {out})"
            return out
        return None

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
            # the declared closure bank is the dual, not the identity:
            # the Frobenius law FAILS in this language; the counterexample
            # element 3 is the measured evidence.
            return LawStatus("fails",
                statement="∀ (a : LatticeSem.Lt), LatticeSem.norm a = a",
                witness="fun h => absurd (h (LatticeSem.Lt.mk 3)) (by decide)")
        raise KeyError(f"{self.name}: unknown law {law!r}")
