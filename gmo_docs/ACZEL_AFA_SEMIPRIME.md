# Aczel AFA Hypersets and Semiprime Fixed Points

Module: `lean/AczelAFASemiprime.lean` (mirror of
`p4rakernel/p4ramill/Imscribing/Millennium/AczelAFASemiprime.lean`, the
canonical build vehicle).

## Verify

```sh
./scripts/afa_semiprime_check.sh     # lake env lean with the lakefile flags
# or, for the full olean build:
cd ../p4rakernel/p4ramill && lake build Imscribing.Millennium.AczelAFASemiprime
```

The module carries its own axiom audit (`#print axioms` for all nine main
theorems). Verified output: every theorem depends only on
[propext, Classical.choice, Quot.sound]; `selfGraph_bisim_descend` on none.
No sorry, no native_decide, no compiler trust beyond Lean's kernel.

## What is proved

- `PointedGraph`, `IsBisim`, `Bisimilar` (refl/symm/trans): Aczel's
  accessible pointed graphs and rooted bisimilarity as a setoid.
- `Hyperset := Quotient bisimSetoid`: the AFA universe.
- `graphMem_iff`: members of the class of a graph are exactly the classes
  of the subgraphs at successors of its root.
- `hyperset_coind`: the coinduction principle: if every member of `a` has a
  `Q`-related member of `b` and conversely, `Q a b` forces `a = b`.
- `solveFlat` + `mem_solveFlat` + `solveFlat_unique`: Aczel's Solution
  Lemma for flat systems `X_x = { X_y | sys x y }`, existence by the
  canonical graph, uniqueness by coinduction.
- `quineAtom` / `quineAtom_fixed`: the Quine atom Omega = {Omega} with its
  self-membership fixed point property.
- `factor_of_nontrivial_idempotent`: `e^2 = e (mod N)`, `0 < e < N`,
  `e != 1` gives `1 < gcd e N < N` (Bridge I, the CRT idempotent quartet
  `0, e_p, e_q, 1` corresponding to Belnap_4's `N, T, F, B`).
- `factor_of_nontrivial_sqrt_one`: `u^2 = 1 (mod N)`, `1 < u < N - 1`
  gives `1 < gcd (u - 1) N < N` (Bridge II, nontrivial square roots of
  unity; on (Z/NZ)^x these are the CRT Peirce arms).
- `peirceSplit` / `peirceFold` / `peirce_mu_comp_delta`: lossless split and
  rejoin for a complementary idempotent pair `e1 + e2 = 1 (mod N)`:
  fold after split recovers `x`, the `mu o delta = id` law.
- `Belnap4`, `arev`, `arev_involution`, `arev_fixed_iff`: Belnap_4 as
  `Finset Bool`; AREV (`not`-image) is an involution whose fixed points are
  exactly void `N = {}` and total `B = univ`, matching the SIXTEEN_3
  reading: leaving the Fix(AREV) diagonal into the singleton arms T or F
  is a nontrivial factor split, conjugation fixes 0 and 1 losslessly.
- `invSqSystem`, `unitGraph`, `oneUnit`, `negOneUnit`:
  `X_y = { X_x | x^2 = y }` on the units of `ZMod N` as a flat system
  (Bridge II as an AFA coalgebra).
- `factor_of_separated_sqrt_one`: a unit involution `u^2 = 1 (mod N)`
  whose inverse-squaring hyperset is separated from the hypersets of both
  `1` and `-1` strictly splits `N`. Separation from `-1` excludes `u = -1`
  (equal roots give equal graphs); separation from `1` excludes `u = 1`;
  so `u` is a nontrivial square root of unity and `gcd (u.val - 1) N` is a
  nontrivial factor. This is the 2-adic Sylow depth separation: bisimulation
  classes track `v2(p-1)` vs `v2(q-1)`.
- `selfSystem`, `selfGraph`, `selfGraph_bisim_descend`: deterministic
  maps as flat systems; bisimilarity of orbits descends along the dynamics
  (the formal kernel of the Pollard-rho reading, Bridge III).
- `rhoSystem`, `split_of_ambiguous_hit`: rho-cycles as flat systems and the
  SQUFOF midpoint interface: a half-period ambiguous form hit with
  `a | N`, `1 < a < N` exhibits the factorization (Bridge IV).

## IMASM pairing

The LFP side lives in `imasm_core` (`eval16` Kleene iteration from all-N on
`Reg16_3`); this module supplies the GFP side (coarsest bisimulation by
partition refinement, encoded as the quotient setoid). The pairing word
`⊢≻∈⊤⊥⊞∋⊡⊣` holds paradox B while the split is unresolved; dropping `⊞`
after a bisimulation collapse or `ROTAT^{l/2}` half-period hit gives the
pure factor split `⊢∈≻⊤≺⊥∋⊡⊣`, latched at `⊡`.
