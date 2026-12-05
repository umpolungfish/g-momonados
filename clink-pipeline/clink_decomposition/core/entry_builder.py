"""Build tuple-derived formula fragments from a navigator result."""

from __future__ import annotations

from typing import Dict, Tuple
from types import SimpleNamespace

from . import fragment_language as fl
from .emit_lean import PRIMITIVES
from .atom_catalog import logical_formula_key


def build_entry(navigator_output) -> Tuple[dict, Dict[str, object]]:
    """Resolve each tuple glyph to its navigator-owned formula and AST.

    No fallback formula is supplied. An unreadable glyph fails at its axis so
    the caller cannot silently emit a generic decomposition.
    """
    if navigator_output.navigator == "both":
        raw_faces = (navigator_output.raw or {}).get("faces", {})
        if set(raw_faces) != {"cl8nk", "cl9nk"}:
            raise ValueError("Unified decomposition requires CL8NK and CL9NK results")
        face_entries = {}
        fragments = []
        asts = {}
        face_metrics = (navigator_output.raw or {}).get("face_metrics", {})
        for face in ("cl8nk", "cl9nk"):
            raw = raw_faces[face]
            metrics = face_metrics.get(face, {})
            face_output = SimpleNamespace(
                entry_name=navigator_output.entry_name,
                navigator=face,
                raw=raw,
                distance=metrics.get("distance"),
                tier=metrics.get("tier") or raw.get("tier", ""),
                promoted_atoms=raw.get("promoted_atoms", []),
            )
            built, face_asts = build_entry(face_output)
            asts.update(face_asts)
            for fragment in built["fragments"]:
                fragments.append({**fragment, "face": face})
            face_entries[face] = {
                "operator_state": (
                    "Critical Fixed-Point Operator state (FP)"
                    if face == "cl8nk"
                    else "Exceptional-Point Operator state (EP)"
                ),
                "tuple_glyphs": built["tuple_glyphs"],
                "organism_reference": built["organism_reference"],
                "tier": built["tier"],
                "distance_scaled": built["distance_scaled"],
                "distance": metrics.get("distance"),
                "promoted_atoms": built["promoted_atoms"],
            }

        tuple_glyphs = [
            glyph
            for face in ("cl8nk", "cl9nk")
            for glyph in face_entries[face]["tuple_glyphs"]
        ]
        references = "\n".join(
            f"{face.upper()} / {('FP' if face == 'cl8nk' else 'EP')}: "
            f"{face_entries[face]['organism_reference']}"
            for face in ("cl8nk", "cl9nk")
        )
        entry = {
            "name": navigator_output.entry_name,
            "navigator": "both",
            "tuple_glyphs": tuple_glyphs,
            "organism_reference": references,
            "tier": " / ".join(
                f"{face.upper()} {face_entries[face]['tier']}"
                for face in ("cl8nk", "cl9nk")
            ),
            "distance_scaled": 0,
            "promoted_atoms": list(navigator_output.promoted_atoms or []),
            "description": (navigator_output.raw or {}).get(
                "description", navigator_output.entry_name
            ),
            "fragments": fragments,
            "faces": face_entries,
            "unified_organism": "Uroboræus",
        }
        return entry, asts

    if navigator_output.navigator == "cl8nk":
        from ..navigators import cl8nk_navigator as navigator
        formula_table = navigator.CL8NK_FORMULAE
    elif navigator_output.navigator == "cl9nk":
        from ..navigators import cl9nk_navigator as navigator
        formula_table = navigator.CL9NK_FORMULAE
    else:
        raise ValueError(f"Unsupported navigator {navigator_output.navigator!r}")

    raw = navigator_output.raw or {}
    tuple_map = raw.get("tuple") or {}
    fragments = []
    asts = {}
    conflicts = {
        item.get("primitive"): item
        for item in (raw.get("structural_algebra", {}).get("conflicts", []) or [])
    }
    for primitive in PRIMITIVES:
        glyph = tuple_map.get(primitive)
        mapped = formula_table.get(primitive, {}).get(glyph)
        if mapped is None:
            raise ValueError(
                f"No {navigator_output.navigator} mathematical fragment for "
                f"{primitive}={glyph!r}"
            )
        source, atom, proximity = mapped
        # CL9NK appends an explanatory gloss after an em dash in some table
        # rows. It is metadata, not part of the formula grammar.
        formula_source = source.split(" — ", 1)[0] if navigator_output.navigator == "cl9nk" else source
        asts[formula_source] = fl.parse(formula_source)
        fragments.append({
            "primitive": primitive,
            "glyph": glyph,
            "source": formula_source,
            "promoted_atom": atom,
            "atom_key": logical_formula_key(navigator_output.navigator, primitive, glyph),
            "proximity": proximity,
            "delta": conflicts.get(primitive, {}).get("delta"),
        })

    distance_scaled = (
        int(round(navigator_output.distance * 10000))
        if navigator_output.distance is not None else 0
    )
    entry = {
        "name": navigator_output.entry_name,
        "navigator": navigator_output.navigator,
        "tuple_glyphs": [tuple_map[p] for p in PRIMITIVES],
        "organism_reference": raw.get("reference") or "",
        "tier": navigator_output.tier or "",
        "distance_scaled": distance_scaled,
        "promoted_atoms": list(navigator_output.promoted_atoms or []),
        "description": raw.get("description") or navigator_output.entry_name,
        "fragments": fragments,
    }
    return entry, asts
