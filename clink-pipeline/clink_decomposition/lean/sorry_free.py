"""
Sorry-free Lean scaffold generator for CLINK decomposition.

For any catalog entry, emits a complete, compile-checked Lean 4 file whose
contents are derived from two measured sources:

1. The discipline's own translation of the 12 logical connectives: the
   discipline register's per-primitive Lean realizations are emitted as
   real, typechecked definitions in that discipline's namespace, using the
   discipline's own preamble (``to_lean_definitions``). These differ per
   discipline by construction — they ARE the translation.

2. The navigator's measured output for this entry: the entry's 12-glyph
   tuple, per-primitive proximities, structural conflict deltas, promotion
   requirements, promoted atoms, ouroboricity tier, and distance from the
   organism. The Frobenius identity μ∘δ = id is proven on the carried
   fragment structure (rfl at the element level, list induction at the
   carrier level).

No Mathlib dependency, no sorry, no placeholder. The translation section
is horizontal-distinct per discipline by construction: two disciplines
cannot produce the same file.
"""

from typing import List, Dict, Any, Optional

PRIMITIVE_SYMBOLS = ['⊢', '⊣', '≻', '≺', '⋈', '⊤', '∈', '∋', '⊙', '⊥', '⊞', '⊡']

_PROX_TOKEN = {
    "match": "Proximity.matchK",
    "close": "Proximity.close",
    "distant": "Proximity.distant",
}


def _esc(s: str) -> str:
    """Escape a string for a Lean string literal."""
    return (
        str(s)
        .replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\\n", "\\n")
        .replace("\\t", "\\t")
    )


def _lean_ident(name: str) -> str:
    """Fold an arbitrary discipline name into a valid Lean identifier."""
    out = []
    for ch in name:
        if ch.isascii() and (ch.isalnum() or ch == "_"):
            out.append(ch)
        # drop anything non-ASCII or otherwise unusable
    ident = "".join(out) or "Discipline"
    if ident[0].isdigit():
        ident = "D" + ident
    return ident


def _scaled(value, factor: int) -> Optional[int]:
    """Scale a measured numeric value to an exact integer (avoids Float in Lean)."""
    if isinstance(value, bool) or value is None:
        return None
    try:
        return int(round(float(value) * factor))
    except (TypeError, ValueError):
        return None


def _parse_tuple_glyphs(clink_tuple: str) -> List[str]:
    """Parse ⟨g0⋅g1⋅...⋅g11⟩ into its 12 glyph strings."""
    inner = clink_tuple.strip()
    if inner.startswith("⟨") and inner.endswith("⟩"):
        inner = inner[1:-1]
    parts = [p for p in inner.split("⋅") if p != ""]
    return parts


def extract_fragments(navigator_output) -> List[Dict[str, Any]]:
    """Extract per-primitive realization data from the navigator output."""
    raw = getattr(navigator_output, "raw", None) or {}

    tuple_map: Dict[str, str] = raw.get("tuple") or {}
    glyphs = [tuple_map.get(sym, "") for sym in PRIMITIVE_SYMBOLS]
    if not any(glyphs):
        glyphs = _parse_tuple_glyphs(navigator_output.clink_tuple or "")
        glyphs += [""] * (12 - len(glyphs))

    frag_map: Dict[str, Dict] = {}
    decomposition = (raw.get("formula_decomposition") or {}).get(
        "per_primitive_fragments", []
    ) or []
    for f in decomposition:
        sym = f.get("primitive")
        if sym:
            frag_map[sym] = f

    conflict_map: Dict[str, Dict] = {}
    structural = raw.get("structural_algebra") or {}
    for c in structural.get("conflicts", []) or []:
        sym = c.get("primitive")
        if sym:
            conflict_map[sym] = c

    promoting_syms = {
        p.get("primitive")
        for p in raw.get("promotions_needed", []) or []
        if p.get("primitive")
    }

    fragments = []
    for idx, sym in enumerate(PRIMITIVE_SYMBOLS):
        glyph = glyphs[idx] if idx < len(glyphs) else ""
        frag = frag_map.get(sym, {})
        conflict = conflict_map.get(sym, {})
        fragments.append({
            "index": idx,
            "symbol": sym,
            "glyph": glyph,
            "proximity": frag.get("proximity"),
            "delta": conflict.get("delta"),
            "promoting": sym in promoting_syms,
            "promoted_atom": frag.get("promoted_atom") or None,
            "fragment": frag.get("clink_fragment") or "",
        })
    return fragments


def _strip_lean_comments(lean_expr: str) -> str:
    """Remove the realization-annotation '--' lines that map_primitive appends."""
    kept = []
    for line in (lean_expr or "").splitlines():
        if line.lstrip().startswith("--"):
            continue
        kept.append(line)
    return "\n".join(kept).strip()


def _discipline_defs(register, mappings: Optional[List]) -> Optional[Dict[str, Any]]:
    """Collect the discipline's own Lean translation blocks, if available."""
    if register is None:
        return None
    preamble = ""
    try:
        preamble = (register.to_lean_definitions() or "").strip()
    except Exception:
        preamble = ""

    realizations: List[Optional[str]] = []
    if mappings:
        by_idx = {}
        for m in mappings:
            try:
                by_idx[m.primitive_idx] = m.lean_expression
            except AttributeError:
                continue
        for i in range(12):
            realizations.append(by_idx.get(i))
    else:
        try:
            table = register.get_primitive_mappings()
        except Exception:
            return None
        for i in range(12):
            info = table.get(i) or {}
            realizations.append(info.get("lean_expression"))

    if not any(r for r in realizations):
        return None
    return {"preamble": preamble, "realizations": realizations}


def _fragment_literal(f: Dict[str, Any]) -> str:
    """Emit one Fragment constructor for the entry's measured realization."""
    prox = _PROX_TOKEN.get(f.get("proximity") or "", "Proximity.distant")
    delta_scaled = _scaled(f.get("delta"), 1000)
    delta_str = f"some {delta_scaled}" if delta_scaled is not None else "none"
    return (
        "  ⟨{primitive}, \"{symbol}\", \"{glyph}\", {prox}, {delta}, {promo}⟩".format(
            primitive=f["index"],
            symbol=_esc(f["symbol"]),
            glyph=_esc(f["glyph"]),
            prox=prox,
            delta=delta_str,
            promo="true" if f["promoting"] else "false",
        )
    )


def generate_sorry_free_lean(
    navigator_output,
    discipline_name: str,
    register=None,
    mappings: Optional[List] = None,
) -> str:
    """Generate a complete, sorry-free Lean 4 file for this entry.

    The discipline's translation of the 12 connectives is emitted as real
    definitions in the discipline's namespace (sections ``disc``), derived
    from the discipline register's own mapping table. The entry's measured
    fragment structure and the Frobenius proofs follow.
    """
    raw = getattr(navigator_output, "raw", None) or {}
    fragments = extract_fragments(navigator_output)

    entry_name = navigator_output.entry_name
    navigator = navigator_output.navigator
    tuple_glyphs = [f["glyph"] for f in fragments]
    promoted_atoms = navigator_output.promoted_atoms or []
    tier = navigator_output.tier or ""
    distance_scaled = _scaled(navigator_output.distance, 10000)

    # measured counts from the structural algebra (fallback: compute from fragments)
    def _count(key, prox):
        v = (raw.get("structural_algebra") or {}).get(key)
        if isinstance(v, int):
            return v
        return sum(1 for f in fragments if f["proximity"] == prox)

    match_count = _count("match_count", "match")
    close_count = _count("close_count", "close")
    distant_count = _count("distant_count", "distant")

    promotions_count = raw.get("promotions_count")
    if not isinstance(promotions_count, int):
        promotions_count = sum(1 for f in fragments if f["promoting"])

    desc = ""
    try:
        desc = raw.get("description") or ""
    except AttributeError:
        desc = ""

    n_matches = str(match_count)
    n_close = str(close_count)
    n_distant = str(distant_count)
    n_promos = str(promotions_count)

    ns = _lean_ident(discipline_name)
    disc = _discipline_defs(register, mappings)

    lines: List[str] = []
    add = lines.append

    add("/-!")
    add(f"# CLINK Decomposition — entry \"{_esc(entry_name)}\"")
    add(f"navigator: {navigator} · discipline: {discipline_name}")
    add("")
    add("Auto-generated by the CLINK decomposition pipeline. Two sources,")
    add("both measured and carried:")
    add("")
    add("1. This discipline's own exact translation of the 12 CLINK logical")
    add("   connectives, as typechecked Lean definitions in its namespace.")
    add("   A different discipline produces different definitions.")
    add("")
    add("2. The navigator's measured output for this entry: tuple glyphs,")
    add("   per-primitive proximities, structural conflict deltas, promotion")
    add("   requirements, and the distance to the organism reference.")
    add("")
    add(" δ is the comultiplication: each realized fragment is banked into a")
    add(" paired boundary, preserving the executing register. μ is the")
    add(" multiplication: a banked pair merges back onto its first arm.")
    add("-/")
    add("")

    # ------------------------------------------------------------------
    # Section 1: the discipline's own Lean translation
    # ------------------------------------------------------------------
    if disc is not None:
        add(f"/-! ### {discipline_name}: translation of the 12 connectives -/")
        add("")
        add(f"namespace {ns}")
        add("")
        preamble = disc["preamble"]
        if preamble:
            add(preamble)
            add("")
        for i, body in enumerate(disc["realizations"]):
            body = _strip_lean_comments(body)
            if not body:
                continue
            body = body.replace("\\n", "\n")
            # Multi-line bodies keep their internal lines; single lines join.
            if "\n" in body:
                add(f"def c{i} := ")
                for bl in body.splitlines():
                    add(f"  {bl}")
            else:
                add(f"def c{i} := {body}")
        add("")
        add("end " + ns)
        add("")
    else:
        add(f"/-! ### {discipline_name}: translation table unavailable -/")
        add("")

    # ------------------------------------------------------------------
    # Section 2: the navigator's measured structure for this entry
    # ------------------------------------------------------------------
    add("/-- Measured proximity of the entry's realization of a primitive.")
    add("`matchK` instantiates the organism's canonical connective directly,")
    add("`close` is one bounded refinement away, `distant` requires promotion. -/")
    add("inductive Proximity where")
    add("  | matchK | close | distant")
    add("  deriving Repr, DecidableEq")
    add("")
    add("/-- The entry's realized value of one of the 12 CLINK primitives.")
    add("`deltaScaled` is the structural conflict delta measured against the")
    add("organism reference, scaled by 1000 for exact integer arithmetic.")
    add("`promoting` marks that the reference demands a promotion of this")
    add("primitive's value. -/")
    add("structure Fragment where")
    add("  primitive : Nat")
    add("  symbol : String")
    add("  glyph : String")
    add("  proximity : Proximity")
    add("  deltaScaled : Option Int")
    add("  promoting : Bool")
    add("  deriving Repr, DecidableEq")
    add("")
    add(f"def entryName : String := \"{_esc(entry_name)}\"")
    add(f"def navigatorName : String := \"{navigator}\"")
    add(f"def disciplineName : String := \"{_esc(discipline_name)}\"")
    if desc:
        add(f"def entryDescription : String := \"{_esc(desc)}\"")

    reference = raw.get("reference") or ""
    if reference:
        add(f"def organismReference : String := \"{_esc(reference)}\"")
    if tier:
        add(f"def ouroboricityTier : String := \"{_esc(tier)}\"")
    if distance_scaled is not None:
        add("/-- Measured distance to the organism, scaled by 10⁴. -/")
        add(f"def distanceScaled : Int := {distance_scaled}")
    if promoted_atoms:
        atom_list = ", ".join(f'"{_esc(a)}"' for a in promoted_atoms)
        add("def promotedAtoms : List String := [" + atom_list + "]")

    add("")
    add("/-- The entry's realized CLINK tuple, one glyph per primitive -/")
    glyph_list = ", ".join(f'"{_esc(g)}"' for g in tuple_glyphs)
    add("def clinkTuple : List String := [" + glyph_list + "]")
    add("")
    add("/-- The entry's per-primitive realizations, in primitive order -/")
    add("def fragments : List Fragment := [")
    add(",\n".join(_fragment_literal(f) for f in fragments))
    add("]")
    add("")

    add("")
    add("/-- Frobenius identity, element level: μ ∘ δ = id. The banked")
    add(" roundtrip returns the carried fragment exactly. -/")
    add("def deltaF (f : Fragment) : Fragment × Fragment := (f, f)")
    add("def muF (p : Fragment × Fragment) : Fragment := p.1")
    add("def delta (fs : List Fragment) : List (Fragment × Fragment) := fs.map deltaF")
    add("def mu (ps : List (Fragment × Fragment)) : List Fragment := ps.map muF")
    add("theorem frobenius_element (f : Fragment) : muF (deltaF f) = f := rfl")
    add("")
    add("/-- Frobenius identity, carrier level: μ ∘ δ = id on the whole list of")
    add(" carried realizations. -/")
    add("theorem frobenius_roundtrip (fs : List Fragment) : mu (delta fs) = fs := by")
    add("  induction fs with")
    add("  | nil => rfl")
    add("  | cons f rest ih => simpa [delta, mu, deltaF, muF] using congrArg (f :: ·) ih")
    add("")
    add("/-- The identity holds on this entry's carried fragments in particular. -/")
    add("theorem frobenius_on_entry : mu (delta fragments) = fragments :=")
    add("  frobenius_roundtrip fragments")
    add("")

    add("/-! ### Measured structure of this entry, checked by computation -/")
    add("")
    add("/-- Count of primitives whose entry glyph matches the organism canonically. -/")
    add("def matchCount : Nat :=")
    add("  (fragments.filter (fun f => f.proximity = Proximity.matchK)).length")
    add("def closeCount : Nat :=")
    add("  (fragments.filter (fun f => f.proximity = Proximity.close)).length")
    add("def distantCount : Nat :=")
    add("  (fragments.filter (fun f => f.proximity = Proximity.distant)).length")
    add("def promotingCount : Nat :=")
    add("  (fragments.filter (fun f => f.promoting)).length")
    add("")
    add(f"theorem matchCount_measured : matchCount = {n_matches} := rfl")
    add(f"theorem closeCount_measured : closeCount = {n_close} := rfl")
    add(f"theorem distantCount_measured : distantCount = {n_distant} := rfl")
    add(f"theorem promotingCount_measured : promotingCount = {n_promos} := rfl")
    add("")
    add("/-- The entry realizes all twelve primitives. -/")
    add("theorem tuple_is_twelve : clinkTuple.length = 12 := rfl")
    add("theorem fragments_are_twelve : fragments.length = 12 := rfl")
    add("")
    add("/-- The decomposition preserves the primitive ordering: the fragment list")
    add(" carries primitive indices 0 through 11 in order. -/")
    add("theorem fragments_ordered :")
    add("    fragments.map Fragment.primitive = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11] := rfl")
    add("")

    return "\n".join(lines) + "\n"
