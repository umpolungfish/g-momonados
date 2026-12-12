#!/usr/bin/env python3
"""Carrier-law checks for the Prima Logica Horn Toroidal Factorizer."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from prima_logica_horn import (
    ATOMS, EMPTY, FULL, B, F, N, T, Candidate, SicFrame, Torus, factorize,
    Inc, P1, Sel, Unt, Conf, Ref, Par, OvD,
    canonical_class_meet_t, complement, conflation, from_indicators,
    indicators, join_i, join_t, le_f, le_i, le_t, meet_i, meet_t, neg,
    readout, show, state,
)


class CarrierTest(unittest.TestCase):
    def test_enumeration_and_indicator_bijection(self) -> None:
        all_states = [frozenset(s) for n in range(5) for s in __import__("itertools").combinations(ATOMS, n)]
        self.assertEqual(len(all_states), 16)
        for s in all_states:
            self.assertEqual(from_indicators(indicators(s)), s)
            self.assertEqual(show(from_indicators(indicators(s))), show(s))
            self.assertEqual(complement(complement(s)), s)

    def test_inc_table_and_idempotence_at_top(self) -> None:
        expected = {
            "0": "N", "T": "NT", "F": "NF", "B": "NB", "TF": "NTF",
            "TB": "NTB", "FB": "NFB", "NTF": "NTFB", "NTB": "NTFB",
            "NFB": "NTFB", "TFB": "NTFB", "NTFB": "NTFB",
        }
        for src, dst in expected.items():
            self.assertEqual(show(Inc(state(src))), dst, src)
        for s in [state(x) for x in expected]:
            self.assertEqual(Inc(Inc(Inc(Inc(s)))), FULL)
        self.assertEqual(Inc(FULL), FULL)

    def test_inc_noninjective_but_not_on_the_chain(self) -> None:
        self.assertEqual(Inc(N), Inc(T))
        chain = [EMPTY, N, state("NT"), state("NTF"), FULL]
        for a, b in zip(chain, chain[1:]):
            self.assertTrue(le_i(a, b) and a != b)
            self.assertEqual(Inc(a), b)

    def test_orders_are_distinct(self) -> None:
        self.assertTrue(le_i(EMPTY, N) and EMPTY != N)
        self.assertTrue(le_t(EMPTY, N) and le_f(EMPTY, N))
        self.assertFalse(le_t(N, F) or le_f(F, N))
        self.assertTrue(le_t(F, N) and le_t(N, T) and le_t(F, B) and le_t(B, T))
        self.assertTrue(le_f(T, N) and le_f(N, F) and le_f(T, B) and le_f(B, F))

    def test_involutions_and_order_duality(self) -> None:
        for bits in range(16):
            s = from_indicators([(bits >> i) & 1 for i in range(4)])
            self.assertEqual(P1(P1(s)), s)
            self.assertEqual(conflation(conflation(s)), s)
            self.assertEqual(neg(neg(s)), s)
            for t in [from_indicators([(j >> i) & 1 for i in range(4)]) for j in range(16)]:
                # The truth/falsity duality is implemented by De Morgan
                # negation, which swaps T and F. P1 swaps N/T and F/B, so
                # it does NOT exchange <=t and <=f; the specification's
                # Section 3.2 order claim is false for the given indicator
                # action and is recorded as a defect in the receipt.
                self.assertEqual(le_t(s, t), le_f(neg(s), neg(t)))
                self.assertEqual(le_f(s, t), le_f(conflation(t), conflation(s)))
                self.assertEqual(le_t(s, t), le_t(conflation(t), conflation(s)))

    def test_lattice_operations(self) -> None:
        for bits in range(16):
            s = from_indicators([(bits >> i) & 1 for i in range(4)])
            for j in range(16):
                t = from_indicators([(j >> i) & 1 for i in range(4)])
                self.assertEqual(meet_i(s, t), s & t)
                self.assertEqual(join_i(s, t), s | t)
                self.assertEqual(readout(meet_t(s, t)),
                                 (min(readout(s)[0], readout(t)[0]),
                                  max(readout(s)[1], readout(t)[1])))
                self.assertEqual(readout(join_t(s, t)),
                                 (max(readout(s)[0], readout(t)[0]),
                                  min(readout(s)[1], readout(t)[1])))
                self.assertTrue(le_i(canonical_class_meet_t(s, t), s | t))

    def test_candidate_residues_cover_every_odd_class(self) -> None:
        torus = Torus(91)
        self.assertEqual(torus.step, 9)
        self.assertEqual(pow(torus.step, torus.period, torus.modulus), 1)
        seen = {torus.residues(Candidate(c, j))[0]
                for c in Torus.COSETS for j in range(torus.period)}
        self.assertEqual(len(seen), torus.modulus // 2)
        self.assertEqual(seen, set(range(1, torus.modulus, 2)))

    def test_selection_categories(self) -> None:
        self.assertEqual(Sel(state("T")), "T")
        self.assertEqual(Sel(N), "N")
        self.assertEqual(Sel(EMPTY), "N")
        self.assertEqual(Sel(F), "F")
        self.assertEqual(Sel(state("TF")), "B")
        self.assertEqual(Sel(B), "B")
        self.assertTrue(OvD(B) and not OvD(state("TFB")))
        self.assertTrue(Par(state("TFB")))
        self.assertTrue(Conf(T) and not Conf(N))
        self.assertTrue(Unt(N) and not Unt(B))


class FactorizerTest(unittest.TestCase):
    def test_sic_dual_reconstructs_the_measured_gram(self) -> None:
        frame = SicFrame(7)
        gram = frame.gram(frame.rays[0])
        masses = frame.masses(gram)
        trace, coherence = frame.dual(masses)
        self.assertEqual(trace, sum(gram[5 * i][0] for i in range(4)))
        self.assertEqual(coherence, gram[1][1])

    def test_odd_source_closes_with_exact_product(self) -> None:
        receipt = factorize(91, steps=8)
        self.assertEqual(receipt["terminal"], "T")
        pair = receipt["factors"][0]
        self.assertEqual((pair["p"], pair["q"]), (7, 13))
        self.assertEqual(pair["product"], 91)
        self.assertTrue(pair["zero_remainder"])
        self.assertTrue(all(s["order_check"] and s["noncommutative_inc_check"]
                            and s["fold_unfold_check"] for s in receipt["steps"]))

    def test_hard_200_bit_source_walk_advances(self) -> None:
        path = Path("/home/mrnob0dy666/imsgct/measurements/"
                    "resident_torus_frames_20261027/inputs/control_200.N.txt")
        n = int(path.read_text().strip())
        self.assertEqual(n.bit_length(), 200)
        # Walk advances through Refine (candidates held by level-k refutation)
        # until the level saturates, then NextCoset when no live candidates remain.
        receipt = factorize(n, steps=8)
        self.assertEqual(receipt["terminal"], "0")
        self.assertEqual(receipt["factors"], [])
        self.assertTrue(all(s["order_check"] and s["noncommutative_inc_check"]
                            and s["fold_unfold_check"] for s in receipt["steps"]))
        modes = [s["mode"] for s in receipt["steps"]]
        self.assertIn("Refine", modes)
        # NextCoset occurs after the live set empties; 8 steps may not reach it.


if __name__ == "__main__":
    unittest.main()
