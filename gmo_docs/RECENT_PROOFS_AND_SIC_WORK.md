# Recent proofs and SIC work

Updated 5 December 2026. This note records the proof artifacts that G-mOMonadOS
can point to and the SIC work that is already present in the local engine. It
keeps a strict boundary between a Lean theorem proved in another repository, a
local Rust witness command, and a conditional statement.

## 1. Yang-Mills: the five-stage proof spine

The 4D `SU(N)` existence and strict mass-gap proof is now presented as one linear
derivation. The canonical reading and build entry is
`yang-mills-lean4/Imscribing/YangMills/MainProof.lean`, with aliases in stage
order:

1. `Stage 1`: 4D `SU(N)` lattice foundation, Wilson measure, reflection positivity.
2. `Stage 2`: Feshbach-Schur gap, contraction-to-gap, Wilson transfer gap `Δ > 0`.
3. `Stage 3`: temporal coarse-graining, `n₀(Δ) = ⌈κ/Δ⌉ + 1`, `q_4D = (27/52)²`, and `Δ_weld/Δ → 1` as `Δ → 0⁺`.
4. `Stage 4`: thermodynamic and smeared continuum limit, `S_inf`.
5. `Stage 5`: OS reconstruction, generator coercivity, smeared Wightman theory.

The headline declaration is:

```lean
Imscribing.YangMills.BalabanRGMaster.clay_yang_mills_master_discharge
  (N : ℕ) (hN : 2 ≤ N)
  (B : BalabanWeakCouplingCore N hN)
  (C_core : OSAnalyticCore (toConcreteBalabanTarget B)) :
  ∃ Q : WightmanQFT4D, HasYangMillsUVScaling N Q ∧ HasStrictMassGap Q B.Δ
```

`HasYangMillsUVScaling` carries `IsNonTrivialSeparatedQFT`, so the separated
two-point function is nonzero on disjoint compact supports. `B` and `C_core` are
explicit arguments. Finite realizations and auxiliary closures are in
`yang-mills-lean4/Imscribing/YangMills/ValidationAppendix.lean`. The generated
audit table has 278 declarations; the full build reports 8123 jobs.

The local `ym` REPL command prints a Belnap/IMASM bridge witness
(`src/repl.rs::print_ym`). It is not the Lean theorem above and does not replace
the external proof.

## 2. Stark resolution and Hilbert XII at d = 2048

The manuscript `ig-docs/000_MANUSCRIPTS/StarkTheorem.tex` proves the rank-one
abelian Stark theorem for `F = ℚ(√4190205)` and records the master declaration
`Imscribing.Millennium.StarkResolution.stark_master_closure_unconditional`. Its
five unconditional conjuncts are:

- exact unit invariants for `ε = (2047 + √D)/2`, `D = 4190205`;
- Gauss sum `τ(χ) = +√D`;
- analytic Stark identity `L'(0, χ) = 64 log ε`;
- abelian splitting field `E = ℚ(√2045, √2049)` with Galois group Klein four;
- unconditional multilattice orbit cardinality `4^11 = d²` at `d = 2048`.

The Weyl-Heisenberg realization of that orbit as a SIC-POVM of `d²` equiangular
vectors is stated conditionally on the mixed-signature Stark conjecture. The
orbit cardinality and the Stark identities are not conditional.

Local entry points: `d2048 verify`, `d2048 exact`, `d2048 c32`, and
`stark-geometer`. These report the resident arithmetic and conductor data; they
do not recompile the external Lean proof.

## 3. SIC work

### Dimension four and the ququart path

The hosted ququart register carries all sixteen SIC projector masses.
`FixedQuquartSic::exact_gram_from_masses` performs fraction-free inversion of
the fixed-point projector frame and checks every mass exactly against the
recovered Gram. The reconstruction certificate is available through
`sic-tool gram-reconstruct`. The analytic zeta pairings are
`5/4 = 1 - 3ζ(-1)` and `-1/16 = (3/4)ζ(-1)`, with `ζ(-1) = -1/12`.

### Dimension twelve

The `d12` path records five pillars: phase-tower collapse 3 to 1 generators,
magnitude square-class group `K₁₆` of rank 5, 31-orbit Galois structure with all
143 existence-grade overlaps ring-exact, the dual-link identification, and
Belnap SIC unconditional existence in the `2ⁿ` multilattice. The Uroboraeus
manuscript also states an unconditional `d = 12` SIC-POVM existence proof via a
2048-dimensional exact existence ring on a ramified `S`-unit double cover.

### Canonical dual frame

`ig-docs/000_MANUSCRIPTS/DualFrameMajor.tex` proves the universal SIC dual frame
and Born matrix `Φ_SIC = d G_d⁻¹`, Welch-tight overlap `1/(d+1)`, exact
depolarizing residue cancellation, and explicit readout automata at `d = 2, 4,
12`. The special symmetric dagger-Frobenius algebra is a theorem of the SIC
data, not an imposed structure.

### Dimension 2048

The conductor at `d = 2048` collapses to `(16³)∞₁` with degree `2²¹` over
`F_d`. The multilattice SIC orbit has full cardinality `4¹¹`. SIC-POVM
realization remains conditional as stated in section 2.

## 4. Uroboraeus and CL8NK/CL9NK

`ig-docs/000_MANUSCRIPTS/UROBORAEUS.tex` identifies two canonical operator
states, `CL8NK` (critical fixed point) and `CL9NK` (exceptional point), and their
cyclic synthesis. The local pipeline supports the combined read:

```bash
./clink-pipeline/clink_decompose.py clink_l8 --both-faces --discipline mathematical_physics
```

`--both-faces` resolves one catalog entry once and passes the same exact tuple
to both faces. The decomposition runs once over the combined fragment set, and
the report preserves the shared source tuple, each face's reference and
promotions, proximity data, and exact register expressions in console and Lean
output. The integration was added in commit `12a2335f` on `main`.

The Uroboraeus Lean bundle is indexed in
`ig-docs/Uroboraeus_FORMALIZATION_STATUS.md`. It distinguishes proved carrier,
gauge, spectral, and concrete CAR/Fock results from explicit construction
targets such as a full complex projective SIC family and Spin(10) group
exponentiation.

## 5. Verification map

| Claim | Source of truth |
|:--|:--|
| Yang-Mills main theorem | `yang-mills-lean4/Imscribing/YangMills/MainProof.lean` |
| Yang-Mills benchmarks | `yang-mills-lean4/Imscribing/YangMills/ValidationAppendix.lean` |
| Stark at d = 2048 | `ig-docs/000_MANUSCRIPTS/StarkTheorem.tex`, `STARK_UNCONDITIONAL_WRITEUP.md` |
| SIC dual frame | `ig-docs/000_MANUSCRIPTS/DualFrameMajor.tex` |
| Uroboraeus | `ig-docs/000_MANUSCRIPTS/UROBORAEUS.tex`, `Uroboraeus_FORMALIZATION_STATUS.md` |
| Local SIC engine | `src/d12_sic.rs`, `src/d2048_sic.rs`, `src/d2048_exact_sic.rs`, `src/sic_povm.rs` |
| Local CL8NK/CL9NK navigation | `clink-pipeline/clink_decompose.py`, `clink-pipeline/clink_decomposition/core/input_processor.py` |
