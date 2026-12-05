"""Pilot driver: emit the gravity entry's CLINK decomposition under each
pilot discipline's semantics, write one .lean file per discipline."""
import os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, "/home/mrnob0dy666/imsgct/imscribing_grammar")

from clink_decomposition.navigators import cl8nk_navigator as nav
from clink_decomposition.core import fragment_language as fl
from clink_decomposition.core.emit_lean import emit_lean_file, PRIMITIVES
from clink_decomposition.core.semantics_impl.lattice_theory import LatticeOverNat
from clink_decomposition.core.semantics_impl.operator_theory import OperatorTheory
from clink_decomposition.core.semantics_impl.geometric_topology import GeometricTopology

ENTRY = "gravity_as_a_fundamental_expression_of_fixed_point_winding"
DESCRIPTION = "gravity as a fundamental expression of fixed-point winding"
ENTRY_GLYPHS = ["𐑦", "𐑥", "𐑾", "𐑬", "𐑐", "𐑧", "𐑔", "𐑝", "⊙", "𐑫", "𐑙", "𐑭"]
ORGANISM = "CLINK L8 (Organism) — ⟨𐑦⋅𐑸⋅𐑾⋅𐑹⋅𐑐⋅𐑧⋅𐑲⋅𐑵⋅⊙⋅𐑫⋅𐑳⋅𐑟⟩ (from catalog)"
TIER = "O₂"
DISTANCE = 16901
PROMOTED = ["HOLOGRAPHIC_STATE", "LR_DUAL", "PHI_C", "ETERNAL_FIXEDPOINT", "ZWIND"]

DELTA_BY_PROX = {"match": None, "close": 500, "distant": 1000}


def build_entry():
    frags = []
    asts = {}
    for i, prim in enumerate(PRIMITIVES):
        glyph = ENTRY_GLYPHS[i]
        src, atom, prox = nav.CL8NK_FORMULAE[prim][glyph]
        asts[src] = fl.parse(src)
        frags.append(dict(primitive=prim, glyph=glyph, source=src,
                          proximity=prox, delta=DELTA_BY_PROX[prox]))
    return dict(name=ENTRY, navigator="cl8nk", tuple_glyphs=ENTRY_GLYPHS,
                organism_reference=ORGANISM, tier=TIER,
                distance_scaled=DISTANCE, promoted_atoms=PROMOTED,
                description=DESCRIPTION, fragments=frags), asts


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/tmp/clink_pilot"
    os.makedirs(out_dir, exist_ok=True)
    entry, asts = build_entry()
    disciplines = [LatticeOverNat(), OperatorTheory(), GeometricTopology()]
    for sem in disciplines:
        text = emit_lean_file(entry, sem, asts)
        path = os.path.join(out_dir, f"{sem.name}.lean")
        with open(path, "w") as f:
            f.write(text)
        print(f"wrote {path} ({len(text.splitlines())} lines)")


if __name__ == "__main__":
    main()
