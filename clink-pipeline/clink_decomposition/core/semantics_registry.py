"""Resolve a formula translator for every registered discipline.

There are no family bases and no rebound carriers. Each discipline owns one
standalone semantics module in ``core/semantics_impl``; a discipline's carrier,
Lean term table and conventional vocabulary are its own. A missing module is
an error, not a request to borrow another discipline's language.
"""

from __future__ import annotations

import importlib
import os
import re

from .semantics import DisciplineSemantics, LawStatus

_IMPL_DIR = os.path.join(os.path.dirname(__file__), "semantics_impl")
_CLASS_RE = re.compile(r"^class\s+(\w+)\s*\(", re.M)


def _discover() -> dict[str, tuple[str, str]]:
    found = {}
    for filename in sorted(os.listdir(_IMPL_DIR)):
        if not filename.endswith(".py") or filename == "__init__.py":
            continue
        path = os.path.join(_IMPL_DIR, filename)
        text = open(path, encoding="utf-8").read()
        match = _CLASS_RE.search(text)
        if match is None:
            continue
        name = filename[:-3]
        found[name] = (name, match.group(1))
    return found


# name -> (module, class). Discovered from the live modules; never a fallback
# to a related discipline's language.
DIRECT = _discover()
_cache: dict[str, DisciplineSemantics] = {}


def _load_direct(name: str) -> DisciplineSemantics:
    module_name, class_name = DIRECT[name]
    module = importlib.import_module(
        f"clink_decomposition.core.semantics_impl.{module_name}")
    return getattr(module, class_name)()


def get_semantics(name: str):
    """Return this discipline's own translator, or None if it has none."""
    if name not in DIRECT:
        return None
    if name not in _cache:
        _cache[name] = _load_direct(name)
    return _cache[name]


def require_semantics(name: str) -> DisciplineSemantics:
    """Strict form: a registered discipline without its own module is an error."""
    sem = get_semantics(name)
    if sem is None:
        raise KeyError(f"{name}: no standalone discipline semantics module")
    return sem
