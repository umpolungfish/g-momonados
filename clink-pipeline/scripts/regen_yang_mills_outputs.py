"""Regenerate the Yang-Mills unified outputs through the corrected pipeline.

The old Nov 21 artifacts hardcoded a "mathematical-physics realization" label
on every row regardless of the selected discipline. This driver selects
mathematical_physics explicitly, routes every entry through the current
OutputGenerator and conventional renderer, and rewrites both documents plus
the ig-docs copy of the conventional catalog.
"""

from __future__ import annotations

import os
import shutil
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

from clink_decomposition.core.input_processor import InputProcessor  # noqa: E402
from clink_decomposition.core.entry_builder import build_entry  # noqa: E402
from clink_decomposition.core.conventional import render_conventional_expression  # noqa: E402
from clink_decomposition.core.emit_lean import render_formula_expression  # noqa: E402
from clink_decomposition.core.models import MathematicalExpression  # noqa: E402
from clink_decomposition.core.semantics_registry import get_semantics  # noqa: E402
from clink_decomposition.output.generator import OutputGenerator  # noqa: E402

DISCIPLINE = "mathematical_physics"
ENTRIES = [
    "lattice_scaling", "lattice_observable", "gauge_invariance", "nonconstancy",
    "continuum_schwinger_functions", "schwinger_convergence", "positive_mass",
    "rotation_invariance", "permutation_symmetry", "reflection_positivity",
    "translation_invariance", "exponential_clustering", "non_gaussianity",
    "schwinger_normalization", "schwinger_function_bound",
    "reflection_kernel_hermiticity", "time_shift_intertwining", "os_hilbert_space",
    "vacuum_vector", "poincare_representation", "field_family", "field_covariance",
    "locality", "vacuum_cyclicity", "euclidean_time_semigroup",
    "semigroup_mass_gap", "continuum_yang_mills_mass_gap_witness",
]

processor = InputProcessor()
generator = OutputGenerator()
sem = get_semantics(DISCIPLINE)
if sem is None:
    raise SystemExit(f"no standalone semantics for {DISCIPLINE}")


def render_entry(name):
    nav = processor.process_entry(name, "both")
    expr = MathematicalExpression(
        conventional="", lean="", primitives_used=[], discipline=DISCIPLINE,
    )
    out = generator.generate(nav, expr)
    entry, asts = build_entry(nav)
    rows = []
    for fragment in entry["fragments"]:
        ast = asts[fragment["source"]]
        rows.append({
            "face": fragment.get("face", "cl8nk"),
            "primitive": fragment["primitive"],
            "glyph": fragment["glyph"],
            "source": fragment["source"],
            "promoted": fragment["promoted_atom"] or "unpromoted",
            "proximity": fragment["proximity"],
            "conventional": render_conventional_expression(ast, sem),
            "lean": render_formula_expression(fragment["source"], ast, sem),
        })
    return nav, out, rows


def main():
    decompositions = [
        "# Unified CL8NK/CL9NK mathematical-physics decompositions",
        "",
        "Generated from the CLINK catalog through the `--navigator both` "
        "pipeline with the `mathematical_physics` discipline selected explicitly. "
        "Each entry shares one resolved catalog tuple between both faces; "
        "`mathematical_physics` is one standalone discipline among 65 and is "
        "absent from decompositions that select another discipline.",
        "",
    ]
    conventional = [
        "# Unified Conventional Expressions for the Yang–Mills Mass-Gap Catalog",
        "",
        "Each section starts from the catalog statement and the exact tuple "
        "supplied to both CL8NK (FP) and CL9NK (EP). Its unified expression "
        "joins the conventional formulas selected by the two face-indexed "
        "outputs, each tagged with its originating face and tuple position.",
        "",
        "Because `mathematical_physics` is selected explicitly for this "
        "document, every expansion below belongs to that one standalone "
        "discipline. The same navigator formulas under a different discipline "
        "produce different conventional expressions and Lean statements.",
        "",
    ]
    for name in ENTRIES:
        nav, out, rows = render_entry(name)
        state = {"cl8nk": "CL8NK/FP", "cl9nk": "CL9NK/EP"}
        decompositions += [
            f"## {name}", "",
            f"`CLINK Tuple: {nav.clink_tuple}`", "",
            "📐 CONVENTIONAL MATHEMATICAL EXPRESSION",
            "--------------------------------------------------------------------------------",
            out.conventional_math, "",
            "🔷 LEAN CODE",
            "--------------------------------------------------------------------------------",
            "```lean", out.lean_code, "```", "",
        ]
        conventional += [
            f"## {name}", "",
            f"**Catalog statement:** {out.metadata.get('context', {}).get('description', nav.raw.get('description', ''))}",
            "",
            f"**Tuple supplied to both faces:** `{nav.clink_tuple}`", "",
            "**Unified conventional expression:**", "",
            "```text",
            " and ".join(f"E_{i + 1}" for i in range(len(rows))),
            "```", "",
        ]
        for i, row in enumerate(rows):
            label = state.get(row["face"], row["face"].upper())
            conventional += [
                f"### E_{i + 1}: {label} {row['primitive']}[{row['glyph']}]", "",
                "$$", row["source"], "$$", "",
                f"Face reading: {label} {row['primitive']}[{row['glyph']}] "
                f"({row['promoted']}; {row['proximity']}).", "",
                "<details>",
                f"<summary>Exact {DISCIPLINE} conventional expression and Lean statement</summary>",
                "",
                "```text", row["conventional"], "```", "",
                "```lean", row["lean"], "```", "",
                "</details>", "",
            ]
        print(f"regenerated {name}", flush=True)

    out_dir = os.path.join(HERE, "outputs")
    os.makedirs(out_dir, exist_ok=True)
    dec_path = os.path.join(out_dir, "yang_mills_mass_gap_unified_decompositions.md")
    conv_path = os.path.join(out_dir, "yang_mills_mass_gap_unified_conventional_expressions.md")
    with open(dec_path, "w") as handle:
        handle.write("\n".join(decompositions) + "\n")
    with open(conv_path, "w") as handle:
        handle.write("\n".join(conventional) + "\n")
    ig_path = ("/home/mrnob0dy666/imsgct/ig-docs/"
               "yang_mills_mass_gap_unified_conventional_expressions.md")
    if os.path.exists(os.path.dirname(ig_path)):
        shutil.copyfile(conv_path, ig_path)
        print(f"refreshed {ig_path}")
    print(f"wrote {dec_path}\nwrote {conv_path}")


if __name__ == "__main__":
    main()
