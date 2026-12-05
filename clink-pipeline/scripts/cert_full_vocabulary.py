"""Full-vocabulary certification driver.

For each registered discipline, walk EVERY glyph of every CL8NK primitive
(all 49 unique navigator formulas, not just one entry's 12 choices), emit
one Lean file per formula with that discipline's carrier, and compile each
file with the real Lean binary. Expected: zero errors, zero sorry, anywhere.

Usage:
  python3 scripts/cert_full_vocabulary.py --out <dir> [--disciplines a,b,c]
                 [--lean /path/to/lean]
"""
import sys, os, re, subprocess, json

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "scripts"))
sys.path.insert(0, "/home/mrnob0dy666/imsgct/imscribing_grammar")

from clink_decomposition.navigators import cl8nk_navigator as nav
from clink_decomposition.core import fragment_language as fl
from clink_decomposition.core.emit_lean import emit_lean_file, PRIMITIVES
from clink_decomposition.core.semantics import AtomUnrealizedError
from emit_entry import get_semantics, DELTA_BY_PROX


def slug(text: str) -> str:
    keep = re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_").lower()
    return keep[:60] or "formula"


def main():
    args = sys.argv[1:]
    out_dir = args[args.index("--out") + 1] if "--out" in args else "/tmp/clink_cert"
    if "--disciplines" in args:
        disciplines = args[args.index("--disciplines") + 1].split(",")
    else:
        disciplines = ["lattice_theory", "operator_theory", "geometric_topology"]
    lean_bin = args[args.index("--lean") + 1] if "--lean" in args \
        else "/home/mrnob0dy666/.elan/bin/lean"
    os.makedirs(out_dir, exist_ok=True)

    # Collect every unique formula source once, with a representative
    # (primitive, glyph, proximity) triple.
    by_src = {}
    for prim in PRIMITIVES:
        for glyph, (src, atom, prox) in nav.CL8NK_FORMULAE[prim].items():
            by_src.setdefault(src, (prim, glyph, prox))
    print(f"formulas under test: {len(by_src)}")

    report = {}
    for dname in disciplines:
        sem = get_semantics(dname)
        if sem is None:
            print(f"{dname}: no semantics registered")
            continue
        ddir = os.path.join(out_dir, dname)
        os.makedirs(ddir, exist_ok=True)
        gaps, fails, ok = [], [], 0
        for src, (prim, glyph, prox) in sorted(by_src.items()):
            entry = dict(
                name="vocab_cert",
                navigator="cl8nk",
                tuple_glyphs=[glyph if p == prim else "" for p in PRIMITIVES],
                organism_reference="CLINK L8 (Organism)",
                tier="CERT",
                distance_scaled=0,
                promoted_atoms=[],
                description=fl.render(fl.parse(src)),
                fragments=[dict(primitive=prim, glyph=glyph, source=src,
                                proximity=prox, delta=DELTA_BY_PROX[prox])],
            )
            asts = {src: fl.parse(src)}
            try:
                text = emit_lean_file(entry, sem, asts)
            except AtomUnrealizedError as e:
                gaps.append(f"{prim}/{glyph}: {e}")
                continue
            path = os.path.join(ddir, f"{prim}_{slug(src)}.lean")
            with open(path, "w") as f:
                f.write(text)
            proc = subprocess.run([lean_bin, path], capture_output=True, text=True,
                                  timeout=120)
            errs = [l for l in (proc.stdout + proc.stderr).splitlines() if "error" in l]
            if errs or "sorry" in text:
                fails.append({"file": path, "errors": errs[:4],
                              "sorry": "sorry" in text})
            else:
                ok += 1
        report[dname] = {"ok": ok, "gaps": len(gaps), "failed": len(fails)}
        print(json.dumps({dname: report[dname]}, indent=2))
        if gaps:
            print(f"  gaps:\n   " + "\n   ".join(gaps[:8]))
        for fail in fails:
            print(f"  FAIL {os.path.basename(fail['file'])}")
            for e in fail["errors"]:
                print(f"    {e}")
    with open(os.path.join(out_dir, "cert_report.json"), "w") as f:
        json.dump(report, f, indent=2)


if __name__ == "__main__":
    main()
