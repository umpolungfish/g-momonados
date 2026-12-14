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

Part C (full recovery at d=64, m=96) was still running in the
background rerun when this section was written, contending with the
original bench512 process. Its result is appended on completion;
until then no recovery claim is made for m=96 from this bench. The
d=40,m=48 recovery in the previous section remains the largest
full exact recovery on record here.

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
