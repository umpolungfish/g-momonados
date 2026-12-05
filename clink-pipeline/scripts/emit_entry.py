"""Generalized emission driver: emit any catalog entry's CLINK decomposition
under any registered semantics discipline.

Usage:
  python3 scripts/emit_entry.py --entry <name> --discipline <name> --out <dir>
  python3 scripts/emit_entry.py --sweep out_dir   # all entries x all disciplines

Entry glyphs and measured metadata come from the navigator via InputProcessor;
fragment sources come from the navigator's formula map.
"""
import os, sys, json

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, "/home/mrnob0dy666/imsgct/imscribing_grammar")

from clink_decomposition.core.input_processor import InputProcessor
from clink_decomposition.navigators import cl8nk_navigator, cl9nk_navigator
from clink_decomposition.core import fragment_language as fl
from clink_decomposition.core.emit_lean import emit_lean_file, PRIMITIVES
from clink_decomposition.core.semantics import AtomUnrealizedError
from clink_decomposition.core.semantics_registry import get_semantics as _get_semantics
from clink_decomposition.core.atom_catalog import logical_formula_key, logical_mapping_catalog
from clink_decomposition.registers import get_discipline

DELTA_BY_PROX = {"match": None, "close": 500, "distant": 1000}

_ip = InputProcessor()


def build_entry(name: str, navigator_name: str = "cl8nk"):
    if navigator_name == "cl8nk":
        nav = cl8nk_navigator
    elif navigator_name == "cl9nk":
        nav = cl9nk_navigator
    else:
        return None, f"unsupported navigator {navigator_name!r}"
    out = _ip.process_entry(name, navigator=navigator_name)
    formula_table = nav.CL8NK_FORMULAE if navigator_name == "cl8nk" \
        else nav.CL9NK_FORMULAE
    # glyph per primitive, in PRIMITIVES order
    glyph_by_prim = {}
    raw = out.raw.get("tuple", {}) if isinstance(out.raw, dict) else {}
    for prim in PRIMITIVES:
        g = raw.get(prim, "")
        glyph_by_prim[prim] = g

    frags = []
    asts = {}
    for i, prim in enumerate(PRIMITIVES):
        g = glyph_by_prim[prim]
        if not g or g not in formula_table[prim]:
            return None, f": entry has no glyph for primitive {prim!r} (got {g!r})"
        src, atom, prox = formula_table[prim][g]
        src = src.split(" — ", 1)[0] if navigator_name == "cl9nk" else src
        try:
            asts[src] = fl.parse(src)
        except SyntaxError as e:
            return None, f"parse error on {src!r}: {e}"
        frags.append(dict(primitive=prim, glyph=g, source=src,
                          promoted_atom=atom,
                          atom_key=logical_formula_key(navigator_name, prim, g),
                          proximity=prox, delta=DELTA_BY_PROX[prox]))

    tier = out.tier or "O₂"
    dist = out.distance
    dist_scaled = int(round(dist * 10000)) if dist else 0
    ref = None
    if isinstance(out.raw, dict):
        ref = out.raw.get("reference")
        ref = str(ref) if ref is not None else None
    entry = dict(
        name=name,
        navigator=navigator_name,
        tuple_glyphs=[glyph_by_prim[p] for p in PRIMITIVES],
        organism_reference=(ref or "CLINK L8 (Organism)"),
        tier=tier,
        distance_scaled=dist_scaled,
        promoted_atoms=list(out.promoted_atoms or []),
        description=name.replace("_", " "),
        fragments=frags,
    )
    return entry, None


def get_semantics(name: str):
    return _get_semantics(name)


def main():
    args = sys.argv[1:]
    if "--sweep" in args:
        out_dir = args[args.index("--sweep") + 1]
        entries = args[args.index("--entries") + 1].split(",") if "--entries" in args else None
        navigator_name = args[args.index("--navigator") + 1] if "--navigator" in args else "cl8nk"
        disciplines = args[args.index("--disciplines") + 1].split(",") if "--disciplines" in args else None
        if entries is None:
            entries = _ip.list_entries()
            if not entries:
                entries = [args[1]] if len(args) > 1 else []
        if disciplines is None:
            from clink_decomposition.registers import list_disciplines
            disciplines = list_disciplines()
        os.makedirs(out_dir, exist_ok=True)
        report = {"compiled": [], "coverage_gaps": {}, "entry_errors": {}}
        for ename in entries:
            entry, err = build_entry(ename, navigator_name)
            if entry is None:
                report["entry_errors"][ename] = err
                continue
            asts = {f["source"]: fl.parse(f["source"]) for f in entry["fragments"]}
            for dname in disciplines:
                sem = get_semantics(dname)
                if sem is None:
                    continue
                slug = f"{ename}_{dname}"
                try:
                    register = get_discipline(dname)
                    atom_map = register.logical_atom_mappings() if register else {}
                    missing = sorted(set(logical_mapping_catalog()) - set(atom_map))
                    if missing:
                        report["coverage_gaps"].setdefault(dname, []).append(
                            f"register lacks exact mappings for {len(missing)} terms: "
                            + ", ".join(missing[:8])
                        )
                        continue
                    text = emit_lean_file(entry, sem, asts, atom_map)
                except AtomUnrealizedError as e:
                    report["coverage_gaps"].setdefault(dname, []).append(str(e))
                    continue
                path = os.path.join(out_dir, f"{slug}.lean")
                with open(path, "w") as f:
                    f.write(text)
                report["compiled"].append(path)
        print(json.dumps(report, indent=2))
        return

    entry_name = args[args.index("--entry") + 1]
    navigator_name = args[args.index("--navigator") + 1] if "--navigator" in args else "cl8nk"
    out_dir = args[args.index("--out") + 1]
    discipline_list = args[args.index("--disciplines") + 1:] if "--disciplines" in args else \
        __import__("clink_decomposition.registers", fromlist=["list_disciplines"]).list_disciplines()
    os.makedirs(out_dir, exist_ok=True)
    entry, err = build_entry(entry_name, navigator_name)
    if entry is None:
        print("ERROR:", err)
        sys.exit(1)
    asts = {f["source"]: fl.parse(f["source"]) for f in entry["fragments"]}
    for dname in discipline_list:
        sem = get_semantics(dname)
        if sem is None:
            print(f"no semantics registered for {dname!r}")
            continue
        register = get_discipline(dname)
        atom_map = register.logical_atom_mappings() if register else {}
        missing = sorted(set(logical_mapping_catalog()) - set(atom_map))
        if missing:
            print(f"{dname}: register is missing {len(missing)} logical-term mappings")
            continue
        text = emit_lean_file(entry, sem, asts, atom_map)
        path = os.path.join(out_dir, f"{entry_name}_{dname}.lean")
        with open(path, "w") as f:
            f.write(text)
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
