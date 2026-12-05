"""Fast regression check for discipline isolation and the output-wiring fixes.

No Lean compilation here (that is scripts/cert_universe.py's job). This checks:

  * every registered discipline has its own semantics module and class;
  * no semantics class inherits from another discipline's semantics class;
  * one entry under one discipline emits that discipline's renderings only;
  * 49 distinct Lean statements and conventional expressions per discipline,
    with no duplicates across disciplines;
  * exact catalog resolution rejects substring guesses.

Usage: python3 scripts/check_discipline_isolation.py
"""

from __future__ import annotations

import inspect
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

from clink_decomposition.registers import list_disciplines  # noqa: E402
from clink_decomposition.core.semantics import DisciplineSemantics  # noqa: E402
from clink_decomposition.core.semantics_registry import DIRECT, get_semantics  # noqa: E402
from clink_decomposition.core import fragment_language as fl  # noqa: E402
from clink_decomposition.core.emit_lean import (  # noqa: E402
    PRIMITIVES, render_formula_expression,
)
from clink_decomposition.core.conventional import render_conventional_expression  # noqa: E402
from clink_decomposition.core.input_processor import InputProcessor  # noqa: E402
from clink_decomposition.navigators import cl8nk_navigator as nav  # noqa: E402
from clink_decomposition.output.generator import OutputGenerator  # noqa: E402
from clink_decomposition.core.models import MathematicalExpression  # noqa: E402


def formulas():
    seen, out = set(), []
    for primitive in PRIMITIVES:
        for source, _atom, _prox in nav.CL8NK_FORMULAE[primitive].values():
            source = source.split(" — ", 1)[0]
            if source not in seen:
                seen.add(source)
                out.append(source)
    return out


def main():
    disciplines = sorted(list_disciplines())
    assert len(disciplines) == 65, len(disciplines)
    for name in disciplines:
        assert name in DIRECT, f"{name}: no standalone semantics module"
        sem = get_semantics(name)
        for base in inspect.getmro(type(sem))[1:]:
            assert base is DisciplineSemantics or not issubclass(
                base, DisciplineSemantics
            ), f"{name} rebounds from {base.__name__}"

    stmt_owners = defaultdict(set)
    expr_owners = defaultdict(set)
    for name in disciplines:
        sem = get_semantics(name)
        statements, expressions = [], []
        for source in formulas():
            ast = fl.parse(source)
            statements.append(render_formula_expression(source, ast, sem))
            expressions.append(render_conventional_expression(ast, sem))
        assert len(set(statements)) == 49, f"{name}: duplicate Lean statements"
        assert len(set(expressions)) == 49, f"{name}: duplicate conventional expressions"
        for stmt in statements:
            stmt_owners[stmt].add(name)
        for expr in expressions:
            expr_owners[expr].add(name)
    assert all(len(v) == 1 for v in stmt_owners.values()), "cross-discipline Lean duplicate"
    assert all(len(v) == 1 for v in expr_owners.values()), "cross-discipline conventional duplicate"

    processor = InputProcessor()
    try:
        processor.process_entry("torque", "cl8nk")
    except RuntimeError as exc:
        assert "not an exact catalog entry" in str(exc), str(exc)
    else:
        raise AssertionError("substring entry guess was accepted")

    out = processor.process_entry("clink_l8", "cl8nk")
    expr = MathematicalExpression(
        conventional="", lean="", primitives_used=[], discipline="graph_theory",
    )
    result = OutputGenerator().generate(out, expr)
    assert "mathematical-physics realization" not in result.conventional_math
    assert "graph_theory realization" in result.conventional_math
    assert "GraphTh." in result.lean_code
    assert "MatPhys." not in result.lean_code

    print("OK: 65 standalone disciplines, 49+49 unique renderings each, "
          "exact resolution, no physics leak")


if __name__ == "__main__":
    main()
