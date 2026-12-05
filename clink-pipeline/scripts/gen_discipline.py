"""Discipline-semantics generator.

Assembles a new `semantics_impl/<name>.py` module from a spec. The glue code
(Translator-facing realization methods) is carried over verbatim from
set_theory.py with the namespace substituted; the spec supplies every
discipline-specific datum: docstring, carrier Lean preamble, term-override
table, variable types, fragment hints, and the law table.

The carrier must define, under `namespace <NS>`:
  - the dominant type abbrev (spec `tag_abbrev`), e.g. `Set`, `Mor`, `Form`
  - the canonical vocabulary the term defaults and glue reference after
    `SetW.` substitution: Univ, limVal, bitset, z2set, scale0, opNeg, brac,
    sim, muchgt, muchlt, opLE, memb, subS, selfmodel, rank, norm, ihbarOp,
    grpG, shiftUp, ... (the full default term table's target names).

Usage:
  python3 scripts/gen_discipline.py <spec_module>            # write module
  python3 scripts/gen_discipline.py --selftest               # round-trip test
  python3 scripts/gen_discipline.py <spec_module> --register # + emit_entry.py

A spec module defines SPEC with keys:
  name, class_name, ns, tag_abbrev, doc, carrier,
  term_overrides (dict term -> lean fragment), vartypes (dict), hints (dict),
  laws (list of (law, status, statement, proof, witness_or_empty)).
Term defaults are the set_theory table with `SetW.` -> `<ns>.`; each override
replaces that default reading for this discipline.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

SET_THEORY = os.path.join(
    HERE, "clink_decomposition", "core", "semantics_impl", "set_theory.py")


def load_module(path: str):
    import importlib.util
    spec = importlib.util.spec_from_file_location("clink_gen_spec", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _extract_glue() -> tuple:
    """Return (glue_pre, glue_post) from set_theory.py: the class-body code
    between carrier_preamble and _HINTS, and from fragment_hints to EOF."""
    src = open(SET_THEORY).read()
    i_pre = src.index("    def realize_term")
    i_hint = src.index("    _HINTS = {")
    i_post = src.index("    def fragment_hints")
    glue_pre = src[i_pre:i_hint]
    glue_post = src[i_post:]
    return glue_pre, glue_post


def _laws_method(laws) -> str:
    out = ["    def law_status(self, law: str) -> LawStatus:\n"]
    for law, status, statement, proof, witness in laws:
        out.append(f'        if law == "{law}":\n')
        if status == "fails":
            out.append('            return LawStatus("fails",\n')
            out.append(f'                statement={statement!r},\n')
            out.append(f'                witness={witness!r})\n')
        elif status == "conditional":
            out.append('            return LawStatus("conditional",\n')
            out.append(f'                statement={statement!r},\n')
            out.append(f'                statement_proof={proof!r})\n')
        else:
            out.append('            return LawStatus("theorem",\n')
            out.append(f'                statement={statement!r},\n')
            out.append(f'                statement_proof={proof!r})\n')
    tail = ("        raise KeyError(f\"{self.name}: unknown law {law!r}\")\n")
    out.append(tail)
    return "".join(out)


def assemble(spec) -> str:
    ns = spec["ns"]
    tag = f"{ns}.{spec['tag_abbrev']}"
    doc = spec["doc"].strip("\n")

    # term defaults: set_theory's table with namespace substitution
    st = open(SET_THEORY).read()
    m = re.search(r"TERM_TABLE = \{\n(.*?)\n\}\n", st, re.S)
    body = m.group(1)
    body = body.replace("SetW.", f"{ns}.")
    body = body.replace(f"\"{ns}.Set\"", f'"{tag}"')
    # apply the spec's overrides on top of the NS-substituted defaults
    import ast as _ast
    tt = eval("{" + body + "}", {}, {})
    for t_key, t_val in spec.get("term_overrides", {}).items():
        tt[t_key] = t_val
    rendered = ",\n".join(f"    {k!r}: {v!r}" for k, v in tt.items())
    term_table = "TERM_TABLE = {\n" + rendered + ",\n}\n"

    glue_pre, glue_post = _extract_glue()
    glue_pre = glue_pre.replace("SetW.", f"{ns}.")
    glue_pre = glue_pre.replace(f'"{ns}.Set"', f'"{tag}"')
    glue_post = glue_post.replace("SetW.", f"{ns}.")
    glue_post = glue_post.replace(f'"{ns}.Set"', f'"{tag}"')

    hints_body = "    _HINTS = {\n"
    for key, hint in spec["hints"].items():
        parts = []
        if "terms" in hint:
            t = ", ".join(f"{tier!r}: {tval!r}" for tier, tval in hint["terms"].items())
            parts.append(f'"terms": {{{t}}}')
        if "var_types" in hint:
            v = ", ".join(f"{vkey!r}: {vval!r}" for vkey, vval in hint["var_types"].items())
            parts.append(f'"var_types": {{{v}}}')
        hints_body += f"        {key!r}: {{{', '.join(parts)}}},\n"
    hints_body += "    }\n"

    vt = ",\n".join(f'    "{vkey}": "{vval}"' for vkey, vval in spec["vartypes"].items())
    vartypes = "VARTYPES = {\n" + vt + ",\n}\n"

    parts = [
        '"""\n' + doc + '\n"""\n\n',
        "from typing import Optional\n\n",
        "from ..semantics import DisciplineSemantics, LawStatus\n\n\n",
        term_table, "\n", vartypes, "\n",
        f"class {spec['class_name']}(DisciplineSemantics):\n",
        f'    name = "{spec["name"]}"\n\n',
        '    def carrier_preamble(self) -> str:\n',
        '        return """\n\n',
        spec["carrier"].strip("\n"),
        '\n"""\n\n',
        "    var_types = VARTYPES\n\n",
        glue_pre, "\n",
        hints_body, "\n",
        glue_post.rstrip("\n"), "\n",
    ]
    # insert the spec's law table in place of set_theory's (drop the old one)
    out = "".join(parts)
    i = out.index("    def law_status")
    j = out.index('        raise KeyError(f"{self.name}: unknown law {law!r}")')
    j = out.index("\n", j) + 1
    head, tail = out[:i], out[j:]
    return head + _laws_method(spec["laws"]) + tail


def register(name: str, class_name: str) -> None:
    emit = os.path.join(HERE, "scripts", "emit_entry.py")
    src = open(emit).read()
    line = f'        "{name}": "{name}.{class_name}",\n'
    if line in src:
        return
    anchor = '    modpath = {\n'
    idx = src.index(anchor) + len(anchor)
    src = src[:idx] + line + src[idx:]
    open(emit, "w").write(src)


def selftest() -> int:
    """Round-trip: reassemble set_theory from its own live data and diff."""
    sys.path.insert(0, HERE)
    from clink_decomposition.core.semantics_impl import set_theory as st

    laws = [
        ("conjunction_comm", "theorem",
         "∀ (a b : Prop), a ∧ b ↔ b ∧ a",
         "fun a b => ⟨fun h => ⟨h.right, h.left⟩, fun h => ⟨h.right, h.left⟩⟩", ""),
        ("conjunction_assoc", "theorem",
         "∀ (a b c : Prop), (a ∧ b) ∧ c ↔ a ∧ (b ∧ c)",
         "fun a b c => ⟨fun h => ⟨h.1.1, h.1.2, h.2⟩, "
         "fun h => ⟨⟨h.1, h.2.1⟩, h.2.2⟩⟩", ""),
        ("frobenius_mu_odelta", "theorem",
         "∀ (s : SetW.Set), SetW.norm s = s",
         "fun s => funext fun n => by simp [SetW.norm, SetW.unionS, or_self]", ""),
        ("excluded_middle", "theorem",
         "∀ (p : Prop), p ∨ ¬p",
         "fun p => Classical.em p", ""),
        ("double_negation", "theorem",
         "∀ (p : Prop), ¬¬p → p",
         "fun p h => Classical.byContradiction fun hn => h hn", ""),
    ]
    inst = st.SetTheory()
    spec = dict(
        name="set_theory", class_name="SetTheory", ns="SetW",
        tag_abbrev="Set",
        doc=(st.__doc__ or "").strip("\n"),
        carrier=inst.carrier_preamble().strip("\n"),
        term_overrides={}, vartypes=st.VARTYPES,
        hints=st.SetTheory._HINTS, laws=laws,
    )
    import ast as _ast
    out = assemble(spec)
    orig = open(SET_THEORY).read()
    no, ng = _ast.parse(orig).body, _ast.parse(out).body
    if len(no) == len(ng) and all(_ast.dump(a) == _ast.dump(b) for a, b in zip(no, ng)):
        print("selftest: AST round-trip OK")
        return 0
    for k, (a, b) in enumerate(zip(no, ng)):
        ka = a.name if isinstance(a, (_ast.FunctionDef, _ast.ClassDef)) \
            else (a.targets[0].id if isinstance(a, _ast.Assign)
                  and isinstance(a.targets[0], _ast.Name) else _ast.dump(a)[:40])
        if _ast.dump(a) != _ast.dump(b):
            print(f"selftest: differs at top-level node {k} ({ka!r})")
            if isinstance(a, _ast.Assign) and isinstance(a.targets[0], _ast.Name):
                va = _ast.literal_eval(a.value) if isinstance(
                    a.value, (_ast.Dict, _ast.Constant)) else None
                print("  (compare the dict semantics, not the dump)")
            return 1
    print(f"selftest: node count differs: orig {len(no)} vs gen {len(ng)}")
    return 1


def main():
    args = sys.argv[1:]
    if "--selftest" in args:
        sys.exit(selftest())
    if not args:
        print(__doc__)
        sys.exit(2)
    spec_path = args[0]
    spec_mod = load_module(spec_path)
    spec = spec_mod.SPEC
    text = assemble(spec)
    out_path = os.path.join(
        HERE, "clink_decomposition", "core", "semantics_impl",
        spec["name"] + ".py")
    with open(out_path, "w") as f:
        f.write(text)
    print(f"wrote {out_path}")
    if "--register" in args:
        register(spec["name"], spec["class_name"])
        print("registered in scripts/emit_entry.py")


if __name__ == "__main__":
    main()
