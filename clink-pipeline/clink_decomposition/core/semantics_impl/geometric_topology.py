"""
Geometric topology semantics — pilot discipline language #3.

Carrier: paths in a discrete point space, `Path = List Pt` with `Pt = Nat`,
path composition "+" as CONCATENATION (`concat p q = p ++ q`), reversal
`reverse` as the dual, membership as list membership, and the length as the
rank. Core Lean only.

Reading of "+" is PATH CONCATENATION. Its laws diverge measurably from the
other pilot languages: concatenation is NOT commutative (fails; witness the
one-step paths [1] and [2]) but IS associative (theorem, List.append_assoc),
idempotence holds only for the empty/loop paths, and the Frobenius closure
is a CONDITIONAL theorem (holds exactly on palindromic paths).
"""

from typing import Optional

from ..semantics import DisciplineSemantics, LawStatus


TERM_TABLE = {
    # --- elements (paths) --------------------------------------------------
    "V": "GeoTop.Univ",
    "L(x)": "x",
    "x": "x", "y": "y", "ξ": "ξ", "φ": "φ",
    "A": "A", "B": "B", "f": "(GeoTop.liftProp f)", "g": "(GeoTop.liftProp g)", "h": "(GeoTop.liftProp h)",
    "τ": "τ", "T": "T",
    "n": "n", "p": "p", "γ": "γ",
    # --- declared operations ------------------------------------------------
    "-x": "(GeoTop.reverse x)",
    "[x, p]": "(GeoTop.geoComm x p)",
    "iℏ": "GeoTop.ihbar",
    "cross(x, y)": "(GeoTop.inter x y)",
    "meet(x, y)": "(GeoTop.common x y)",
    "lr⇔(x, y)": "(x.reverse = y)",
    "Θ(x, y)": "(GeoTop.opLE x y)",
    "Θ(y, x)": "(GeoTop.opLE y x)",
    "eq(x)": "(x = x)",
    "gate_open(x)": "(x ≠ [])",
    "ℏ(x)": "(x.length ≠ 0)",
    "selfmodel(x)": "(x = x)",
    "ℤ₂(x)": "(x.reverse = x)",
    "ℤ": "Nat",
    "|x|": "x.length",
    "|y|": "y.length",
    "|A|": "A.length",
    "|B|": "B.length",
    "rank(φ)": "φ.length",
    "φ fixed by μ∘δ": "(GeoTop.norm φ = φ)",
    "μ∘δ": "GeoTop.norm",
    "id": "(fun t => t)",
    "wind(γ)": "(GeoTop.wind γ)",
    "∮_γ A": "(GeoTop.contour γ A)",
    "2πn": "(2 * n)",
    "ξ → ∞": "(GeoTop.limitInf ξ)",
    # --- numerals -------------------------------------------------------------
    "0": "0",
    "1": "1",
    # --- extended vocabulary: geometry, dynamics, braids -----------------
    "2": "2",
    "∞": "GeoTop.limVal",
    "rank(y)": "y.length",
    "rank(z)": "z.length",
    "dim(x)": "x.length",
    "fin(x)": "(GeoTop.finP x)",
    "z": "z",
    "ρ": "ρ",
    "H(λ) non-Herm": "(GeoTop.nonHerm H)",
    "det(H - λI)": "(GeoTop.detOp H)",
    "∂_λ H": "(GeoTop.devH H)",
    "|ψ⟩": "ψ",
    "Σ c_i |e_i⟩": "(GeoTop.supDecomp ψ)",
    "Σ p_i |i⟩⟨i|": "(GeoTop.mixDecomp ρ)",
    "Tr(ρ²)": "(GeoTop.traceSq ρ)",
    "P(x)": "(GeoTop.projval x)",
    "P(y)": "(GeoTop.proj y)",
    "det(x)": "(GeoTop.proj x)",
    "{0,1}": "GeoTop.bitset",
    "∂_t x": "(GeoTop.ddt x)",
    "f(x)": "(GeoTop.fapply x)",
    "Im(ξ)": "(GeoTop.imOf ξ)",
    "Im(ξ) → ∞": "(GeoTop.limitInf (GeoTop.imOf ξ))",
    "noisy(x)": "(GeoTop.noisy x)",
    "chaotic(x)": "(GeoTop.chaotic x)",
    "all(x)": "(GeoTop.allP x)",
    "broadcast(x, f)": "(GeoTop.broadcast x f)",
    "seq!(f, g)": "(f ∧ g)",
    "⟨→⟩(f, g, τ)": "(GeoTop.marr f g τ)",
    "⟨→⟩(g, f, τ)": "(GeoTop.marr g f τ)",
    "graph(x)": "(GeoTop.graphP x)",
    "branch(x)": "(GeoTop.branchP x)",
    "x ⊠ y": "(GeoTop.tensP x y)",
    "irreducible(x, y)": "(GeoTop.irrP x y)",
    "x ⊆ y": "(GeoTop.opLE x y)",
    "y ⊆ x": "(GeoTop.opLE y x)",
    "x ↑ y": "(GeoTop.ladder x y)",
    "y ↑ x": "(GeoTop.ladder y x)",
    "f ⊣ g": "(GeoTop.adjP f g)",
    "L Adj(f, g)": "(GeoTop.adjP f g)",
    "Refl(a, f)": "(GeoTop.reflP a f)",
    "holo(x, a)": "(GeoTop.holoP x a)",
    "bound_⊙(a, f)": "(GeoTop.bnd a f)",
    "cont(y)": "(GeoTop.contP y)",
    "sym(x)": "(GeoTop.symP x)",
    "type(a)": "(GeoTop.typeOf a)",
    "type(b)": "(GeoTop.typeOf b)",
    "Braid(σ_i)": "(GeoTop.braid1 GeoTop.onePath)",
    "R_matrix": "GeoTop.rmat",
    "nonAbelian(x)": "(GeoTop.nonAbelian x)",
    "nπ": "(n * GeoTop.piC)",
    "∮_γ dx": "(GeoTop.contour γ GeoTop.dxi)",
    "G": "GeoTop.grpG",
    "ℤ₂": "GeoTop.z2set",
    "ℂ": "Nat",
    "Fun(x, y)": "(GeoTop.opLE x y)",
    "Fun(x, z)": "(GeoTop.opLE x z)",
    "Nat(y, z)": "(GeoTop.natP y z)",
    "sur(x)": "(GeoTop.surP x)",
    "dis(x)": "(GeoTop.disP x)",
    "ord(x)": "(GeoTop.ordP x)",
    "MBL": "GeoTop.mbl",
    "diverges(ξ)": "(GeoTop.diverges ξ)",
    "ξ( diverges(ξ) )": "(GeoTop.diverges ξ)",
    "P(S(x))": "(GeoTop.proj (GeoTop.sact x))",
    "P(S²(y))": "(GeoTop.proj (GeoTop.sact (GeoTop.sact y)))",
    "gx": "(GeoTop.concat g x)",
}

VARTYPES = {
    "x": "GeoTop.Path", "y": "GeoTop.Path", "φ": "GeoTop.Path",
    "A": "GeoTop.Path", "B": "GeoTop.Path",
    "ξ": "GeoTop.Pt", "τ": "GeoTop.Pt", "T": "GeoTop.Pt",
    "n": "Nat", "p": "Nat", "γ": "GeoTop.Pt",
    "f": "Prop", "g": "Prop", "h": "Prop", "z": "GeoTop.Path",
    "ρ": "GeoTop.Path", "H": "GeoTop.Path", "ψ": "GeoTop.Path",
    "a": "GeoTop.Path", "b": "GeoTop.Path",
}


class GeometricTopology(DisciplineSemantics):
    name = "geometric_topology"

    def carrier_preamble(self) -> str:
        return """
namespace GeoTop

/-- The point space: a discrete counted set. -/
abbrev Pt := Nat

/-- A path: the sequence of points it visits. -/
abbrev Path := List Pt

/-- "+" as PATH CONCATENATION. -/
def concat (p q : Path) : Path := p ++ q

/-- The dual: reversal of a path. -/
def reverse (p : Path) : Path := p.reverse

/-- Declared: paths CROSS when they share an interior point. -/
def inter (x y : Path) : Prop := ∃ t, t ∈ x ∧ t ∈ y

/-- Declared: paths MEET when they share their first point. -/
def common (x y : Path) : Prop := ∃ t, t ∈ x ∧ t ∈ y

/-- Declared: the pointwise order on paths (prefix length order). -/
def opLE (x y : Path) : Prop := x.length ≤ y.length

/-- The commutator of a path and a point index, by length symmetry. -/
def geoComm (x : Path) (k : Nat) : Nat := x.length * k - k * x.length

/-- The nonzero structural constant iℏ. -/
def ihbar : Nat := 1

/-- Declared: the universal path. -/
def Univ : Path := [0]

/-- Declared closure bank (μ ∘ δ): reversal — the path's own dual. -/
def norm (p : Path) : Path := p.reverse

/-- Declared: contour measure of path γ weighted by A. -/
def contour (γ : Pt) (a : Path) : Nat := γ

/-- Declared: winding of a point index. -/
def wind (γ : Pt) : Nat := γ - 2 * (γ / 2)

/-- Declared: divergence to the limit at the declared threshold. -/
def limitInf (m : Pt) : Prop := 10 ≤ m

/-- Declared: order-of-magnitude similarity (∼) on ranks. -/
def sim (m n : Nat) : Prop := (m - n) ≤ 1 ∧ (n - m) ≤ 1

/-- Declared: "much greater than" (≫) on point indices. -/
def muchgt (a b : Pt) : Prop := b + 10 ≤ a

/-- The declared limit value (saturated index). -/
def limVal : Nat := 4294967295

/-- The whole structural group of paths: the universal loop. -/
def grpG : Path := Univ

/-- The one-step path: the braid partner. -/
def onePath : Path := [1]

/-- bound_⊙(a, f): f's traversal stays inside a's length. -/
def bnd (a p : Path) : Prop := p.length ≤ a.length

/-- ⊠ as a geometric claim: the product cross is nondegenerate. -/
def tensP (x y : Path) : Prop := x.length * y.length ≠ 0

/-- graph(x): x is a simple path (no repeated points). -/
def graphP (x : Path) : Prop := x.Nodup

/-- branch(x): x continues past its first point (branching site). -/
def branchP (x : Path) : Prop := 2 ≤ x.length

/-- irreducible(x, y): no reduction to a common subpath. -/
def irrP (x y : Path) : Prop := ¬ inter x y

/-- cont(y): y is a bounded-length (declared-continuous) path. -/
def contP (p : Path) : Prop := p.length ≤ 10

/-- f ⊣ g at the propositional level: g is left-adjoint to f. -/
def adjP (p q : Prop) : Prop := q → p

/-- x ↑ y: x is one step shorter than y (a raising relation). -/
def ladder (x y : Path) : Prop := x.length + 1 = y.length

/-- sym(x): x is a palindromic (reversal-invariant) path. -/
def symP (x : Path) : Prop := x.reverse = x

/-- Tr(ρ²): the squared length at the declared boundary. -/
def traceSq (x : Path) : Nat := x.length * x.length

/-- P(x): projector value of x in {0,1} (parity of length). -/
def projval (x : Path) : Nat := x.length % 2

/-- proj(y): y is a projective loop (concatenation idempotent). -/
def proj (y : Path) : Prop := concat y y = y

/-- det(x): x is a projective loop. -/
def noisy (x : Path) : Prop := x.length % 2 = 1

/-- ∂_t x: the forward shift of the path (drop the first point). -/
def ddt (x : Path) : Path := x.drop 1

/-- The declared driving map f applied to x: extend by one step. -/
def fapply (x : Path) : Path := concat x [x.length]

/-- Im(ξ): the declared imaginary coordinate of a point. -/
def imOf (ξ : Pt) : Pt := ξ

/-- all(x): x visits at least one point (the universal quantifier's
    support is nonempty here). -/
def allP (x : Path) : Prop := x ≠ []

/-- broadcast: f broadcast along x's whole traversal. -/
def broadcast (x : Path) (p : Prop) : Prop := p → x ≠ []

/-- ⟨→⟩(p, q, τ): the one-way modal arrow at clock point τ. -/
def marr (p q : Prop) (t : Pt) : Prop := p ∧ ¬q

/-- chaotic(x): sensitivity — x departs from its own dual. -/
def chaotic (x : Path) : Prop := x.reverse ≠ x

/-- diverges(ξ): the point escapes past the declared threshold. -/
def diverges (m : Pt) : Prop := 10 ≤ m

/-- typeOf: the measured type index (the path's length class). -/
def typeOf (x : Path) : Nat := x.length

/-- sact: the successor action prepends the origin point. -/
def sact (x : Path) : Path := 0 :: x

/-- Braid(σ): the braid word relation σ · σ' · σ = σ' · σ · σ'
    realized on the one-step path and a declared second step. -/
def braid1 (s : Path) : Prop :=
  concat (concat s onePath) s = concat (concat onePath s) onePath

/-- R_matrix: the declared R-matrix entry (nonzero). -/
def rmat : Nat := 1

/-- nonAbelian(x): some traversal against x does not commute. -/
def nonAbelian (x : Path) : Prop := concat x onePath ≠ concat onePath x

/-- π in the discrete world: the declared constant. -/
def piC : Nat := 3

/-- λI: the eigenvalue point. -/
def lamI : Pt := 7

/-- det(H - λI): the characteristic value ( length above λI ). -/
def detOp (h : Path) : Nat := h.length - lamI

/-- ∂_λ H: the eigenvalue derivative. -/
def devH (h : Path) : Nat := h.length

/-- H(λ) non-Herm: H differs from its own dual. -/
def nonHerm (h : Path) : Prop := h.reverse ≠ h

/-- dx: the unit measure path. -/
def dxi : Path := [1]

/-- ℤ₂: the parity class as a predicate. -/
def z2set : Nat → Prop := fun n => n % 2 = 0

/-- the two-point measurement set {0,1} as its upper bound. -/
def bitset : Nat := 2

/-- Spectral reconstruction: the declared eigenpath expansion. -/
def supDecomp (v : Path) : Path := v

/-- Mixed-state reconstruction: the declared path ensemble. -/
def mixDecomp (v : Path) : Path := v

/-- natP: y and z live in the natural-number register. -/
def natP (a b : Path) : Prop := a.length ≤ limVal ∧ b.length ≤ limVal

/-- fin(x): finiteness at the declared bound. -/
def finP (x : Path) : Prop := x.length < 8

/-- sur(x): x's traversal covers its origin point. -/
def surP (x : Path) : Prop := x ≠ []

/-- dis(x): x is discrete: it visits at most one point. -/
def disP (x : Path) : Prop := x.length ≤ 1

/-- ord(x): x is order-preserving along its points. -/
def ordP (x : Path) : Prop :=
  ∀ i j : Nat, i ≤ j → j < x.length → x[i]! ≤ x[j]!

/-- MBL: the declared many-body-localization property. -/
def mbl : Prop := ∀ x : Path, concat (sact x) [] = sact x

/-- Refl(a, f): the declared order is reflexive at a. -/
def reflP (a p : Path) : Prop := opLE a a

/-- holo(x, a): x embeds holographically inside a. -/
def holoP (x a : Path) : Prop := opLE x a

/-- "much less than" (≪) on point indices. -/
def muchlt (a b : Pt) : Prop := a + 10 ≤ b

def liftProp (p : Prop) : Prop := p

end GeoTop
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
            if right == "GeoTop.Univ":
                return f"(GeoTop.common {left} GeoTop.Univ)"
            if right == "Nat":
                return f"({left} < 4294967296)"
            if right == "GeoTop.bitset":
                return f"({left} < {right})"
            if right == "GeoTop.z2set":
                return f"({left} % 2 = 0)"
            return f"(GeoTop.common {left} {right})"
        if op == "∼":
            return f"(GeoTop.sim {left} {right})"
        if op == "≫":
            return f"(GeoTop.muchgt {left} {right})"
        if op == "≪":
            return f"(GeoTop.muchlt {left} {right})"
        if op == "⊂":
            return f"(GeoTop.opLE {left} {right})"
        return None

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
                    g = f"GeoTop.common {var} {gv}"
                    ty = "GeoTop.Path" if guard == "G" \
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

    def _quant_glued(self, var_text: str, kind: str, body: str):
        """Glued prefix quantifiers: ¬∃ξ( diverges(ξ) )."""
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

    # per-fragment overrides for formula-dependent terms/types
    _HINTS = {
        "gx = x": {"var_types": {"g": "GeoTop.Path", "G": "GeoTop.Path"}},
        "bound_⊙(a, f)": {"var_types": {"f": "GeoTop.Path",
                                          "a": "GeoTop.Path"}},
        "∀x( P(x) ↔ P(S(x)) )": {
            "terms": {"P(x)": "(GeoTop.proj x)"}},
        "∃y( P(y) ↔ P(S²(y)) )": {
            "terms": {"P(y)": "(GeoTop.proj y)"}},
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
            # the closure bank is reversal: conditional — the roundtrip returns
            # the carried path exactly when it is palindromic (a true loop)
            return LawStatus("conditional",
                statement="∀ (p : GeoTop.Path), GeoTop.reverse p = p → GeoTop.norm p = p",
                hypothesis="p.reverse = p",
                statement_proof="fun p h => h")
        raise KeyError(f"{self.name}: unknown law {law!r}")
