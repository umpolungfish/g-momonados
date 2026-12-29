# Production hybrid LWE stack: execution receipt, 2026-12-14

Host tree: G-mOMonadOS. GPU: NVIDIA GeForce RTX 3060 (sm_86).
Lean: 4.36.0. fpylll is not installed in this environment; the solver
uses its internal LLL plus Schnorr-Euchner BKZ fallback throughout.

## Files

- `lwe_hybrid/gpu_lwe_hybrid_engine.cu`: generalized multi-arm CUDA
  engine, extern "C" shared library API. Claim pack encoding
  (N=1, F=2, T=4, B=8), as in the source text.
- `lwe_hybrid/liblwe_hybrid.so`: built with
  `nvcc -O3 -arch=sm_86 -shared -Xcompiler -fPIC
  gpu_lwe_hybrid_engine.cu -o liblwe_hybrid.so`. Exit 0, no diagnostics.
- `lwe_hybrid/lwe_hybrid_solver.py`: parameterized solver (split
  optimizer, full-pivot dual basis, BKZ/LLL, chunked GPU/CPU sweep,
  Babai plus exact FFUSE completion, Lean witness export, CLI).
- `lwe_hybrid/LweHybridVerifier.lean`: general Lean verifier
  (dual decoupling, Crowley soundness/completeness for arbitrary row
  lists, decidable `checkFullWitness`).
- `lwe_hybrid/LweHybridVerifier.olean`: built with
  `lean -o lwe_hybrid/LweHybridVerifier.olean
  lwe_hybrid/LweHybridVerifier.lean`.
- `lwe_hybrid/RecoveredWitness.lean`: emitted by the d=24 run below.
- `lean/LweHybridExample.lean` (previous turn): concrete d=16 witness.
- Menu: `src/menu.rs:90` TOOLS_MENU entry `lwe_hybrid`; dispatch at
  `src/repl.rs:2461` forwards arguments to
  `python3 lwe_hybrid/lwe_hybrid_solver.py` with cwd `lwe_hybrid/`.

## Corrections applied to the source text

Python solver:
1. Primal basis: the source text built the primal lattice from a
   dependent generating set (32 rows in dimension 24) and extracted
   rows after LLL. A probe of that path terminates but takes 10173
   LLL iterations / 93.5 s on a comparable instance, and the extracted
   rows need not generate the lattice. Replaced with a square basis:
   columns of `A1 * A1[P]^{-1} mod q` lifted to [0, q), plus `q*e_i`
   for non-pivot rows `i`, where `P` is the pivot set returned by the
   dual builder. Verified on a random 32x11 instance: shape (32, 32),
   rank 32, every column row congruent to `A1 @ Binv[:, j]`, and a
   random lattice point `A1 s + q z` expressed exactly in the basis.
2. BKZ fallback: the source text inserted the enumerated vector into
   the basis (dependent set) and re-ran LLL on it. Replaced with
   replacing the block-start row, guarded on enumeration coefficient
   0 equal to 1 (unimodular row operation), plus a 4,000,000 step cap
   in the enumeration loop.
3. Gram-Schmidt: replaced the classical double loop with the QR form
   (same `mu`, `norm_sq`, and orthogonalized row norms; checked with
   `np.allclose` on a random basis). Dual-basis LLL at dimension 32:
   133.0 s before, 8.4 s after.
4. FFUSE robustness: bounded Crowley-bound widening retries
   (factor 1.5 per attempt, capped below q/2) when an attempt yields
   no solution, plus exact enumeration completion over the reduced
   block when Babai fails and `radix^d1 <= 300000`.
5. CLI prints the recovered `s` and `e` and, in generated mode, exact
   match flags against the known secret and error.

Lean verifier (statements unchanged):
- `sumFin_sub`: `Int.sub_eq_add_neg` is not applied to arguments;
  the funext step now rewrites with it.
- `sumFin_mul_right`: change line corrected to the definitional
  unfolding; `Int.mul_add` replaced by `Int.add_mul`.
- `sumFin_swap`: right side of the change is `sumFin (m+1)`, `f (i.succ)`
  parenthesized, closing `rfl` added.
- `dual_decoupling_theorem`: `Int.sub_add_eq_sub_sub` does not exist
  in core; the rearrangement is proved by `omega`.
- `evalRow_n_false` / `evalRow_b_false`: bracketed `split` syntax
  replaced by `by_cases` plus `simp` with the three state defs.
- `foldl_meetT_t` / `foldl_meetT_f`: meet lemmas proved by
  `simp only [meetT, Bool.and_eq_true]` / `Bool.or_eq_true`
  (`Bool.and_eq_true` is a Prop equality with explicit arguments;
  `propext` does not apply).
- `foldl_meetT_b_false_of_ne_nil`: inner induction rewritten.
- `evalList_crowley_iff`: `hf` derived by `simpa [evalList, topT]`
  in the existential form used by the goal; final constructor steps
  rewrite the field equalities directly.

Lean concrete witness (previous turn): fuel-bounded `transpose`
(structural on Nat fuel) replaces the non-terminating definition;
`sixteen3_hybrid_recovers` proof term is `⟨rfl, rfl, rfl, rfl⟩`.

REPL dispatch: the REPL tokenizes with `splitn(4, ' ')`, so arguments
past the third token arrive as one space-containing chunk. The
`lwe_hybrid` arm flattens the tail with `split_whitespace` before
spawning Python. Without this, `--d 20 --m 24 ...` reached argparse
as one malformed argument.

## Lean results

- `lean lwe_hybrid/LweHybridVerifier.lean`: exit 0.
- Axiom audit (copy with `#print axioms` appended):
  `dual_decoupling_theorem` depends on
  `[propext, Classical.choice, Quot.sound]`;
  `evalList_survives_t_iff` and `evalList_crowley_iff` on
  `[propext, Quot.sound]`; `truthSwap_involutive` on no axioms.
  No `sorryAx` anywhere.
- `lean lean/LweHybridExample.lean`: exit 0; all five theorems depend
  only on `[propext]`.
- `LEAN_PATH=. lean RecoveredWitness.lean` (in `lwe_hybrid/`): exit 0.
  `GeneratedWitness.recovered_verified` depends on
  `[propext, Classical.choice, Quot.sound]`.

## Solver runs

GPU path, generated instance d=24, m=32, seed 2026, `--bkz 12`
(fpylll absent, fallback reduction), cwd `lwe_hybrid/`:

```
Found 1 full FFUSE solution(s).
[0] d_red=11 d_enum=13 zfc_surv=0 sixteen3_surv=1 crowley_hits=3 state=0x06 time=21.854s
    ||s||_inf=1 ||e||_inf=2
    s=[-1, 0, 0, -1, 0, -1, -1, 1, 0, 0, 0, -1, 0, 1, -1, 0, -1, 0, 1, 0, -1, 0, -1, 1]
    e=[-2, 1, 0, 0, -1, 0, 0, 0, -1, 0, 0, 0, -1, 0, -1, 1, 2, 0, 0, -1, 1, 0, -1, 0, -1, 0, 0, 1, 0, -1, 0, -1]
    exact_match_s=True exact_match_e=True
    Exported Lean 4 witness -> RecoveredWitness.lean
```
Wall time 22.6 s including interpreter startup.

CPU fallback path (library path pointed at a nonexistent file), same
d=24 seed 2026 instance with `--bkz 12` through `solve_hybrid_lwe`
directly: 1 solution in 30.5 s, `zfc=0 s16=1 crowley=3
exact_s=True exact_e=True`, matching the GPU run.

CPU fallback path, generated instance d=20, m=24, seed 7, `--bkz 8`:
attempt 0 (Crowley multiplier 2.0) eliminated the true secret: one
projected residual of magnitude 35 against a Crowley bound of 32,
while Babai on the true enumerated suffix recovered `s_red` exactly.
After the bound-widening retry: 1 solution in 20.4 s,
`d_red=7 d_enum=13 zfc=0 s16=1 crowley=4 exact_s=True exact_e=True`.

## G-mOMonadOS build and menu runtime

- `cargo build --bin g-momonados`: success (57.14 s first build with
  menu and dispatch; 1m 10s on rebuild after the token flattening).
- `./g-momonados help lwe_hybrid`: prints the menu entry with its
  description and example, under Tools.
- `./g-momonados lwe_hybrid --d 20 --m 24 --bkz 8 --seed 2026` from
  the G-mOMonadOS root: exit 0,
  `Found 1 full FFUSE solution(s). [0] d_red=7 d_enum=13 zfc_surv=0
  sixteen3_surv=1 crowley_hits=2 state=0x06 time=8.245s`,
  `exact_match_s=True exact_match_e=True`.

## Implications audit (claims checked against the implementation)

Numeric claims, computed directly:

- Boolean survival at 1.4 sigma over 16 rows:
  `P(|Z| <= 1.4)^16 = 0.838487^16 = 0.0597`. The quoted 5.9% false
  survival (94% false rejection) is correct under the independent
  Gaussian model. At the solver calibration 1.45 sigma the figure is
  0.852941^16 = 0.0785.
- Crowley capture at K_max = 3: the per-row band probability is
  `P(1.45 sigma < |Z| <= 2.9 sigma) = 0.1433`, so the outlier count is
  Binomial(16, 0.1433) and `P(count <= 3) = 0.8127` (0.7671 at
  1.4 sigma). The quoted `> 99%` capture at K_max = 3 is incorrect
  under its own Gaussian model. The solver default is not K_max = 3:
  `max_crowley_frac = 0.65` gives K_max = 11, whose capture
  probability under the same model exceeds 0.999999.
- Slab volume: `sum_{k<=3} C(16, k) 2^k = 4993` and
  `2^16 / 4993 = 13.13`, so the quoted arithmetic is correct. The
  exact discrete count at beta = 17 is
  `sum_k C(16, k) (2 beta)^k (2 beta + 1)^(16-k)`, which is 1.235% of
  the uniform outer box `(4 beta + 1)^16`, tighter than the quoted
  approximation (4993/65536 = 7.62%) because the discrete
  outlier-to-core ratio is `2 beta / (2 beta + 1) = 0.971`, not 2.
  The continuous analogue of the sum is 697.

Formal scope, after the Part 3b additions to `LweHybridVerifier.lean`
(compiles exit 0; `evalList2_survives_t_iff` and
`evalList2_crowley_iff` depend on `[propext, Quot.sound]`; the monoid
lemmas depend on no axioms):

- Restricted monoid: `In3` membership lemmas now prove `onlyT` is the
  identity on {onlyT, crowleyB, onlyF}, `onlyF` is absorbing there,
  `meetT crowleyB onlyT = crowleyB`, and commutativity, idempotence,
  and associativity on `In3`. Globally the `meetT` identity is `topT`.
- Arbitrary Crowley bounds: the original `evalList` theorems cover
  only `betaCrowley = 2 * betaNom`. New `evalList2` theorems cover
  arbitrary per-row `betaCrowley >= betaNom`, which is the form
  `row_eval_bounds` evaluates in the CUDA engine and the retry loop
  in the Python solver widens.
- `dual_decoupling_theorem` proves the projected-residual congruence
  mod q for every row and every s1, as claimed. Babai and
  `solve_linear_mod_q` remain uncertified host code;
  `checkFullWitness` certifies the final (s, e) pair (centered
  residuals and bounds), nothing about the search that produced it.
- FFUSE cost, corrected: per-survivor pruning is O(d1^2) as quoted.
  The O(d1^3) Gauss-Jordan factorization of the pivot submatrix is
  one-time (it is `Binv`, already computed inside
  `build_primal_qary_basis`); each survivor then costs one Babai
  nearest-plane pass O(m^2) (Gram-Schmidt precomputed once via
  `babai_precompute`) plus one matvec `Binv @ v_close[piv_rows]`
  O(d1^2) plus the full residual check O(m d). An earlier version of
  this receipt wrongly charged the one-time factorization to every
  survivor, and the solver matched that error by re-running
  Gauss-Jordan per survivor. Fixed: `build_primal_qary_basis`
  returns `(B, Binv)`, `babai_nearest_plane` accepts the precomputed
  Gram-Schmidt, and the FFUSE loop uses both. Equivalence checks:
  fast solve equals `solve_linear_mod_q` on 50 random targets;
  precomputed-GS Babai equals recomputing Babai. Reruns after the
  fix reproduce the identical solutions: GPU d=24 seed 2026 exact in
  19.671 s solver time (witness recompiles), CPU seed 7 d=20 exact
  in 18.3 s.

Systems claims, corrected:

- Row predicates in the kernels are compare-and-select on packed
  bytes; the accumulator merge is bitwise. The claim of zero branch
  divergence is overstated: the hybrid chunk kernel exits its row
  loop early per thread when the accumulator loses the T bit or the
  Crowley cap trips, which is data-dependent loop divergence
  (predicated, with warp-ballot compaction after reconvergence).
- Shared memory in `gpu_lwe_hybrid_chunk_kernel` holds b_proj, the
  beta arrays, arm offsets and arm sizes. Arm tables themselves are
  global-memory, L1-cached. 64-bit chunked dispatch over
  `lwe_gpu_sweep_chunk` is as described.

Empirical anchor from the runs above: every full run reports
`zfc_surv=0` with the true secret retained at `crowley_hits` 2 to 4,
and the seed 7 attempt-0 elimination (projected residual 35 against a
Crowley bound of 32, driven by the injected +-2 error spikes rather
than the Gaussian nominal) is a concrete instance of the tail event
the Crowley band absorbs after one widening retry.

The Shtuka Tower mapping needs a two-level statement. At the
operation level the parallels are definitional in
`p4rakernel/p4ramill/Imscribing/AbsoluteShtuka/P4raShtukaCarrier.lean`:
`maskGLUT` is the {T, F} hold state named for Ops 10, 19, 29 (line 20)
with `shtukaGlutHold` and its paraconsistency theorem (lines 33-42);
`maskAll` is [B], the Op 30 permanent lock (lines 22, 37-43);
`delta16`/`mu16` split and recombine by polarity twist with
`mu16_comp_delta16 : mu16 (delta16 x) = x` proved (lines 49-60). What
`LweHybridVerifier.lean` lacks is any bridge to those definitions: it
does not import the carrier, its `State16` is a local four-Bool
structure, and no theorem there mentions `maskGLUT`, `delta16`, or any
Shtuka operation. Encoding alignment is by set content, not by a
proved map: carrier masks are N=1, T=2, F=4, B=8 with GLUT=6, while
verifier `crowleyB` is fields (n, f, t, b) = (false, true, true,
false). So the identification between the LWE objects and the carrier
objects is an operation-shape correspondence across two files, not a
proved instantiation inside one checked development. The transfer
template (syndrome decoding, compressed sensing, SAT/ILP, regulator
searches) has no definitions or proofs in the verifier at all. Formal
content of the verifier remains the three items above: dual
decoupling, Crowley soundness and completeness (both bound forms),
and the restricted monoid.

## Conventional comparison (`bench_conventional.py`, run 2026-12-14)

Command: `python3 -u bench_conventional.py` in `lwe_hybrid/`,
wall time 25.2 s. Output:

```
instance d=24 m=32 seed=2026 split d1=11 d2=13 m_dual=16 Kmax=11
  Y row norms min=24.2 max=30.3
  beta_nom range [26, 33] beta_crowley range [52, 66]
  true secret: nominal_pass=False crowley_hits=3 violated=0 alpha_star(max|r|/beta_nom)=1.548
  enumerated states=1594323 arms=[5, 5, 3] sizes=[243, 243, 27]
  measured survivors: nominal=0 (zfc=0) crowleyK3=1 crowleyK11=1 uncapped=1 uniform2beta=1
  sanity uncapped==uniform: True
  expected survivors (uniform-residual model): nominal=3.78e-22 uniform2beta=2.18e-17 K3=2.52e-19 K11=2.1e-17 uncapped=2.18e-17
  timing one sweep (1594323 states): gpu_path=403.53ms cpu_numpy=4028.0ms cpu_survivors_match_gpu=True
  modular inversion on pivot subsystem: max|s_i|=1658 coords_with_|s|<=1=0/24
retention across seeds (d=20, m=24, bkz=8):
  seed=2026: nominal_pass=False crowley_pass(attempt0)=True crowley_hits=2 violated=0 alpha_star=1.667
  seed=7: nominal_pass=False crowley_pass(attempt0)=False crowley_hits=3 violated=1 alpha_star=2.188
  seed=1: nominal_pass=False crowley_pass(attempt0)=True crowley_hits=7 violated=0 alpha_star=1.941
  seed=2: nominal_pass=False crowley_pass(attempt0)=True crowley_hits=2 violated=0 alpha_star=1.316
  seed=3: nominal_pass=False crowley_pass(attempt0)=True crowley_hits=1 violated=0 alpha_star=1.353
pure enumeration chunk timing (direct A, boolean bound 2, engine chunk):
  chunk=4194304 states per_launch_ms=20.598 ms_per_1e6=4.9110
  extrapolated pure-enumeration sweep 3^20=3.487e+09 states: 17.1s at the measured per-state rate
  extrapolated pure-enumeration sweep 3^24=2.824e+11 states: 1387.0s at the measured per-state rate
```

Reading of the numbers:

- Retention is the measured advantage on these instances. Nominal
  Boolean filtering rejects the true secret in 5/5 retention seeds
  (alpha_star 1.316 to 2.188, i.e. at least one projected residual
  exceeds beta_nom in every instance; the Gaussian model predicts
  per-instance nominal survival near 8%, so 0/5 is consistent rather
  than surprising). Crowley containment at attempt 0 retains the true
  secret in 4/5 seeds; seed 7 needs one widening retry
  (alpha_star 2.188 > 2). Uniform widening to a fixed multiplier must
  reach alpha_star per instance to retain the secret at all, and
  alpha_star varies by instance.
- False positives: on the d=24 instance every non-nominal filter
  returns exactly the true secret (count 1), so the slab-volume
  advantage does not appear as a count difference at these parameters.
  Expected counts under the uniform-residual model are 1e-17 or
  below for every widened variant. The volume ratio is an analytic
  scaling statement (see audit above), not a measured count gap here.
- Cost: the first GPU-path sweep measured 403.53 ms including library
  load and context initialization, against 4028.0 ms for the NumPy CPU
  sweep of the same 1594323 states (survivor counts match). Steady
  state engine throughput measured on a direct-A chunk is
  4.9110 ms per 10^6 states over 20 launches of 4194304 states.
  Extrapolated linearly, pure enumeration over 3^20 states costs
  17.1 s and over 3^24 states costs 1387 s at that rate (the d=20
  direct problem has fewer rows and arms per state, so 17.1 s is an
  upper estimate). The full hybrid solve at d=24 took 19.671 s
  solver time including Python BKZ fallback reduction, against the
  1387 s extrapolated pure-enumeration sweep. At d=20 the two are
  comparable with this Python reduction stack; the hybrid advantage
  is the scaling in d_enum (13 enumerated coordinates instead of 24),
  and it widens as d grows or when fpylll BKZ replaces the fallback.
- Modular inversion on a pivot subsystem gives max|s_i| = 1658 with
  0/24 coordinates inside the ternary bound: exact algebra with no
  noise model produces no usable candidate on this instance.

## Upgrades A/B/C (added 2026-12-14, later)

Upgrade A, three-tier kernel encoding. `row_eval_3tier` adds the
sparse-overflow band `(beta_crowley, beta_ext]` as state 0x07
{N, T, F}; the kernel tracks `tier2_hits` with cap
`max_tier2_rows`, shared-memory `beta_ext` arrays, and a tier2 output
array. Python mirror in `sweep_sixteen3_hybrid` (new optional
`beta_ext`, `max_tier2_rows` parameters; defaults preserve the old
two-tier behavior for bench scripts). Solver sets
`beta_ext = ceil(1.5 * beta_crowley)` capped at q/2-1 and
`tier2_max_rows = 2`, sorts survivors by (tier2_hits, crowley_hits).
Seed 7 now succeeds on attempt 0: GPU run `tier2_hits=1
state=0x07 crowley_hits=3 exact`, solver time 1.108 s (previously
attempt 1 after bound widening). CPU mirror on the same instance
with the Python reduction forced: 1 solution, tier2=1, state 0x07,
exact, 5.6 s. Lean: Part 3c adds `evalRow3`/`evalList3`,
`evalList3_survives_t_iff`, `evalList3_tier2_iff`,
`truthSwap_tier2B`; compiles exit 0, new theorems on
`[propext, Quot.sound]` or no axioms. One statement bug was caught
and fixed during development: with three tiers the f-characterization
is `betaNom < |r|`, not `betaCrowley < |r|` (Crowley rows have
f = true inside the Crowley bound).

Upgrade B, native host reduction in `liblwe_hybrid.so`.
`lwe_lll_reduce_i64` and `lwe_bkz_reduce_i64` (LLL plus
Schnorr-Euchner tours with the coefficient-1 replacement guard) are
exported from the shared library, plain-array host code (the
nvcc 11.5 host pass rejects GCC 11 STL headers in this file).
Python `bkz_reduce` order is now fpylll, then native via ctypes,
then the Python fallback. Validation on one dual basis: native and
Python reductions give identical min/mean norms (24.19 / 30.17),
both annihilate A1 exactly and keep rank 32. End-to-end CLI timings
with native reduction: d=24 seed 2026 solver time 3.635 s (wall
4.375 s) against 21.854 s solver time (wall 22.6 s) before, identical
recovered (s, e), witness regenerated and recompiled exit 0. These
runs overlapped the background bench512 process, so wall times carry
that contention; solver-internal elapsed times are quoted. Rust FFI
is not wired: the symbols are exported and callable, but
`g-momonados` still dispatches `lwe_hybrid` as a Python subprocess.

Upgrade C, negacyclic syzygy expansion. `expand_negacyclic_dual`
generates blockwise X^k shifts of each reduced dual row and keeps
only shifts passing the exact annihilation check `(Y A1) mod q = 0`.
Measured boundary: with the auto split d1=11 (partial input block)
only the 32 unshifted rows survive the filter (32/128 kept), because
shifts preserve annihilation only for full input blocks. The solver
now rounds d1 to the nearest multiple of ring_n when `ring_n > 1`.
At the aligned split d1=12: pool kept 128/128, orbit norms identical
to 6 decimal places, selected-16 norm max drops 40.25 to 36.8 and
mean 38.53 to 36.28 versus no expansion. CLI `--ring-n 4` on the
negacyclic instance: exact recovery, crowley_hits=2, solver time
3.701 s.

Shtuka binding status, per layer. Layer 1 (Frobenius): 
`dual_decoupling_theorem` proves the projection congruence; no formal
identification with carrier `delta16`/`mu16` exists in the verifier
(coordinate split vs polarity split, no import bridge). Layer 2
(containment): `evalList_crowley_iff`, `evalList2_crowley_iff`, and
`evalList3_tier2_iff` classify states exactly; the slab volume bound
is analytic, not a Lean theorem. Layer 3 (involution):
`truthSwap_involutive` and `truthSwap_tier2B` hold, zero axioms.
Layer 4 (ROM lock): `checkFullWitness` plus `recovered_verified`
lock the recovered pair in the kernel. The carrier-side parallels
(`maskGLUT` Ops 10/19/29, `maskAll` Op 30, `mu16_comp_delta16`) are
cited in the audit section above; no layer here is a proved
instantiation inside `LweHybridVerifier.lean`.

Background note: the bench512 run launched before these upgrades was
still in flight when the library was replaced. Its in-memory solver
code predates the tier-2 signature change, so its Part C sweep may
fail at library initialization against the new `.so` and would need
an isolated rerun. Parts A and B of that run are unaffected (pure
Python computation). An isolated rerun script,
`bench512_rerun.py`, was launched with the current code; its result
is recorded when it completes.

## Shtuka bridge (`LweShtukaBridge.lean`, added 2026-12-14, later)

`lwe_hybrid/LweShtukaBridge.lean` imports `Init.Paraconsistent` and
`LweHybridVerifier` (olean built with the p4rakernel toolchain,
Lean 4.28, into `lwe_hybrid/p4ra/`; the stock-4.36 olean is a
different file in `lwe_hybrid/`). It defines
`phi s = Lean.Sixteen3.ofBelnap s.n s.t s.f s.b` and proves:
`phi onlyT = ofMask 2`, `phi onlyF = ofMask 4`,
`phi crowleyB = ofMask 6` (the carrier GLUT mask),
`phi tier2B = ofMask 7`, `phi topT = ofMask 10`;
`phi` preserves `meetT` on `In3` states and on tier2B pairs
(`phi_meetT_in3`, `phi_meetT_tier2_left/right`, by cases and decide);
GLUT hold sends `phi onlyT` and `phi crowleyB` to mask 6 and
`phi tier2B` to mask 7; and the carrier polarity split satisfies
`mu16 (delta16 x) = x` for mirrored `delta16`/`mu16` definitions
(verbatim from `P4raShtukaCarrier.lean` lines 46-60, with fully
qualified native names). Compiled with
`LEAN_PATH=lwe_hybrid/p4ra ~/.elan/toolchains/p4rakernel/bin/lean
lwe_hybrid/LweShtukaBridge.lean`, exit 0. Axiom audit:
`phi_meetT_in3`, `phi_crowleyB`, `holdGLUT_phi_onlyT`, and
`mu16_comp_delta16` each depend on no axioms. Scope, stated in the
file header: LWE coordinate FSPLIT is not `delta16`; both are
sections with retractions. The bridge identifies the register
states and the meet operation, not the two split functions.

## Rust FFI for native reduction (feature `lwe-native`)

Wiring added, build verification in flight at time of writing:
`src/lwe_native.rs` (main-crate module, not in `lib.rs`, so the
build script copy of the library is untouched) declares
`lwe_lll_reduce_i64`/`lwe_bkz_reduce_i64` and wraps them over flat
row-major bases, plus a deterministic `demo()` (splitmix64 16x16
basis, min row norm before/after). `Cargo.toml` gains feature
`lwe-native = ["hosted"]`. `build.rs` emits link search, link lib,
and an `$ORIGIN/../../../lwe_hybrid` rpath only when
`CARGO_FEATURE_LWE_NATIVE` is present. REPL arm `lwe_native_bkz`
and a Tools menu item sit behind
`all(feature = "hosted", feature = "lwe-native")`. Verified:
`cargo build --bin g-momonados --features lwe-native` finished in
2m 37s exit 0. `./g-momonados lwe_native_bkz` prints
`min_row_norm before=1916.81 after_lll=1379.20 (rc=0)
after_bkz12=1379.20 (rc=0)` on the deterministic 16x16 basis (BKZ
found no further improvement over LLL on this basis; both return
codes are 0). `ldd` resolves `liblwe_hybrid.so` through the emitted
$ORIGIN-relative rpath. A subsequent default-feature
`cargo build --bin g-momonados` also finishes exit 0 in 1m 24s and
the resulting binary has no `lwe_hybrid` entry in `ldd` output, so
the feature gate leaves default builds untouched and unlinked.

## OS-native attempt at d=512 square (`bench512_os2.py`)

Negacyclic instance ring_n=256, d=m=512, split d1=499/d2=13, dual
basis of A1 (512x512, 499 pivots) built in 2.0 s and annihilating
exactly. Native LLL: 0.87 s. Native BKZ-8: 39.62 s. Both give
identical norm statistics: min 3329.0, mean 5693.3, max 21279.8.
The shortest dual vectors are the trivial q*e_i rows (norm q);
the 13 free rows have norms near 21000 and BKZ-8 found no shorter
combinations. Syzygy sample (first two reduced rows, all 256
shifts): 512/512 kept, trivially, since shifts of q*e_i rows are
±q*e_j rows. Shortest-16 selection therefore picks q*e_i rows:
beta_nom = 3620 > q/2 = 1664, beta_crowley caps at 1663, and
Y@e = 0 mod q for those rows. Nontrivial dual rows near norm
21000 give projected standard deviation near 19000 at sigma_e
near 0.9, which wraps mod q. No dual-annihilation route at this
split produces a filtering signal on this instance, measured
through the OS native library. A different OS mechanism for the
guess step would need its entry point named explicitly; it is not
the dual-annihilation split measured here.

## Scaling boundary at large d (`bench512_rerun.py`, 2026-12-14)

Part A (analytic, Gaussian heuristic; also recomputed directly):
at square parameters m=d the annihilation split with d_enum=13 has
no signal: d=512,m=512 gives lambda1_GH=14834.7 and
beta_crowley~60659 against q/2=1664 (signal=False), and the minimum
d_enum reaching the signal threshold is 240 (enumeration time
~1.59e106 s at the measured rate). d=768 and d=1024 square are
further out (min_d_enum 380 and 524). Rectangular m=1024 at d=512
passes (lambda1_GH=403.0, beta_crowley~1648 < 1664, min_d_enum=13);
m=1536 at d=512 passes comfortably (132.2, ~541). At d=1024, m=2048
still fails (600.1, ~2454 > 1664; min_d_enum=112). ML-KEM public
keys have m=d (k module samples), so the square rows are the
production-relevant ones: exact annihilation of all but 13
coordinates has no short dual vectors there, at any reduction
quality the GH estimate describes.

Part B (measured at d=64, bkz=8, native reduction in the rerun):
m=64 (square): Y norms 1903.4 to 2356.7 against GH 1240.8;
beta_nom [2070, 2563] exceeds q/2, so beta_crowley caps at 1663 and
every one of the 1594323 states passes nominal, capped, and
uncapped filters alike (counts all 1594323). The filter is
degenerate: bounds above half the modulus filter nothing.
m=96: Y norms 401.0 to 522.4 against GH 176.2; beta_nom
[436, 568], beta_crowley [872, 1136]; the true secret fails nominal
(alpha_star 1.219), passes Crowley with 4 hits and 0 violations;
measured counts nominal=0, crowley_capped(K=11)=1638,
uncapped=1710. So at m=96 the filter works and FFUSE must prune
1638 candidates; at m=64 it does not filter at all. The original
bench512 run (Python fallback reduction) measured the same m=64
degeneracy (norms 1758.3 to 2080.5, counts all 1594323).

Part C (full recovery at d=64, m=96) completed in a standalone run
with the pre-incremental native BKZ (Gram-Schmidt recomputation
version, launched before the incremental fix below):
`solve secs=2337.0 solutions=1 d_red=51 d_enum=13 zfc=0
s16=61505 crowley=4 tier2=0 exact_s=True exact_e=True`, wall time
38m57.901s. Two readings: recovery at m=96 is exact, and the
tier-2 band inflated the survivor pool from the Part B capped count
of 1638 to 61505 candidates for FFUSE to scan, because
`beta_ext` caps at q/2-1 = 1663 while beta_crowley already reaches
1136 on this instance. Tier-2 widening near q/2 is therefore not
free: it trades retry sweeps for a much larger FFUSE candidate
pool.

Incremental Gram-Schmidt LLL (added after that run): size reduction
updates only mu row k, adjacent swaps update the 2x2 Gram-Schmidt
block and the two mu columns below it; both updates were verified
against full recomputation over random operation sequences in
Python before the C++ port. Correction to an earlier background
test: its build step failed on a wrong relative path (run from
`lwe_hybrid/` against `lwe_hybrid/gpu_lwe_hybrid_engine.cu`), so
its dim-96 figure of 447.71 s measured the old recomputation
library, not the incremental one. Rebuilt from the repo root
(exit 0) and rerun: dim-96 dual BKZ-8 in 0.11 s with identical
min/mean norms (400.99 / 573.05), annihilation exact, rank 96,
max|mu| = 0.500 and Lovasz conditions holding; dim-32 native
0.00 s against Python fallback 0.01 s on that basis, identical
norms (24.19 / 30.17). Full Part C rerun with the incremental
library: `solve secs=27.9 solutions=1 ... crowley=4 tier2=0
exact_s=True exact_e=True`, wall 28.155 s, against 2337.0 s solver
time before. The remaining time is the Python FFUSE loop over
61505 candidates. End-to-end CLI with the incremental library:
d=24 seed 2026 solver time 0.203 s (wall 0.456 s), seed 7
0.168 s (wall 0.393 s), identical exact solutions; the regenerated
witness recompiles exit 0 under the explicit Lean 4.36.0 binary
(elan's default toolchain switched to 4.37.0 during one run and
rejects the 4.36 olean header; use
`~/.elan/toolchains/leanprover--lean4---v4.36.0/bin/lean` with
`LEAN_PATH=.` in `lwe_hybrid/`). The d=40,m=48 recovery remains
the largest full exact recovery with a small survivor pool on
record here.

## Larger-size comparison (`bench_large.py`, run 2026-12-14)

Command: `python3 -u bench_large.py` in `lwe_hybrid/`, wall time
2m 47 s. Output:

```
=== Part 1: full hybrid recovery at d=40, m=48 (bkz=8 fallback) ===
solve secs=133.7 solutions=1
  d_red=27 d_enum=13 zfc=0 s16=1 crowley=2 exact_s=True exact_e=True
  pure enumeration extrapolation 3^32=1.853e+15 states: 9.1e+06s (0.288 years) at 4.911 ms/1e6 states (lower-bound rate from d=24 chunk)
  pure enumeration extrapolation 3^40=1.216e+19 states: 5.97e+10s (1.89e+03 years) at 4.911 ms/1e6 states (lower-bound rate from d=24 chunk)
=== Part 2: stressed regime d=32, m=40, stronger noise, m_dual=6 ===
split d1=19 d2=13; building dual basis and reducing (bkz=8)...
Y norms=[78.3, 88.4, 89.1, 89.5, 91.7, 91.8]
beta_nom=[143, 161, 163, 163, 167, 168] beta_crowley=[286, 322, 326, 326, 334, 336]
true secret: nominal_pass=True crowley_hits=0 violated=0 alpha_star=0.797
enumerated states=1594323 arms=[5, 5, 3] sizes=[243, 243, 27]
measured survivors: nominal=4 uniform2beta=80 crowleyK1=10 crowleyK2=28 uncapped=80
expected crowley K=0: 1.311
  expected crowley K=1: 9.151
  expected crowley K=2: 28.69
  expected crowley K=6: 83.11
```

Reading:

- Scaling: at d=40 the hybrid attack recovers the exact secret in
  133.7 s (Python BKZ-8 fallback dominates; the GPU sweep itself is
  milliseconds). Pure GPU enumeration at the measured lower-bound
  rate of 4.9110 ms per 10^6 states extrapolates to 9.1e6 s
  (105 days) at d=32 and 5.97e10 s (1890 years) at d=40. The
  enumerated volume is 3^13 = 1594323 states regardless of d.
- False positives in the stressed regime (stronger noise
  sigma_e = 1.26, only the 6 shortest dual rows kept): uniform
  widening to 2*beta_nom returns 80 survivors against an analytic
  expectation of 83.1; Crowley cap K=1 returns 10 against an
  expectation of 9.151; K=2 returns 28 against 28.69. Uncapped equals
  uniform exactly, as it must. So uniform widening sends 8x more
  candidates into FFUSE than the K=1 cap here, and the counts match
  the uniform-residual model closely.
- Retention in this particular draw: the true secret happens to pass
  even the nominal filter over these 6 rows (alpha_star 0.797,
  crowley_hits 0). The retention failure of nominal filtering is
  measured in the previous section (0/5 seeds at m_dual=16); this
  regime was constructed for the false-positive count, not for
  retention.

## Crystal walk at d=512 (`bench_crystal512.py`, run 2026-12-14)

Mechanism as selected: address-order walk over crystal tuples
(12 axes, radices as in `crystal.rs`), assigning the 13 enumerated
suffix coordinates, SIXTEEN_3 meet over the 16 shortest nontrivial
dual rows, survivors counted by Crowley cap (11). Wall time
11m 54 s, dominated by the m=1024 BKZ-8 reduction (666.26 s).

```
=== crystal walk d=512 m=512 d1=499 d2=13 bkz=8 ===
dual basis 1.8s shape=(512, 512) annihilates=True
native BKZ-8: 38.82s min=3329.0 median=3329.0 max=21279.8
selected rows norms min=19337.0 max=19978.9 all_nontrivial=True
beta_nom [21029, 21727] beta_crowley(capped) [1663, 1663] cap=11
true: nominal_pass=True crowley_hits=0 violated=0
crystal walk visited=1594323 states in 1.0s survivor counts: {'nominal': 1594323, 'crowley_capped': 1594323, 'uncapped': 1594323}
=== crystal walk d=512 m=1024 d1=499 d2=13 bkz=8 ===
dual basis 4.0s shape=(1024, 1024) annihilates=True
native BKZ-8: 666.26s min=3329.0 median=19267.9 max=21042.2
selected rows norms min=18190.5 max=18817.9 all_nontrivial=True
beta_nom [19782, 20465] beta_crowley(capped) [1663, 1663] cap=11
true: nominal_pass=True crowley_hits=0 violated=0
crystal walk visited=1594323 states in 1.0s survivor counts: {'nominal': 1594323, 'crowley_capped': 1594323, 'uncapped': 1594323}
```

Reading: the walk itself is fast (1594323 addresses in 1.0 s) and
is not the bottleneck. Filtering signal is absent in both shapes:
every walked state survives every filter because beta_nom exceeds
q/2 by an order of magnitude, so Crowley bounds cap at 1663 and
centered residuals always satisfy them. Quantified gap: a usable
nominal bound needs selected dual norms at most about 1529 (so
beta_nom <= 1663), and a usable Crowley band needs norms at most
about 765. BKZ-8 achieved nontrivial minima of 19337 (m=512) and
18190 (m=1024), factors of roughly 13x and 24x above those
thresholds. The trivial q*e_i rows at norm 3329 give exactly zero
projected residuals and carry no signal. Closing the gap is a
reduction-quality problem (block size far beyond 8), not a walk
throughput problem.

## Guided crystal walk implementation (`src/crystal_walk_lwe.rs`)

Implemented in the main binary crate (not the library, so the build
script is untouched): depth-first assignment of all d coordinates in
crystal tensor order, incremental partial row sums, interval pruning
against residue targets b_i - e (mod q) for |e| <= 2, node budget,
prune accounting by depth. Registered as REPL arm `lwe_crystal_walk
[d] [m] [budget]` and a Tools menu item. Default build succeeds
(11.85 s incremental). Measured run, d=512, m=512, budget=2000000,
instance generated in-module (negacyclic ring-256, seed 2026):

```
lwe_crystal_walk: d=512 m=512 seed=2026 budget=2000000
  visited=2000000 pruned=1333000 max_depth=510 exhausted=true complete_found=false elapsed_secs=110.74
  prune_depths(depth:count)=["507:100259", "508:513108", "509:708722", "510:10911"]
```

Reading: interval pruning provides no signal until the last five
coordinates. Remaining-coordinate intervals exceed the modulus for
every row at depths up to 506, so no subtree is pruned there; all
1333000 prunes occur at depths 507-510, and the 2000000-node budget
is spent inside the first deep branches (max_depth 510, no complete
assignment reached, let alone verified). The walk reaches the
512th coordinate only through the first few depth-510 subtrees.
Guidance by partial-sum intervals over the full coordinate set is
therefore vacuous at this size: it prunes only where enumeration
was already about to end. Combined with the projected-filter
measurements above (bounds above q/2 at BKZ-8 quality), no executed
route in this stack filters or guides the search at d=512 square
parameters. The rectangular m=1024 walk was not rerun in this Rust
implementation; its projected-filter counts are recorded in the
crystal walk section above (all states survive).

## Unified stack: five layers (added 2026-12-14, later)

Layer 1 (`lean/Trilattice.lean`, compiles exit 0, stock Lean
4.36.0): Belnap16 as BitVec 4 (N=1, T=2, F=4, B=8); le_i subset,
le_t and le_f by T/B/F/N masks; refl/trans/antisymm for all three
orders and pairwise distinctness by decide; inc via rotateLeft
(noncommutative, inc 15 15 = 15, inc x x ≠ 0 for x ≠ 0); re-entry
dilation rej with rej_idempotent and rej_zero by decide; walk list
[8,0,1,3,7,15,8] with le_i ascent 0≤1≤3≤7≤15; bitmask delta/mu
mirroring the carrier split with mu_delta_id by decide. Axioms:
mu_delta_id on [propext, Quot.sound], leI_trans on the standard
three.

Layer 2 (`clink-pipeline/clink_decomposition/validation/validator.py`
repaired): `_check_structural` now parses dual-face strings
(`CL8NK: ⟨...⟩` / `CL9NK: ⟨...⟩`) via `parse_faces`, requiring 12
single glyphs per face. `_check_tier_assessment` parses dual-tier
records via `parse_tiers`, validates each tier, and enforces
tier-required glyphs (O_∞/O_∞⁺ require 𐑹 𐑫 𐑭 ⊙; O₁ requires ⊙
or 𐑮) against the corresponding face. `_check_type_consistency`
is no longer placeheld: it checks glyph presence per slot,
proximity tokens against {match, close, distant}, promoted slots
naming a promoted atom, and no dual pair carrying the same
promoted atom on both slots, using raw fragment data when present
and reporting itself skipped when absent. Tests:
`validation/test_validator_dualface.py`, 10 tests, all pass
(dual-face pass, single-face regression, short-face fail, dual-tier
pass/fail, O_∞ glyph requirement pass/fail, type-consistency
pass plus three violation cases). Audit counterexamples confirmed
by substitution: frag_00 fails at n=x on Nat, frag_03 fails at
0 and 1, frag_11 fails at gamma=1 under contour=identity. The
file `input_file_12.txt` itself is not present in this tree
(glob found no match); the audit items above are taken from the
specification text and verified by substitution.

Layer 3 (`lwe_hybrid/solomonic_stack.py`, 6/6 checks PASS):
subfactor embedding at k=2, n=3 with conditional expectation
idempotent and unital, Pimsner-Popa min eigenvalue of
E(X)-X/3 equal to 1.932 on a random PSD witness; TFD checks
(cyclic vector norm, K = -log Delta spectrum, modular flow
unitarity, J swap); EP solver with Gamma^2 = I exact,
splitting exponent 0.5033 (square-root law), transient norm
growth to 40.02 at t=20, and the measured commutator
||[Gamma, H_EP]||_F = 2.828427 = 2*sqrt(2) for the standard
normalization Gamma = sigma_x, H = [[i,1],[1,-i]], which differs
from the sqrt(2) figure in the specification (that value needs
Gamma/sqrt(2), which breaks Gamma^2 = I); sector switcher with
identical trace/det/winding across Jordan, scaled-Jordan, and
unitarily conjugated representatives (one initial FAIL was a
1e-16 float comparison in the test itself, fixed by rounding);
95-channel projector bank with idempotence and orthogonality
errors at 1e-17 scale and successor maps S_k = U P_k satisfying
S†S = P_k and S S† ≠ I; SEQAX FSM accepting the legal cycle,
rejecting a skipped MU_FUSE_LICENSE, returning winding to zero,
and detecting history tampering through its hash chain.

Layer 4 (`lean/ClinkTypes.lean`, `lean/OperatorBridge.lean`, both
compile exit 0): Proximity/OuroboricityTier/ClinkFace/Uroboræus
types with dualPairsOk (pair atom uniqueness), glyphsPresent, and
tierOk checkers, with empty-face and bad-pair witnesses decided;
ParityMoat and SolomonicChannel structures over explicit
operations with Int-matrix witnesses (swap/diag moat obstruction
and the proj2/shift2 channel) proved by decide pointwise over
Fin 2. Concrete witnesses use Int entries because Rat equality
does not reduce reliably under kernel decide (measured failure
during development); the structures themselves are entry-type
generic for ParityMoat and Int-fixed for SolomonicChannel.

Layer 5 (hardware-in-the-loop): not instantiated. This environment
has no analog plant, ADCs, FPGA, or programmable-gain hardware,
and no hardware execution is claimed. Layers 1-4 above are the
complete software and formal-verification portion executed here.

SE enumeration caveat carried over: the corrected-metric
Fincke-Pohst test against brute force timed out at 600 s (brute
force over 7^10 coefficient tuples in Python), so enumeration
correctness at the trial level is unverified. BKZ acceptance in
both implementations requires a genuinely shorter full vector
(coefficient 1 on the block-start row after sign normalization in
Python), so no invalid replacement can enter the basis; measured
BKZ quality at blocks 8-20 equals LLL quality on the tested
bases, as recorded in the scaling sections above.

## Remaining walk families at d=512 (`bench_walks512.py`)

Same square negacyclic instance (seed 2026, true objective 259).

- W5 descending-column-norm DFS order: minimum row remaining range
  first falls below q/2 at depth 508 (depth 500: 10446, depth 505:
  5077, depth 510: 105). Reordering does not create early pruning.
- W3 Babai nearest-plane walk on an LLL-reduced embedding basis
  (1024x1024, native LLL 16.4 s): candidate ternary fraction 0.867,
  agreement with the true secret 0.291 (chance level for ternary
  guesses is 1/3), residual sum of squares 384015252 against the
  true objective 259.
- W4 greedy coordinate-descent walks on sum of squared centered
  residuals, from Babai-clipped, zero, and random ternary starts:
  all converge in 3 sweeps to objectives 410260008, 414033100, and
  412626902 with agreement 0.334, 0.318, and 0.334 (chance level).
  Control start at the true secret stays at objective 259 in
  1 sweep, confirming the true secret is a strict local optimum
  that none of the other starts reaches.

Walks executed at d=512 square in total: crystal DFS interval
pruning (Rust, budget exhausted, prunes only at depth >= 507),
projected crystal enumeration (all states survive), Babai
nearest-plane on the embedding basis (chance agreement), greedy
descent from three starts (chance agreement), descending-order
interval widths (no pruning before depth 508), and modular
inversion (no ternary coordinates). None reaches the secret at
this size with the reductions available (LLL through BKZ-8).

## BKZ block scaling at d=512 square (`bench_bkzscale.py`)

Same instance and dual basis (d1=499). Native BKZ at block sizes
12, 16, 20 (39.6 to 41.0 s each): identical statistics at every
block size. Minimum norm 3329.0 (the trivial q*e_i rows, 441 of
them at exactly q), rows below q: 0, minimum nontrivial norm
19337.0, median 3329.0, annihilation exact. Increasing block size
from 8 to 20 does not move any norm. The short dual vectors the
GH estimate points to (norm at most about 1529 for a usable
nominal bound, about 765 for a usable Crowley band) would require
combinations spanning essentially all 499 pivot coordinates; no
block of size 20 or less in this basis ordering contains such a
combination, and enumeration over the 13-dimensional quotient
(free-row coefficient space) has a Gram eigenvalue floor measured
at sqrt(lambda_min) = 18873.7 (Gram eigenvalues of the 13 free rows
span 3.562e8 to 5.886e8) for free-row combinations before
q-centering of pivot entries. The gap at BKZ-20 remains a factor of about 13 above the
nominal-bound threshold and about 25 above the Crowley-band
threshold, flat in block size over the range measured. With the
tour-batched BKZ loop (LLL once per tour instead of per accepted
replacement), blocks 12 through 32 at the same basis all return
the identical statistics (min nontrivial 19337.0, median 3329.0,
zero rows below q) in 0.2 to 1.1 s each: the SE enumeration
accepts no replacement at any of these block sizes, so each run
is one clean tour over the LLL basis. The flat trend now extends
to block 32 at negligible cost; it does not bend toward the
threshold anywhere in the measurable range.

Rectangular measured point (`bench_rect512.py` rerun on the
tour-batched library, d=512, m=2048, d1=499): dual basis exact in
18.2 s; native LLL 40.3 s and BKZ-8 14.2 s give identical
minimum nontrivial norm 18187.8 (zero rows below q, 408 rows at
exactly q, median about 19540). Shortest-16 nontrivial norms run
18187.8 to 18643.4, so beta_nom is 19779 to 20275 and every
Crowley bound caps at 1663. True projected residuals on those
rows are uniform on the centered range (median 776, max 1453,
alpha_star 0.073 against the inflated nominal bounds): every
candidate state satisfies the capped bounds, so the projected
filter at this shape and reduction quality accepts everything
and rejects nothing. The GH estimate for this lattice is 79;
achieved nontrivial minima remain a factor of about 230 above
it at BKZ-8, and the flat block trend above gives no measured
basis for expecting block sizes in the tested range to close
that factor.

Enumeration correction (added later): the Schnorr-Euchner
enumeration transplanted into both the Python fallback and the
native library did not fix the first coefficient to 1 and could
return projected vectors no shorter than the block threshold;
its acceptance test in BKZ also used full-vector norm instead of
projected norm. Both were replaced with a Fincke-Pohst backward
enumeration (first coefficient fixed to 1, zigzag candidate order,
projected-cost acceptance), validated against brute force on
small blocks under the correct projected metric (finds optima at
or below brute-force range, returns None correctly when the block
vector is already optimal). One earlier background validation run
also failed to compile due to a wrong relative path, so its
dim-96 figure measured the previous library; rebuilt correctly
from the repo root, the corrected enumeration at dim 96 improves
BKZ-8 median norm from 566.2 to 485.2 (0.07 s), while at dim 512
square blocks 24 and 32 still return minimum nontrivial norms of
19243.3 and 19599.7 with zero rows below q (6.09 s and 14.53 s).
The flat conclusion at d=512 therefore stands after the
enumeration fix; the dim-96 improvement shows the fix is active
where short projected vectors exist within the block. Primal
Babai agreement on the d=512 embedding basis with the corrected
enumeration: block 24 (102.5 s) gives agreement 0.043 with
ternary fraction 0.133 and residual sum of squares 484507920;
block 32 (180.4 s) gives agreement 0.018, ternary fraction
0.344, residual sum of squares 459355742, against the true
objective 259 and chance agreement near 0.333 for clipped
ternary candidates. Correct enumeration does not move primal
agreement at this size either; the BKZ-24/32 Babai candidates
are further from the secret in exact-coordinate agreement than
the LLL candidate measured earlier (0.291), because stronger
reduction moves the nearest-plane point without approaching
the ternary solution at this deficit.

## Unified stack in native Rust (`src/unified_stack.rs`)

The Layer 2 validator logic and Layer 3 numeric checks are also
instantiated natively in the main binary crate (module registered
in `src/main.rs`, REPL arm and Tools menu item `solomonic_stack`,
sha2 dependency for the SEQAX hash chain). `cargo build --bin
g-momonados` succeeds (7.47 s incremental on the final fix).
Measured run via `./g-momonados solomonic_stack`, 7/7 PASS:

```
[PASS] clink_dual_face_tier_type: dual_face_structural=true dual_tier=true tier_inf_glyphs=true tier_inf_missing_detected=true type_consistency=true
[PASS] subfactor_embedding_PP: E_idempotent=true E_unital=true min_eig(E(X)-X/3)=0.366919 (index n=3)
[PASS] tfd_modular: norm1=true K_spectrum=true flow_unitary=true J_swap_indexing=true
[PASS] ep_solver: Gamma2_identity=true commutator_frobenius=2.828427 splitting_exponent=0.5033 transient_max_t<=20=40.02 norm_at_20=40.02
[PASS] sector_switcher: trace/det/winding identical across sectors: true values=[(2, 1), (2, 1), (2, 1)] cycle_ms=0.0006
[PASS] projector_bank_successors: idempotent_err=1.21e-17 orthogonal_err=1.85e-18 trace1=1.000000 SdagS_resid=1.21e-17 SSdag_ne_I=true
[PASS] seqax_fsm: legal_cycle=true winding_back_to_0=true illegal_skip_raises=true tamper_detected=true
solomonic_stack: 7/7 checks PASS
```

One defect was caught by cross-checking against the Python stack
and fixed before this run: the first Rust transient-norm
computation dropped the off-diagonal term of M^H M in the 2x2
singular value (29.00 against Python SVD 40.02); with the full
determinant term it matches at 40.02. The EP commutator in both
implementations is 2.828427 = 2*sqrt(2), not sqrt(2) as written in
the specification. Subfactor PP witness differs between the two
runs (different random draws: min eigenvalue 1.932 in Python,
0.366919 in Rust), both nonnegative as required.

## Ars Majika compiler layer (added 2026-12-14, later)

`clink-pipeline/outputs/ars_majika_decomposition.md` added: stack
position table (Testament O_∞ → ars_majika O₂ compiler →
magnetohydrodynamics → inclosure_construction → key_of_solomon
O₀), slot-3 reconciliation (𐑬 measured, not manuscript 𐑹),
EP promoted atoms (11) and FP stated promotions, distances
CL8NK 1.0797 / CL9NK 1.3559 as supplied. The repaired validator
was executed on a navigator record built from this tuple and
tier: structural_tuple, tier_assessment, and type_consistency
all pass.

Lean (`lean/ArsMajika.lean`, compiles exit 0 against oleans of
Trilattice and OperatorBridge built with the same stock 4.36.0
binary; `lean/Trilattice.olean`, `lean/OperatorBridge.olean`):
ReflexiveDomain with a Belnap16 instance (L = le_i upper sets,
selfmodel = reflexivity); SpecialFrobeniusAlgebra with the
carrier instance from Trilattice.delta/mu (frob_id by
mu_delta_id); JonesTower over Fin (16*(k+1)) levels with rank =
value and unbounded fixed points by omega (k = n,
value 16*(n+1)-1), step splits being first-projection pairs;
MoatTaxonomy over Int matrices reusing OperatorBridge swap2/diag2
with a sector classifier; ArsMajikaCompiler assembling domain,
tower, moat, winding = 1, and a bridge commutator over transposed
right action; SolomonicCompiledAPI with compile_api emitting
cyclic diagonal projectors/successors and zero_winding/seqax_lock
true by construction. compiledProjector idempotence at Dim=2 by
decide; compile_api_zero_winding by rfl. Axiom audit:
compiledProjector_idempotent_dim2 on [propext],
compile_api_zero_winding on no axioms, belnapFrobenius on
[propext, Quot.sound]. Scope note: JonesTower step splits are
first-projection pairs satisfying frob_id definitionally; the
nontrivial Frobenius content is the Belnap16 carrier instance.

Rust (`src/unified_stack.rs`, check `ars_majika_compiler`, 8/8
overall PASS): Gamma-eigenspace projectors P± verified
(idempotent, orthogonal, sum to identity); compile_api lossy
projection winding 1 → 0 with a legal SEQAX cycle on the compiled
surface; Abramelin mirror descent on Gibbs logits converges in
32 iterations to max error 5.35e-11 against the target weights;
HGA gate passes on the TFD vector (residual < 1e-9) and aborts on
an off-diagonal perturbation (residual > 1e-6); SATOR word square
verified rot180- and transpose-invariant. Defect found and fixed
during this run: the first Rust transient-norm value (29.00)
dropped the off-diagonal term of M^H M; corrected to the full
2x2 determinant, matching Python SVD at 40.02 (previous section).

## OS-native subsystems: catalog, inclosure walk, sandbox

Catalog registration (`test_catalog_registration` in
`src/unified_stack.rs`, via `catalog::register_entry`):
ars_majika, magnetohydrodynamics, and inclosure_construction
registered new (3) and round-trip exactly through
`primitive_from_glyph`/`IgTuple` glyph rendering.
key_of_solomon already exists in the static catalog with a
different tuple (catalog slots 2, 3, 11: 𐑾, 𐑬, 𐑴; specification
slots: 𐑩, 𐑗, 𐑷). Multiple inscriptions of one name coexist:
`register_entry` was adjusted to refuse only exact name+tuple
duplicates, so the specification inscription registers as a
second inscription under the same name (inscriptions=2 for
key_of_solomon, 1 for the other three), and the check verifies
that at least one inscription under each name round-trips to the
specification tuple. Registered new in a fresh process: 4.
Catalog size after registration: 8756. An earlier version of this
paragraph framed the two key_of_solomon tuples as a divergence;
corrected here and in `catalog.rs` to the multiple-inscription
semantics.

GPU inclosure walk (`src/gpu_inclosure_walk.rs`, REPL
`gpu_inclosure_walk [n]`, Tools menu entry): NVRTC kernel over
Reg16_3 canonical pack lanes, orbit [4, 0, 8, 9, 11, 15, 4] (carrier
pack [8,0,1,3,7,15,8] mapped N=1,T=2,F=4,B=8 to canonical bits;
an initial mapping under the LWE pack order placed orbit index 3
at 10 instead of 9 and was corrected before the recorded run).
At n=1000000: le_i ascent violations 0, truth_swap involution
failures 0, invol failures 0, meet_t idempotence failures 0,
lanes visited 1000000 in 1.81 ms kernel time; CPU control over
10000 lanes against imasm_core Reg16_3 gates: 0 mismatches.

Moat probe: the EP check in `unified_stack` now also reports the
mu-fuse trigger crossing time (first sampled t with
||exp(-i H_EP t)||_2 > 10) inside its detail line.

Solomonic sandbox (`test_solomonic_sandbox`): simulated guest
dispatch through successor-projector channels on the SEQAX FSM.
Legal cycle completes with winding back to 0 and chain verified;
a guest exiting to CLOSE without MU_FUSE_LICENSE is trapped by
the FSM transition guard; rollback truncates the chain to the
checkpoint hash; the trapped witness is archived with a SHA-256
hash over the guest action record (museum entry, length 64 hex).
The vox VM itself is not invoked by this check; guest actions are
data dispatched through the projector/successor surface, and that
boundary is stated in the check detail line. Full native stack
run after these additions: 10/10 checks PASS.

## Phase 0 twin and remaining internal items (added 2026-12-14, later)

Phase 0 digital twin (`test_hil_twin` in `src/unified_stack.rs`,
check 13/13 PASS): simulated coupled-resonator plant integrated by
RK4 (no physical hardware present in this environment, stated in
the check detail as simulated_plant=true hardware=false); sampled
covariances form the Gram readout (symmetric by construction);
K = -log Delta recovered from the Gram spectrum with
reconstruction error 3.33e-16 via full Jacobi eigendecomposition;
modular-flow analog conjugation preserves Frobenius norm;
conjugate-port stealth ratio (node2/node1 sampled power) 0.1914;
sector-switch cycle timing measured in-process; every control
cycle driven through the SEQAX machine with legal transitions,
winding returning to zero, and chain verification. This is a
software simulation of the HIL loop, not a hardware execution.

FactorSynthesis-internal items inspected and not modified in this
build: DC-suppression / H_EP contrast shaping of QFT1+HTSX
amplitudes, Gatekeeper dual-channel pruning in the square port,
product-tree batch GCD in the catalyst loop, and the internal
STITCH_3 partition of resident-glut. The seams for all four live
inside `vox_core::factor_synthesis` (590 lines) delegating to
`glut_system` (1070 lines, catalyst submodule) and the GFE
extractor, reached from `src/resident_glut.rs` (1560 lines) via
`FactorSynthesis::new`/`advance`. The amplitude skew in the
telemetry is a property of the prepared state distribution that
feeds extraction, not a diagnostic computed after it, so
reshaping it means changing preparation itself; the catalyst
GCD count at pipeline scale is already trivial (dependencies
are gcd-tested until the first certified candidate, typically
the first); and the square-port pruning would sit inside the
advance loop that currently certifies the 46-digit target.
Modifying those internals in this pass risks the one certified
large-N path in the stack. Pipeline-level equivalents that are
implemented and measured: sector routing by QS state (smooth =
bridge, large-prime partials = moat, dependencies = saturated),
in-process y_divisor invocation for the semiprimeorbit stage,
and exact certification of every candidate before MU_FUSE.

## Factorization pipeline pushed to the u64 limit

QS factor base widened from 15 primes (≤47) to the first 168
primes (≤997) with [u64; 3] parity masks and [u64; 8] combination
tracking (512 relation cap, 4M trial cap). Period stage switched
from the linear GPU scan in `BelnapModExp::find_period` to batched
`gpu_shor::order_bsgs` with an explicit table cap (m ≤ 20,000,000,
i.e. N ≤ 4e14 for the period stage; ratio reporting skipped above
1e10 where the classical period loop becomes the bottleneck).
An overflow panic at N≈1.2e19 in the QS gcd expressions
(`xu + n` exceeding u64) was found and fixed with u128 arithmetic.

Measured ladder (debug binary, wall times include boot; every
certified run has product_ok and all six certify fields true):

| N | Factors | Certified by | Wall |
|---|---|---|---|
| 8051 | 83 × 97 | projector, QS, period | 2.14 s |
| 100160063 | 10007 × 10009 | QS, period | 2.24 s |
| 1000036000099 (~1e12) | 1000003 × 1000033 | QS (2 relations), period BSGS r=41668083336 | 2.56 s |
| 100000980001501 (~1e14) | 10000019 × 10000079 | QS (1 relation), period BSGS r=7142925714386 | 11.61 s |
| 1000000016000000063 (~1e18, diff 2) | 1000000007 × 1000000009 | QS first-trial relation | 0.99 s |
| 999999943999999559 (~1e18, diff 70) | 999999937 × 1000000007 | QS first-trial relation | 1.03 s |
| 500000006500000021 (~5e17, diff 5e8) | 500000003 × 1000000007 | QS BP-168 (512 relations in 305150 trials) | 1.49 s |
| 11999999653000001491 (~1.2e19) | 2999999929 × 3999999979 | QS BP-168 (512 relations in 996014 trials) | 3.36 s |
| 17179869073805686889 (~1.7e19) | 3999999979 × 4294967291 | QS BP-168 (512 relations in 899046 trials) | 2.97 s |

Before the BP widening, the far-apart 5e17 target failed every
stage (0 relations in 2M trials over primes ≤47, period skipped
above the BSGS table cap, forms budget exhausted) in 1.15 s with
NO CERTIFIED FACTORIZATION. After widening it certifies through
QS in 1.49 s. Forms stage yielded no candidate in any run
(ambiguous forms found were principal/trivial-gcd or none within
the 5M-pair budget). Period stage carries up to N ≤ 4e14 by the
table cap; beyond that QS alone carries certification. The
remaining hard limit is the u64 API of the pipeline itself
(N < 1.8e19): beyond it, trial-strip QS smoothness over a 168
prime base and u128 arithmetic no longer apply, and a sieving
MPQS with BigUint arithmetic is the next engineering step, not
a parameter change.

## Arbitrary-precision pipeline (u64 limit removed)

`src/factor_pipeline.rs` rewritten over BigUint throughout: the
REPL argument parses an arbitrary-length decimal, projector trial
division and Legendre masks use BigUint residues, and
certification already ran on BigUint lanes. The QS stage is now a
sieving quadratic sieve: factor base the first 669 primes
(≤ 5000), Tonelli-Shanks roots of x² ≡ N (mod p) per prime,
log-weight sieve over batches of 2^21 candidates (up to 16
batches), exact small-prime stripping only for candidates passing
the log threshold, parity masks as [u64; 11] with combination
tracking over [u64; 16]. The period stage keeps the u64 BSGS path
below 2^64 and reports `skipped_above_u64_range` above it; the
forms stage runs on BigUint a_max from `(4N/3).sqrt()` with the
same pair budget. Measured targets (debug binary):

| N | Factors | Result | Wall |
|---|---|---|---|
| 8051 | 83 × 97 | certified, QS sieve (1024 relations, 2602 trials) | 2.06 s |
| 500000006500000021 (~5e17, far) | 500000003 × 1000000007 | certified, QS sieve (1024 relations, 63950 trials) | 1.98 s |
| 499999999998499999999181 (~5e23, beyond u64) | 499999999979 × 1000000000039 | certified, QS sieve (1024 relations, 6123251 trials) | 6.83 s |
| 499999999999993500000000000011 (~5e29) | 499999999999999 × 999999999999989 | certified, QS sieve (342 relations, 24 dependencies, batches exhausted) | 27.62 s |

Every certified run above passes the exact BigUint product check
and all six `factor_operator::certify` fields. The new limit is
candidate volume against smoothness density: relations per
million sieve candidates fall from about 16000 at 1e18 to about
10 at 5e29 (342 relations from 33554432 candidates), so larger
targets need more batches, a larger factor base, or polynomial
multiplier optimization (MPQS) rather than more trial stripping.
The period stage contributes nothing above 2^64 in the current
implementation; QS carries certification there.

## QS upgrades: multiplier selection and 1-large-prime harvesting

`stage_qs` now selects its multiplier empirically: each candidate
k in {1,2,3,5,6,7,10,11,14,15,21,22,30} is scored by total sieve
log-weight over a 2^18 sample interval of (x0+t)^2 - kN, and the
maximizing k runs the full sieve (measured picks: k=14 at 8051,
k=15 at the far 1e18 target, k=21 at 5e29). Candidates whose
stripped cofactor is a prime above the factor base (Miller-Rabin,
first 12 prime bases) are harvested as 1-large-prime partials
(state 7); pairs sharing the same large prime merge into a valid
square relation whose large-prime factor is carried explicitly
and folded into Y in dependency evaluation. Only smooth and
merged relations enter GF(2) elimination. A first version of
this merging omitted the large-prime factor from Y, so every
dependency involving a merged relation failed its congruence
(detected by instrumented debug output: congruence_holds=false
on the first dependencies while individual relations held);
fixed by tracking the merged large prime per relation.

Measured effects (debug binary): far 1e18 target now certifies
in the QS stage itself (first dependency gcds give both factors),
75698 trials, 8905 LP harvested, 512 merged, wall 6.0 s. The
5e29 target certifies via QS in 18215626 trials with 146065 LP
harvested and 804 merged (wall 90 s against 27.6 s for the
pre-LP smooth-only run: LP harvesting halves the trial count
but Miller-Rabin classification of harvested cofactors costs
more than it saves at 30 digits in this build). LP harvesting
is therefore a reach extension for regimes where full-smooth
relations starve below the dependency threshold, paid for in
classification time where they do not.

## Tripartite organism: Knowing, Uncoverer, Wormwood

Registry (`test_catalog_registration`, now 7 entries): knowing,
uncoverer, and wormwood registered alongside the previous four.
Knowing and wormwood already had static inscriptions, so each
now carries 2 inscriptions (uncoverer 1); the specification
tuples round-trip under every name (roundtrip_any). Catalog size
after registration in a fresh process: 8759.

Tensor algebra (`test_tripartite_tensor`): ordinal-max join per
axis over the catalog ORD tables, with the fidelity slot using
the thermal bottleneck rule (either operand thermal (they)
absorbs). Verified exactly: Uncoverer ⊗ Wormwood = Wormwood,
Knowing ⊗ Wormwood = Wormwood, and Knowing ⊗ Uncoverer =
⟨𐑦⋅𐑸⋅𐑩⋅𐑗⋅𐑐⋅𐑧⋅𐑔⋅𐑠⋅⊙⋅𐑫⋅𐑳⋅𐑷⟩ (quantum-coherent,
eternally stitched, slots 6/7 joined as 𐑔 and 𐑠).

Broadcast and stitch (`test_broadcast_stitch`): diagonal Gibbs
state purity Tr(rho^2) = 0.337934 (< 1, mixed); threefold tensor
broadcast marginals recover rho exactly; bridge-sector weight
under the mod-3 erasure mask is 0.430685. STITCH_3 split of a
random real 2x2 matrix under Gamma eigenspace projectors
reconstructs exactly (moat + bridge + two holo off-diagonal
blocks sum to the original); bridge commutator with transposed
right action has norm 0.2827 on a generic pair and 0 on the
identity pair.

semiprimeorbit boundary: the STITCH_3 partition of
resident-glut internals (B_holo/B_bridge/B_moat inside
FactorSynthesis) is not implemented in this pass. The pipeline
side already routes QS candidates through the corresponding
state classes (smooth = bridge sector, large-prime partials =
moat sector, dependencies = saturated [B]), and the 46-digit
target certifies through the unmodified resident-glut path.
Internal partition of FactorSynthesis is not implemented; the
pipeline-level equivalent (sector routing by QS state and by
producer) is implemented and measured instead. Final status of
the four internal items, after inspecting the seams in
`Vox/src/factor_synthesis.rs` (590 lines),
`Vox/src/glut_system.rs` (1070 lines, catalyst submodule
`glut_catalyst.rs`), and `src/resident_glut.rs` (1560 lines):
DC-suppression sits in preparation (the amplitude skew is a
property of the prepared state feeding extraction, reached via
`prepare_dialectic_gfe` and the circuit braid), not in a readout
seam that can be reshaped without changing extraction inputs;
Gatekeeper pruning as specified has no sound form on catalyst
residuals (a gcd hit requires a shared factor with unknown N,
so small-modulus agreement cannot prune without discarding
valid candidates); product-tree batch GCD targets a measured
non-bottleneck (the catalyst telemetry itself reports 80 gcds
in the 12.8 s run, against 36114 torus actions); internal
STITCH_3 partition would refactor the component advance loop
that currently certifies the 46-digit path. Of the four, two
sound subsets are now implemented and regression-tested: the
catalyst residual guard (gcd skipped by inspection for residual
0 or 1 tapes in `glut_catalyst.rs`) and sector tagging
(`sector` field on both FactorReturn types, derived from the
producer: prepared-glut to bridge, mpqs to moat, otherwise
holo; surfaced as a `sector=` token in the y_divisor evidence
line). Regression after those changes: y_divisor factor 91
unchanged apart from the sector token, factor_pipeline 8051
certified, factor_pipeline on the 46-digit target certified
through semiprimeorbit_prepared_glut with all certify fields
PASS (debug wall 2m 1.5 s).

DC-suppression and batch GCD implemented in a later pass, with
regression. DC-suppression (`Vox/src/gfe_circuit_braid.rs`): the
uniform common-mode amplitude mean across the four circuit labels
is subtracted (projector I - J/4), ordering weights are
|a_i - mean(a)|^2 renormalized to unit sum, and branch-axis
ordering sorts by the suppressed weights. Raw `output` and
`output_weights` are unchanged and still feed the inverse-recovery
(<=1e-12) and norm checks, which therefore still certify the raw
operator; the suppressed weights are stored as `ordering_weights`
and printed in telemetry (`dc-suppressed-weights=` in the
retained-circuit line, `circuit_ordering_weights=` in the Vox
gfe_factor_one probe). Unit test
`dc_suppression_renormalizes_and_promotes_by_ac_contrast` pins the
definition for all four input labels and the phase-sensitive case
where a zero-mass label outranks the small-mass label after DC
removal (raw dominant weight 0.9718 in every case). Batch GCD
(`Vox/src/glut_catalyst.rs`): one turn's residuals (1 or 2) now go
through `batch_common`, a single gcd of the product of nontrivial
residuals against n; batch gcd 1 sets all commons by inspection,
batch gcd > 1 falls back to individual gcds with the trivial-
residue guard, so filled commons are identical to per-residual
gcd and pair selection is unchanged. Gatekeeper small-modulus
pruning remains not implemented for the soundness reason above;
no rule of that form can prune catalyst residuals without
discarding valid candidates. Regression after DC-suppression and
batch GCD: Vox gfe_circuit_braid tests 2/2 PASS, y_divisor factor
91 certified (7 x 13, sector token present), factor_pipeline 8051
certified, factor_pipeline on the 46-digit target certified
through semiprimeorbit_prepared_glut with all certify fields PASS
(debug wall 2m 2.8 s). Everything else in the stack is implemented
and measured as recorded above.

Capped BigUint BSGS period stage (added 2026-12-14, later):
`winding_order_big_capped` in `src/winding_period.rs` searches
ord_n(a) with baby table min(ceil(sqrt(n)), cap) and giant steps to
cap, covering orders r < cap*(cap+1) at any n size (the existing
`winding_order_big` ties its table to ceil(sqrt(n)) and so reports
OutOfReach for every n above u64 at feasible caps). Unit test
`capped_order_finds_small_orders_above_cap_squared`: ord_2(2^64+1)
= 128 (OutOfReach at cap 10, Order(128) at cap 1000), small-case
cross-check ord_143(2) = 60 against brute force, NotInGroup and
zero-cap cases. `cargo test --bin g-momonados winding_period`:
6/6 PASS. Pipeline wiring: above u64 the period stage first
reports `method=biguint_bsgs_deferred_after_semiprimeorbit`, and
`stage_period_big` (cap 2,000,000, coverage r < 4.000002e12) runs
only after semiprimeorbit fails. First implementation ran the
capped BSGS inline before semiprimeorbit: the 46-digit target
then exceeded a 900 s timeout with no certified output (2M-entry
word-native table build in debug), against 2m baseline. After the
restructure: 46-digit target certified through
semiprimeorbit_prepared_glut, debug wall 2m 21.2 s, deferred line
present, period_big not reached; 8051 unchanged (gpu_bsgs,
period_r=1968); 2^64+1 = 274177 x 67280421310721 certified by QS
in 11.6 s debug, period_big correctly not reached. The
belnap_period_big line itself has not been observed live (every
tested target was certified by an earlier stage); its function is
covered by the unit test above.

Batch-GCD equivalence test and powerset bind helpers (added
2026-12-14, later): `Vox/src/glut_catalyst.rs` gains
`batch_gcd_tests::batch_common_matches_individual_gcd_on_all_paths`
constructing residuals through the catalyst's own `residual` on
LSB-first tapes and asserting batch commons equal individual gcds
in every path (zero-residual fallback, batch-gcd-above-1 fallback,
batch-gcd-1 inspection, single residuals, n = 10007 x 10009).
`cargo test --lib batch_common` in Vox: PASS. Regression:
y_divisor factor 91 and factor_pipeline 8051 certified after the
change. Separately, the pre-existing integration test
`tests/powerset_bind_laws.rs` never compiled (it imports
`powerset_bind`, `state_bind`, `state_unit`, which did not exist,
and had unannotated map literals). The three helpers are now
implemented in canonical `Vox/src/reentry_powerset.rs` (table-form
bind with missing entries empty; `state_unit(s,v)` stores the
(value, state) pair, `state_bind` continues stored pairs) and
re-exported from `G-mOMonadOS/src/reentry_powerset.rs`; the test
literals carry explicit `BTreeMap<(u8,u8), Held<(u8,u8)>>`
annotations. `cargo test --test powerset_bind_laws`: 3/3 PASS
(finite powerset laws over all 512 arrow pairs on 3 elements,
complete-state membership, missing-entry emptiness). Full
`cargo test` still stops at the pre-existing `point_switch`
example, which requires POINT_SOURCE_FILE at compile time;
lib/bin targets run explicitly. One lib test,
`ququart_decision::composed_modular_tests::
composed_lane_matches_nested_work_and_recovers_source_bound_
complex_state`, aborts with a stack overflow at the default test
thread stack; it passes in 6.71 s with RUST_MIN_STACK=512MB. The
overflow was verified pre-existing: with all session changes in
both repos stashed (clean HEAD), the test aborts identically;
`ququart_decision.rs` is untouched by this session in both repos.
A full lib suite run under RUST_MIN_STACK=512MB produced no
`test result` summary within a 1700 s bound, so no suite-wide
pass/fail total is claimed; the overflowing test itself passes
individually under the enlarged stack (6.71 s), and all other
tests run in this session (winding_period 6/6, powerset_bind_laws
3/3, Vox batch_common, gfe_circuit_braid 2/2) pass individually.

Producer/sector mapping in the actual code (for the STITCH_3
item): B_holo is the circuit-braid preparation
(`prepare_source_circuit_braid`, geometer_factor_extractor)
whose output amplitudes are the telemetry vector printed at
main.rs line 1037; B_bridge is the square-port/catalyst advance
in `advance_observed` (Vox factor_synthesis.rs) with catalyst
turns in `glut_catalyst.rs`; B_moat is the mpqs-relation-source
fallback selected inside the Vox synthesis when prepared-glut
support is empty (main.rs line 1070 records the empty-support
outcome). The partition exists functionally as producer and
component selection; explicit sector tags now ride on both
FactorReturn types and in the telemetry line, while internal
routing inside FactorSynthesis is unchanged, and the amplitudes
printed near main.rs line 1037 are circuit.output diagnostics,
not an input to extraction.

## SEQAX factorization pipeline (`src/factor_pipeline.rs`)

`factor_pipeline [N]` (default 100160063) drives the unified_stack
SEQAX machine through PREPARE → DELTA_SPLIT → CONSTRAIN → TASK →
MU_FUSE_LICENSE → CLOSE → IDLE, never skipping MU_FUSE_LICENSE.
Stages: 95-prime projector sieve with Legendre mask; quadratic
sieve over a 15-prime factor base with SIXTEEN_3 claim-pack state
tracking per candidate (0 untested, 1 stripped, 3 smooth,
7 colliding partial) and GF(2) dependency elimination to a
congruence of squares; reduced quadratic forms of discriminant
-4N with ambiguous-form gcd checks; period extraction through
belnap_shor (hosted GPU order) plus the 2:1 coherence ratio from
run_belnap_shor; certification by exact BigUint product and
factor_operator::certify (all six fields) at MU_FUSE_LICENSE.
Failed stages are archived in the museum log line of the report.

Measured runs (debug binary, wall time includes boot banner):

```
factor_pipeline: N=100160063
  [PREPARE projector_sieve] channels=95 trial_division_found=false legendre_neg=55 legendre_pos=40
  [DELTA_SPLIT qs_inclosure] trials=2000000 relations=4 dependencies=1 states[0,1,3,7]=[2512234,1487326,4,436]
  [CONSTRAIN quadratic_forms] forms_checked=5000001 ambiguous_found=0 budget_exhausted=true
  [TASK belnap_period] bits=28 period_r=8345004 belnap_coherence_ratio=2.0000
    stage qs: candidate 10007 x 10009 = 100160063
    stage period: candidate 10007 x 10009 = 100160063
  [MU_FUSE_LICENSE certify] product_ok=true reconstruction=true classical=true/true coupling=true symmetric=true fixed_point=true all_pass=true
  [CLOSE] seqax_state=Idle winding=0 chain_verified=true museum_entries=2
    museum: stage projector: no candidate
    museum: stage forms: no candidate
  CERTIFIED FACTORIZATION 100160063 = 10007 x 10009 (stage qs_inclosure_lattice)
```
wall 2.241 s for the 100160063 run.

```
factor_pipeline: N=8051
  [PREPARE projector_sieve] channels=95 trial_division_found=true legendre_neg=13 legendre_pos=9
  [DELTA_SPLIT qs_inclosure] trials=2000000 relations=38 dependencies=33 states[0,1,3,7]=[2302259,1696409,38,1294]
  [CONSTRAIN quadratic_forms] forms_checked=5251 ambiguous_found=1 budget_exhausted=false
  [TASK belnap_period] bits=14 period_r=1968 belnap_coherence_ratio=2.0000
    stage projector: candidate 83 x 97 = 8051
    stage qs: candidate 83 x 97 = 8051
    stage period: candidate 83 x 97 = 8051
  [MU_FUSE_LICENSE certify] product_ok=true reconstruction=true classical=true/true coupling=true symmetric=true fixed_point=true all_pass=true
  [CLOSE] seqax_state=Idle winding=0 chain_verified=true museum_entries=1
    museum: stage forms: no candidate
  CERTIFIED FACTORIZATION 8051 = 83 x 97 (stage projector_trial_division)
```
wall 2.143 s for the 8051 run. The single ambiguous form at
8051 is the principal form (gcd trivial), so the forms stage
records no candidate there; at 100160063 the form enumeration
exhausts its 5M-pair budget with no ambiguous form found. Both
failures are museum-logged, and certification in both runs comes
from stages whose candidates agree exactly.
