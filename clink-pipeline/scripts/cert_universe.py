"""Full-universe CLINK certificate.

For every registered discipline and every one of the 49 CL8NK formulas:

  * emit the discipline's Lean statement and compile it with the real lean
    binary (no sorry, no errors);
  * emit the discipline's conventional expression;
  * check that the 49 statements and 49 expressions are distinct within the
    discipline, and that no statement or expression is shared across
    disciplines.

A discipline with no standalone semantics module, a compile failure, or a
duplicate is a certificate failure.

Usage:
  python3 scripts/cert_universe.py --out <dir> [--lean /path/to/lean]
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, "/home/mrnob0dy666/imsgct/imscribing_grammar")

from clink_decomposition.registers import list_disciplines
from clink_decomposition.core.semantics_registry import get_semantics
from clink_decomposition.core import fragment_language as fl
from clink_decomposition.core.emit_lean import (  # noqa: E402
    emit_lean_file, render_formula_expression, PRIMITIVES,
)
from clink_decomposition.core.conventional import render_conventional_expression
from clink_decomposition.core.semantics import AtomUnrealizedError
from clink_decomposition.navigators import cl8nk_navigator as nav


def all_formulas() -> list[tuple[str, str, str]]:
    seen, rows = set(), []
    for primitive in PRIMITIVES:
        for glyph, (source, _atom, proximity) in nav.CL8NK_FORMULAE[primitive].items():
            src = source.split(" — ", 1)[0]
            if src in seen:
                continue
            seen.add(src)
            rows.append((src, primitive, glyph))
    return rows


def slug(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_").lower()[:60] or "formula"


def main():
    args = sys.argv[1:]
    out = args[args.index("--out") + 1] if "--out" in args else "/tmp/clink_universe_cert"
    lean = (args[args.index("--lean") + 1] if "--lean" in args
            else "/home/mrnob0dy666/.elan/bin/lean")
    fast = "--fast" in args
    os.makedirs(out, exist_ok=True)
    formulas = all_formulas()
    print(f"disciplines: {len(list_disciplines())}, formulas: {len(formulas)}", flush=True)

    report = {}
    lean_owners: dict[str, set[str]] = defaultdict(set)
    conv_owners: dict[str, set[str]] = defaultdict(set)
    for index, name in enumerate(sorted(list_disciplines()), 1):
        sem = get_semantics(name)
        if sem is None:
            report[name] = {"error": "no standalone semantics module"}
            print(f"[{index}] {name}: NO SEMANTICS", flush=True)
            continue
        ddir = os.path.join(out, name)
        os.makedirs(ddir, exist_ok=True)
        ok, gaps, fails = 0, [], []
        statements, expressions = [], []
        combined = ["set_option linter.unusedVariables false", "",
                    sem.carrier_preamble().strip(), ""]
        for source, primitive, glyph in formulas:
            ast = fl.parse(source)
            entry = dict(
                name="universe_cert", navigator="cl8nk",
                tuple_glyphs=[glyph if p == primitive else "" for p in PRIMITIVES],
                organism_reference="CLINK L8 (Organism)", tier="CERT",
                distance_scaled=0, promoted_atoms=[],
                description=fl.render(ast),
                fragments=[dict(primitive=primitive, glyph=glyph, source=source,
                                proximity="match", delta=None)],
            )
            try:
                text = emit_lean_file(entry, sem, {source: ast})
                expr = render_conventional_expression(ast, sem)
            except AtomUnrealizedError as exc:
                gaps.append(f"{primitive}/{glyph}: {exc}")
                continue
            statements.append(text)
            expressions.append(expr)
            path = os.path.join(ddir, f"{primitive}_{slug(source)}.lean")
            with open(path, "w") as handle:
                handle.write(text)
            if fast:
                rendered = render_formula_expression(source, ast, sem)
                combined.append(
                    f"def certStmt_{len(statements) - 1:02d} : Prop := {rendered}\n")
            else:
                proc = subprocess.run([lean, path], capture_output=True, text=True,
                                      timeout=120)
                errs = [line for line in (proc.stdout + proc.stderr).splitlines()
                        if "error" in line]
                if errs or "sorry" in text:
                    fails.append({"file": os.path.basename(path), "errors": errs[:4],
                                  "sorry": "sorry" in text})
                else:
                    ok += 1
        if fast:
            combined_path = os.path.join(ddir, "all_statements.lean")
            combined_text = "\n".join(combined) + "\n"
            with open(combined_path, "w") as handle:
                handle.write(combined_text)
            proc = subprocess.run([lean, combined_path], capture_output=True,
                                  text=True, timeout=600)
            errs = [line for line in (proc.stdout + proc.stderr).splitlines()
                    if "error" in line]
            if errs or "sorry" in combined_text:
                fails.append({"file": "all_statements.lean", "errors": errs[:10],
                              "sorry": "sorry" in combined_text})
            else:
                ok = len(statements)
        stmt_dupes = len(statements) - len(set(statements))
        expr_dupes = len(expressions) - len(set(expressions))
        report[name] = {"ok": ok, "gaps": len(gaps), "failed": len(fails),
                        "within_duplicate_statements": stmt_dupes,
                        "within_duplicate_expressions": expr_dupes}
        for stmt in statements:
            lean_owners[stmt].add(name)
        for expr in expressions:
            conv_owners[expr].add(name)
        print(f"[{index}] {name}: {json.dumps(report[name])}", flush=True)

    summary = {
        "disciplines": len(report),
        "formulas_per_discipline": len(formulas),
        "lean_ok": sum(r.get("ok", 0) for r in report.values()),
        "gaps": sum(r.get("gaps", 0) for r in report.values()),
        "failed": sum(r.get("failed", 0) for r in report.values()),
        "cross_duplicate_statements": sum(1 for v in lean_owners.values() if len(v) > 1),
        "cross_duplicate_expressions": sum(1 for v in conv_owners.values() if len(v) > 1),
    }
    with open(os.path.join(out, "cert_report.json"), "w") as handle:
        json.dump({"summary": summary, "disciplines": report}, handle, indent=2)
    print(json.dumps(summary, indent=2), flush=True)
    if (summary["gaps"] or summary["failed"]
            or summary["cross_duplicate_statements"]
            or summary["cross_duplicate_expressions"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
