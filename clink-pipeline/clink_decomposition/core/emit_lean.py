"""
Lean file emission from (entry fragments, discipline semantics).

The output file is a function of the pair (entry, discipline): the carrier
comes from the discipline, the fragment definitions are the translator's
rendering of the entry's own measured formulas through that discipline's
semantic map, and the measured structure section carries the navigator's
per-entry data. Two disciplines differ by construction; two entries under
one discipline differ because their fragments differ.
"""

from __future__ import annotations

import re
from typing import Dict, List, Set

from .fragment_language import Formula
from .semantics import DisciplineSemantics, AtomUnrealizedError
from .translator import Translator
from .atom_catalog import atom_lean_name, logical_formula_key

# a single unicode letter not adjacent to word chars or dots: a variable
_VAR_RE = re.compile(r"(?<![\w.])([^\W\d_])(?![\w])")

# CLINK primitive order (CL8NK)
PRIMITIVES = ["⊢", "⊣", "≻", "≺", "⋈", "⊤", "∈", "∋", "⊙", "⊥", "⊞", "⊡"]

PRIM_SLUG = {
    "⊢": "entail", "⊣": "cotail", "≻": "succ", "≺": "prec",
    "⋈": "bowtie", "⊤": "top", "∈": "in", "∋": "ni",
    "⊙": "sun", "⊥": "bot", "⊞": "boxplus", "⊡": "boxdot",
}

PROX_LEAN = {"match": "Proximity.matchK", "close": "Proximity.close",
             "distant": "Proximity.distant"}

def frobenius_section(nfrag: int) -> str:
    counts = ", ".join(str(i) for i in range(nfrag))
    return """
/-- δ banks each fragment into a paired boundary; μ merges back. -/
def deltaF (f : Fragment) : Fragment × Fragment := (f, f)
def muF (p : Fragment × Fragment) : Fragment := p.1
def delta (fs : List Fragment) : List (Fragment × Fragment) := fs.map deltaF
def mu (ps : List (Fragment × Fragment)) : List Fragment := ps.map muF

theorem frobenius_element (f : Fragment) : muF (deltaF f) = f := rfl

theorem frobenius_roundtrip (fs : List Fragment) : mu (delta fs) = fs := by
  induction fs with
  | nil => rfl
  | cons f rest ih => simpa [delta, mu, deltaF, muF] using congrArg (f :: ·) ih

theorem frobenius_on_entry : mu (delta fragments) = fragments :=
  frobenius_roundtrip fragments

theorem fragments_count : fragments.length = %d := rfl

theorem fragments_ordered :
    fragments.map Fragment.primitive = [%s] := rfl
""" % (nfrag, counts)


def _binder_vars(ast) -> Set[str]:
    """Variables bound by quantifiers anywhere in the AST."""
    out: Set[str] = set()

    def walk(f):
        cls = type(f).__name__
        if cls == "Quant":
            for b in f.binders:
                out.add(b.var.text)
            walk(f.body)
        elif cls == "Rel":
            walk(f.left); walk(f.right)
        elif cls == "Not":
            walk(f.inner)
        elif cls in ("And", "Or", "Implies", "Iff"):
            walk(f.left); walk(f.right)

    walk(ast)
    return out


def _quantifiers(fv: Set[str], types: Dict[str, str],
                 renames: Dict[str, str]) -> str:
    parts = []
    for v in sorted(fv):
        ty = types.get(v)
        if ty is None:
            # not a bound variable: the term table realizes it as a
            # declared constant of the carrier
            continue
        name = renames.get(v, v)
        parts.append(f"({name} : {ty})")
    return " ".join(parts)


def _apply_renames(body: str, renames: Dict[str, str]) -> str:
    for old, new in renames.items():
        body = re.sub(
            rf"(?<![\w.]){re.escape(old)}(?![\w])", new, body)
    return body


def render_formula_expression(source: str, ast: Formula,
                              semantics: DisciplineSemantics) -> str:
    """Render one complete formula as a closed Lean proposition."""
    translator = Translator(semantics)
    hints = semantics.fragment_hints(source)
    translator.term_overrides = hints.get("terms", {})
    translator.type_overrides = {**getattr(semantics, "var_types", {}),
                                 **hints.get("var_types", {})}
    renames = {**getattr(semantics, "renames", {}),
               **hints.get("renames", {})}
    body = _apply_renames(translator.formula(ast), renames)
    types = {**getattr(semantics, "var_types", {}),
             **hints.get("var_types", {})}
    rendered = set(_VAR_RE.findall(body))
    free = rendered - _binder_vars(ast)
    if free:
        return f"∀ {_quantifiers(free, types, renames)}, {body}"
    return body


def _safe_ident(entry: str) -> str:
    return "".join(ch if ch.isalnum() else "_" for ch in entry)


def emit_lean_file(entry: dict, semantics: DisciplineSemantics,
                   ast_by_src: Dict[str, Formula],
                   logical_atom_map: Dict[str, object] | None = None) -> str:
    """entry keys: name, navigator, tuple_glyphs (list), organism_reference,
    tier, distance_scaled, promoted_atoms, description, fragments (list of
    dicts with primitive/glyph/source/proximity/delta)."""
    t = Translator(semantics)
    name = entry["name"]
    types = getattr(semantics, "var_types", {})
    renames = dict(getattr(semantics, "renames", {}))

    out: List[str] = []
    out.append("/-!")
    out.append(f"# CLINK Decomposition — entry {name!r}")
    out.append(f"navigator: {entry['navigator']} · discipline: {semantics.name}")
    out.append("")
    out.append("Auto-generated by the CLINK decomposition pipeline. The fragment")
    out.append("definitions below are the entry's own measured formulas rendered")
    out.append(f"through the {semantics.name} language carrier, not a shared")
    out.append("template. Zero admits.")
    out.append("-/")
    out.append("")
    out.append("set_option linter.unusedVariables false")
    out.append("")
    out.append(semantics.carrier_preamble().strip())
    out.append("")

    if logical_atom_map:
        out.extend([
            "structure CLINKAtomMapping where",
            "  label : String",
            "  navigator : String",
            "  primitive : String",
            "  glyph : String",
            "  source : String",
            "  primitiveExpression : String",
            "  primitiveConventional : String",
            "  registerExpression : Prop",
            "  formula : Prop",
            "",
        ])

    for atom, mapping in sorted((logical_atom_map or {}).items()):
        atom_name = atom_lean_name(atom)
        if isinstance(mapping, dict):
            expression = mapping["formula"]
            register_expression = mapping["register_expression"]
            primitive_expression = mapping.get("primitive_expression", "")
            escaped_primitive_expression = primitive_expression.replace("\\", "\\\\").replace('"', '\\"')
            primitive_conventional = mapping.get("primitive_conventional", "")
            escaped_primitive_conventional = primitive_conventional.replace("\\", "\\\\").replace('"', '\\"')
            primitive = mapping["primitive"].replace('"', '\\"')
            navigator = mapping["navigator"].replace('"', '\\"')
            glyph = mapping["glyph"].replace('\\', '\\\\').replace('"', '\\"')
            source = mapping["source"].replace('\\', '\\\\').replace('"', '\\"')
            label = mapping.get("label", atom).replace('\\', '\\\\').replace('"', '\\"')
            out.append(f"def {atom_name}_mapping : CLINKAtomMapping := {{")
            out.append(f'  label := "{label}",')
            out.append(f'  navigator := "{navigator}",')
            out.append(f'  primitive := "{primitive}",')
            out.append(f'  glyph := "{glyph}",')
            out.append(f'  source := "{source}",')
            out.append(f'  primitiveExpression := "{escaped_primitive_expression}",')
            out.append(f'  primitiveConventional := "{escaped_primitive_conventional}",')
            out.append(f"  registerExpression := {register_expression},")
            out.append(f"  formula := {expression}")
            out.append("}")
            out.append(f"def {atom_name} : Prop := {atom_name}_mapping.formula")
        else:
            expression = mapping
            out.append(f"/-- Exact {atom} formula expression in {semantics.name}. -/")
            out.append(f"def {atom_name} : Prop :=")
            out.append(f"  {expression}")
        out.append("")

    for i, frag in enumerate(entry["fragments"]):
        src = frag["source"]
        ast = ast_by_src[src]
        prim = frag["primitive"]
        hints = semantics.fragment_hints(src)
        ltypes = {**types, **hints.get("var_types", {})}
        lrenames = {**renames, **hints.get("renames", {})}
        t.term_overrides = hints.get("terms", {})
        t.type_overrides = {**types, **hints.get("var_types", {})}
        def_name = f"frag_{i:02d}_{PRIM_SLUG[prim]}"
        out.append(f"/-- Primitive {prim} (glyph {frag['glyph']}) — {src} -/")
        out.append(f"def {def_name} : Prop :=")

        atom_key = frag.get("atom_key")
        if atom_key and atom_key in (logical_atom_map or {}):
            body = atom_lean_name(atom_key)
        else:
            body = _apply_renames(t.formula(ast), lrenames)
        rendered = set(_VAR_RE.findall(body))
        fv = rendered - _binder_vars(ast)
        if fv:
            out.append(f"  ∀ {_quantifiers(fv, ltypes, lrenames)}, {body}")
        else:
            out.append(f"  {body}")
        out.append("")

    out.append("/-! ### Law table of this discipline's language -/")
    for line in t.law_block():
        out.append(line)
    out.append("")
    out.append("/-! ### Measured navigator structure -/")

    properties = [
        ("entryName", name),
        ("navigatorName", entry["navigator"]),
        ("disciplineName", semantics.name),
        ("entryDescription", entry["description"]),
        ("organismReference", entry["organism_reference"]),
        ("ouroboricityTier", entry["tier"]),
    ]
    for defname, value in properties:
        lean_str = value.replace("\\", "\\\\").replace('"', '\\"')
        out.append(f"def {defname} : String := \"{lean_str}\"")
    out.append(f"def distanceScaled : Int := {entry['distance_scaled']}")
    out.append("def promotedAtoms : List String := "
               + str(entry.get("promoted_atoms", [])).replace("'", '"'))
    out.append("def clinkTuple : List String := "
               + str(list(entry["tuple_glyphs"])).replace("'", '"'))
    if entry.get("faces"):
        tuple_rows = []
        reference_rows = []
        for face in ("cl8nk", "cl9nk"):
            face_data = entry["faces"][face]
            glyphs = str(list(face_data["tuple_glyphs"])).replace("'", '"')
            tuple_rows.append(f'("{face}", {glyphs})')
            reference = face_data["organism_reference"].replace('"', '\\"')
            reference_rows.append(f'("{face}", "{reference}")')
        out.append("def faceTuples : List (String × List String) := ["
                   + ", ".join(tuple_rows) + "]")
        out.append("def faceReferences : List (String × String) := ["
                   + ", ".join(reference_rows) + "]")
        distance_rows = [
            f'("{face}", {entry["faces"][face]["distance_scaled"]})'
            for face in ("cl8nk", "cl9nk")
        ]
        out.append("def faceDistancesScaled : List (String × Int) := ["
                   + ", ".join(distance_rows) + "]")
        out.append('def unifiedOrganism : String := "Uroboræus"')
        out.append(
            'def operatorStates : List (String × String) := '
            '[("cl8nk", "Critical Fixed-Point Operator state (FP)"), '
            '("cl9nk", "Exceptional-Point Operator state (EP)")]'
        )
    out.append("")

    prox_rows = []
    for i, frag in enumerate(entry["fragments"]):
        if frag["delta"] is None:
            delta = "none"
        else:
            scaled_delta = int(round(float(frag["delta"]) * 1000))
            if scaled_delta < 0:
                delta = f"some (Int.negOfNat {-scaled_delta})"
            else:
                delta = f"some (Int.ofNat {scaled_delta})"
        prox_rows.append(
            f"  ⟨{i}, \"{frag['primitive']}\", \"{frag['glyph']}\", "
            f"{PROX_LEAN[frag['proximity']]}, {delta}⟩")

    out.append("""
/-- Measured proximity of the entry's realization of a primitive. -/
inductive Proximity where
  | matchK | close | distant
  deriving Repr, DecidableEq

/-- The entry's realized value of one of the 12 CLINK primitives. -/
structure Fragment where
  primitive : Nat
  symbol : String
  glyph : String
  proximity : Proximity
  deltaScaled : Option Int
  deriving Repr, DecidableEq

def fragments : List Fragment := [
%s
]
""" % (",\n".join(prox_rows)))
    out.append(frobenius_section(len(entry["fragments"])))
    return "\n".join(out) + "\n"
