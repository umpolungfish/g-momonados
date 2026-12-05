# clink-decomposition

The installable CLINK decomposition pipeline. One command, one package:

```
clink-decompose <exact-catalog-entry> [--navigator cl8nk|cl9nk|both] [--discipline <name>] [--validate] [--output console|json|md|tex|lean] [--output-dir DIR]
```

Pipeline:

```
Entry -CL8|9NK-> logical connectives -decompose-> conventional expressions + Lean 4
```

An entry is resolved **exactly** (catalog name or declared alias); substring
guesses are rejected so a decomposition never silently binds a different
catalog tuple. With `--navigator both`, that one resolved tuple is passed to
the CL8NK (Critical Fixed-Point / FP) and CL9NK (Exceptional-Point / EP)
formula generators; neither face re-resolves the entry.

Each tuple glyph selects its navigator's exact logical formula from the
formula tables. CL9NK trailing glosses are labels, not formula syntax. There
are 49 distinct formulas. Each formula is then rendered **twice through the
one selected discipline**:

* as a conventional mathematical expression, from that discipline's
  conventional vocabulary; and
* as a Lean proposition, from that discipline's own carrier and semantic map.

## Disciplines are standalone

There are 65 registered disciplines. Each owns a self-contained semantics
module in `clink_decomposition/core/semantics_impl/` with its own Lean
namespace, carrier definitions, Lean term table, conventional vocabulary and
law table. No discipline rebinds, inherits from, or falls back to another
discipline's language: `semantics_registry` has no family bases. A discipline
without its own module is an error, never a shared substitute.

Every discipline renders all 49 formulas, giving **49 unique Lean statements
and 49 unique conventional expressions per discipline**: 3,185 of each across
the 65 disciplines. Within a discipline the statements are distinct because
the formulas differ; across disciplines they are distinct because each
carrier, term table and vocabulary is its own.

The emitted Lean scaffold is entry-derived and sorry-free, and needs only a
stock `lean` binary (no Mathlib). Conventional expressions and Lean statements
are emitted together; neither is a placeholder for the other.

## Certification

The full-universe instrument walks every discipline × every formula, compiles
each Lean statement with the real binary, and checks within- and
cross-discipline distinctness of both renderings:

```
python3 scripts/cert_universe.py --fast --out measurements/clink_universe_<date>
```

`--fast` compiles one combined file per discipline (carrier once, all 49
statements); without it, each statement is compiled in its own `lean` process.
Report: `cert_report.json` (per-discipline ok/gaps/failed and duplicate
counts) plus one `.lean` file per statement. Latest result: 3185/3185
statements compile, zero duplicate statements or expressions.

## Refresh and install

Vendored navigators come from the live `imscribing_grammar` tree:

```
python3 -m clink_decomposition.navigators.sync_navigators
```

Regenerate the standalone discipline modules and conventional vocabularies
(note: this overwrites generated semantics modules):

```
python3 scripts/gen_universe.py --patch-all
python3 scripts/gen_universe.py --conventional-tables
```

Install:

```
pip install .
```
