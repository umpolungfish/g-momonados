"""Tests for dual-face / dual-tier validator repairs (Layer 2).

Runnable directly:  python3 test_validator_dualface.py
Loads validator.py by path so no package imports are needed.
"""
import importlib.util
import os
import unittest
from types import SimpleNamespace

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "clink_validator", os.path.join(_here, "validator.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
Validator = _mod.Validator

GLYPHS12 = ["𐑨", "𐑸", "𐑽", "𐑬", "𐑐", "𐑧", "𐑔", "𐑠", "⊙", "𐑖", "𐑕", "𐑭"]
FACE = "⟨" + "⋅".join(GLYPHS12) + "⟩"
DUAL = f"CL8NK: {FACE}\nCL9NK: {FACE}"
SYMS = ['⊢', '⊣', '≻', '≺', '⋈', '⊤', '∈', '∋', '⊙', '⊥', '⊞', '⊡']


def make_nav(tuple_str=DUAL, tier="CL8NK O₂ / CL9NK O₂", raw=None):
    return SimpleNamespace(
        clink_tuple=tuple_str,
        primitives=[object()] * 12,
        tier=tier,
        raw=raw if raw is not None else {},
    )


def good_raw():
    frags = []
    for i, sym in enumerate(SYMS):
        frags.append({
            "primitive": sym,
            "proximity": "match" if i % 3 else "distant",
            "promoted_atom": "BRIDGE_EXIST" if sym == "∈" else (
                "MOAT_BRIDGE_TYPE" if sym == "⊞" else None),
        })
    return {
        "tuple": {s: GLYPHS12[i] for i, s in enumerate(SYMS)},
        "formula_decomposition": {"per_primitive_fragments": frags},
        "promotions_needed": [{"primitive": "∈"}, {"primitive": "⊞"}],
        "structural_algebra": {"conflicts": []},
    }


class TestDualFace(unittest.TestCase):
    def setUp(self):
        self.v = Validator()
        self.expr = SimpleNamespace()

    def test_dual_face_structural_passes(self):
        r = self.v._check_structural(self.expr, make_nav())
        self.assertTrue(r.passed, r.message)

    def test_single_face_still_passes(self):
        r = self.v._check_structural(self.expr, make_nav(tuple_str=FACE, tier="O₁"))
        self.assertTrue(r.passed, r.message)

    def test_short_face_fails(self):
        short = "⟨" + "⋅".join(GLYPHS12[:11]) + "⟩"
        r = self.v._check_structural(self.expr, make_nav(tuple_str=short))
        self.assertFalse(r.passed)

    def test_dual_tier_passes(self):
        r = self.v._check_tier_assessment(self.expr, make_nav())
        self.assertTrue(r.passed, r.message)
        self.assertEqual(r.details["parsed"], {"CL8NK": "O₂", "CL9NK": "O₂"})

    def test_dual_tier_invalid_fails(self):
        r = self.v._check_tier_assessment(
            self.expr, make_nav(tier="CL8NK O₉ / CL9NK O₀"))
        self.assertFalse(r.passed)

    def test_tier_infinity_required_glyphs(self):
        glyphs = GLYPHS12.copy()
        glyphs[0] = "𐑹"
        glyphs[1] = "𐑫"
        glyphs[2] = "𐑭"
        face = "⟨" + "⋅".join(glyphs) + "⟩"
        ok = self.v._check_tier_assessment(
            self.expr, make_nav(tuple_str=face, tier="O_∞"))
        self.assertTrue(ok.passed, ok.message)
        bad = self.v._check_tier_assessment(
            self.expr, make_nav(tuple_str=FACE, tier="O_∞"))
        self.assertFalse(bad.passed)

    def test_type_consistency_good_raw_passes(self):
        r = self.v._check_type_consistency(self.expr, make_nav(raw=good_raw()))
        self.assertTrue(r.passed, r.message)

    def test_type_consistency_promoting_without_atom_fails(self):
        raw = good_raw()
        for f in raw["formula_decomposition"]["per_primitive_fragments"]:
            if f["primitive"] == "∈":
                f["promoted_atom"] = None
        r = self.v._check_type_consistency(self.expr, make_nav(raw=raw))
        self.assertFalse(r.passed)

    def test_type_consistency_bad_proximity_fails(self):
        raw = good_raw()
        raw["formula_decomposition"]["per_primitive_fragments"][0]["proximity"] = "far"
        r = self.v._check_type_consistency(self.expr, make_nav(raw=raw))
        self.assertFalse(r.passed)

    def test_type_consistency_pair_same_atom_fails(self):
        raw = good_raw()
        for f in raw["formula_decomposition"]["per_primitive_fragments"]:
            if f["primitive"] == "∋":
                f["promoted_atom"] = "BRIDGE_EXIST"
        r = self.v._check_type_consistency(self.expr, make_nav(raw=raw))
        self.assertFalse(r.passed)


if __name__ == "__main__":
    unittest.main(verbosity=2)
