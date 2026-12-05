"""The complete logical-term vocabulary carried by the CL8NK/CL9NK tables."""

from __future__ import annotations

from dataclasses import dataclass

from .fragment_language import Atom, And, Formula, Iff, Implies, Not, Or, Quant, Rel, Term


@dataclass(frozen=True)
class LogicalAtom:
    text: str
    navigator: str
    primitive: str
    glyph: str
    source: str
    label: str


def _terms(formula: Formula) -> set[str]:
    found: set[str] = set()
    if isinstance(formula, Atom):
        found.add(formula.term.text)
    elif isinstance(formula, Term):
        found.add(formula.text)
    elif isinstance(formula, Rel):
        found.update((formula.left.text, formula.right.text))
    elif isinstance(formula, Quant):
        for binder in formula.binders:
            found.add(binder.var.text)
            if binder.guard_term is not None:
                found.add(binder.guard_term.text)
        found.update(_terms(formula.body))
    elif isinstance(formula, Not):
        found.update(_terms(formula.inner))
    elif isinstance(formula, (And, Or, Implies, Iff)):
        found.update(_terms(formula.left))
        found.update(_terms(formula.right))
    return found


def _formula_tables():
    from ..navigators import cl8nk_navigator, cl9nk_navigator

    return (
        ("cl8nk", cl8nk_navigator.CL8NK_FORMULAE),
        ("cl9nk", cl9nk_navigator.CL9NK_FORMULAE),
    )


def logical_atom_catalog() -> dict[str, tuple[LogicalAtom, ...]]:
    """Return the named promoted logical atoms and their exact formula rows."""
    occurrences: dict[str, list[LogicalAtom]] = {}
    for navigator, table in _formula_tables():
        for primitive, glyph_rows in table.items():
            for glyph, (raw_source, label, _proximity) in glyph_rows.items():
                if label is None:
                    continue
                source = raw_source.split(" — ", 1)[0]
                occurrences.setdefault(label, []).append(
                    LogicalAtom(label, navigator, primitive, glyph, source, label)
                )
    return {label: tuple(rows) for label, rows in sorted(occurrences.items())}


def logical_term_catalog() -> dict[str, tuple[LogicalAtom, ...]]:
    """Return exact term spellings and their formula occurrences."""
    from .fragment_language import parse

    occurrences: dict[str, list[LogicalAtom]] = {}
    for navigator, table in _formula_tables():
        for primitive, glyph_rows in table.items():
            for glyph, (raw_source, label, _proximity) in glyph_rows.items():
                source = raw_source.split(" — ", 1)[0]
                formula = parse(source)
                for term in _terms(formula):
                    occurrences.setdefault(term, []).append(
                        LogicalAtom(term, navigator, primitive, glyph, source, label or "")
                    )
    return {term: tuple(rows) for term, rows in sorted(occurrences.items())}


def logical_formula_key(navigator: str, primitive: str, glyph: str) -> str:
    """Stable key for one formula realization at one navigator axis/value."""
    return f"formula|{navigator}|{primitive}|{glyph}"


def logical_formula_catalog() -> dict[str, LogicalAtom]:
    """Return every glyph-indexed formula realization in both navigators."""
    rows: dict[str, LogicalAtom] = {}
    for navigator, table in _formula_tables():
        for primitive, glyph_rows in table.items():
            for glyph, (raw_source, label, _proximity) in glyph_rows.items():
                key = logical_formula_key(navigator, primitive, glyph)
                source = raw_source.split(" — ", 1)[0]
                rows[key] = LogicalAtom(
                    source, navigator, primitive, glyph, source, label or ""
                )
    return rows


def atom_lean_name(key: str) -> str:
    """Make a collision-free Lean identifier from a catalog key."""
    return "clinkAtom_" + "_".join(f"u{ord(char):x}" for char in key)


def logical_mapping_catalog() -> dict[str, LogicalAtom]:
    """Return formula-occurrence maps plus the named promoted-atom maps."""
    rows = logical_formula_catalog()
    for label, occurrences in logical_atom_catalog().items():
        rows[f"tag|{label}"] = occurrences[0]
    return rows
