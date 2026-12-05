"""Conventional (human-readable mathematical) rendering of CLINK formulas.

The Lean translator renders a formula through a discipline's semantic map.
This module is its conventional counterpart: the same formula AST is rendered
through the discipline's *conventional* term vocabulary, producing the
human-facing mathematical expression that accompanies the Lean statement.

A discipline's conventional vocabulary is declared in its semantics module as
``CONVENTIONAL_TABLE``. An unmapped term is an error, never a shared fallback:
every discipline owns its own reading of every CLINK term.
"""

from __future__ import annotations

from .fragment_language import (
    Atom, And, Iff, Implies, Not, Or, Quant, Rel, Term,
)
from .semantics import AtomUnrealizedError

_CONNECTIVE = {
    "∧": " and ",
    "∨": " or ",
    "→": " implies ",
    "↔": " iff ",
}

_REL = {
    "=": " equals ",
    "≠": " is distinct from ",
    "<": " is less than ",
    ">": " is greater than ",
    "≤": " is at most ",
    "≥": " is at least ",
    "∼": " is equivalent to ",
    "≫": " greatly exceeds ",
    "≪": " is negligible against ",
    "∈": " belongs to ",
    "⊂": " is properly contained in ",
    "→": " tends to ",
}

_QUANT = {"∃": "there exists", "∀": "for every"}


def conventional_term(semantics, text: str) -> str:
    table = getattr(semantics, "CONVENTIONAL_TABLE", None)
    if not table:
        from .conventional_tables import CONVENTIONAL_TABLES
        table = CONVENTIONAL_TABLES.get(semantics.name, {})
    if text in table:
        return table[text]
    raise AtomUnrealizedError(
        f"{semantics.name}: no conventional reading for term {text!r}"
    )


def _render(formula, sem) -> str:
    if isinstance(formula, Atom):
        return conventional_term(sem, formula.term.text)
    if isinstance(formula, Term):
        return conventional_term(sem, formula.text)
    if isinstance(formula, Not):
        return "not (" + _render(formula.inner, sem) + ")"
    if isinstance(formula, (And, Or, Implies, Iff)):
        op = {And: "∧", Or: "∨", Implies: "→", Iff: "↔"}[type(formula)]
        return "(" + _render(formula.left, sem) + _CONNECTIVE[op] + _render(formula.right, sem) + ")"
    if isinstance(formula, Rel):
        left = conventional_term(sem, formula.left.text)
        right = conventional_term(sem, formula.right.text)
        return "(" + left + _REL.get(formula.op, " " + formula.op + " ") + right + ")"
    if isinstance(formula, Quant):
        parts = []
        for binder in formula.binders:
            var = conventional_term(sem, binder.var.text)
            phrase = f"{_QUANT[binder.kind]} {var}"
            if binder.guard_term is not None:
                guard = conventional_term(sem, binder.guard_term.text)
                phrase += f" in {guard}" if binder.guard_op == "∈" else f" contained in {guard}"
            parts.append(phrase)
        return ", ".join(parts) + ": " + _render(formula.body, sem)
    raise TypeError(f"unknown formula node {type(formula)!r}")


def render_conventional_expression(ast, semantics) -> str:
    """Render one formula AST as this discipline's conventional expression."""
    return _render(ast, semantics)
