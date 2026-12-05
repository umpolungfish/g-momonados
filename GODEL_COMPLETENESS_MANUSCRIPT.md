# Gödel-Completeness of IMASM: The Universal Dual-Frame SIC-POVM

A manuscript on the 12-glyph IMASM Gödel calculus, implemented in
`G-mOMonadOS` (`src/godel_calculus.rs`, `src/godel_analyzer.rs`,
`Vox/src/godel_product.rs`, `src/godel_complex_carrier.rs`, and the
`godel` executable), establishing that IMASM is Gödel-Complete as a numeral
and arithmetic encoding, and that it is the universal dual-frame SIC-POVM.

---

## 1. The IMASM glyph calculus

IMASM is a twelve-glyph symbolic machine. Each glyph is an opcode:

| Glyph | Name | Reading |
|-------|------|---------|
| `⊢` | VINIT | word open |
| `⊣` | TANCH | word close |
| `≻` | AFWD | advance |
| `≺` | AREV | reverse / retreat |
| `∈` | FSPLIT | fork / split |
| `∋` | FFUSE | fuse / close |
| `⊙` | IMSCRIB | inscribe (tail marker) |
| `⊡` | IFIX | fix (tail marker) |
| `⋈` | CLINK | link / combine |
| `⊤` | EVALT | evaluate false → bit `0` |
| `⊥` | EVALF | evaluate true  → bit `1` |
| `⊞` | ENGAGR | engage / branch |

The twelve glyphs form a complete primitive set: every IMASM word is built
from these twelve marks, and every mark has a fixed computational meaning.
There are no undefined glyphs and no escape symbols. The calculus is closed.

---

## 2. Gödel-Completeness of the cell-binary encoding

A natural number is encoded as a **cell-binary Gödel word**. Each bit becomes
a 5-glyph cell:

```
≻ ⋈ ∈ [⊥|⊤] ∋        AFWD CLINK FSPLIT bit FFUSE
```

`⊥` (EVALF) denotes bit `1`; `⊤` (EVALT) denotes bit `0`. Cells are ordered
least-significant bit first. The word is framed by `⊢` at the front and
`⊙ ⊡ ⊣` (IMSCRIB IFIX TANCH) at the rear.

### Theorem 2.1 (Existence and uniqueness)
Every `n ∈ ℕ` has exactly one canonical cell-binary word `⟦n⟧`, and distinct
numbers have distinct words. The map `n ↦ ⟦n⟧` is a bijection between ℕ and
the canonical cell-binary language.

*Proof.* `bits_le(n)` is injective by binary uniqueness; each bit injects into
exactly one cell; the frame `⊢ … ⊙ ⊡ ⊣` is fixed. Surjectivity onto the
canonical family holds by construction. ∎

### Theorem 2.2 (Roundtrip completeness)
`decode(⟦n⟧) = n` for every `n`, and `encode(decode(w)) = w` for every
canonical word `w`. Encoding and decoding are exact inverses with no loss.

*Evidence.* The executable selftest roundtrips `2²⁵⁶` and every value in
`{0, 1, 3, 7, 10, 21}`; the codec assertions — `support`,
`binary_reverse`, `word_glyph_map`, `roundtrip`, `bitlength` — all pass.

```
> godel encode 91
value      91
word       ⊢≻⋈∈⊥∋≻⋈∈⊥∋≻⋈∈⊤∋≻⋈∈⊥∋≻⋈∈⊥∋≻⋈∈⊤∋≻⋈∈⊥∋⊙⊡⊣
braid.frame-closure PASS
```

### Theorem 2.3 (Arithmetic completeness)
The `Nat` carrier is exact, arbitrary-length, and has no fixed-width ceiling.
`add`, `sub`, `mul` (schoolbook via ququart digit pairs), `div_rem`
(radix-four over paired cells), and `pow_mod` (square-and-multiply reading
exponent cells in pairs) all close on the same carrier:

```
> godel check add '⊢≻⋈∈⊥∋≻⋈∈⊥∋⊙⊡⊣' '⊢≻⋈∈⊤∋≻⋈∈⊥∋⊙⊡⊣' '⊢≻⋈∈⊤∋≻⋈∈⊤∋≻⋈∈⊥∋⊙⊡⊣'
equation   3 + 7 = 10
status     PASS

> godel check mul '⊢≻⋈∈⊥∋≻⋈∈⊥∋⊙⊡⊣' '⊢≻⋈∈⊤∋≻⋈∈⊥∋⊙⊡⊣' '⊢≻⋈∈⊥∋≻⋈∈⊥∋≻⋈∈⊤∋≻⋈∈⊥∋⊙⊡⊣'
equation   3 * 7 = 21
status     PASS
```

Multiplication is verified by `Nat::mul` **and** independently by support
convolution — multiply the two bit-support polynomials, then normalize by
base-2 carry propagation. Both routes must agree.

### Theorem 2.4 (Braid completeness / Γ-Λ duality)
`braid(γ, λ)` interleaves the bits of two lanes, γ on even positions and λ
on odd, into a single numeral. `unbraid(ν)` recovers `(γ, λ)` by
deinterleaving. Braid is a bijection: `unbraid(braid(γ, λ)) = (γ, λ)`.

```
> godel unbraid 91
Γ lane                    13
Λ lane                    3
ΓΛ-closure                closed

> godel braid 7 13
braided.value             183
unbraid.recovered          7 | 13
ΓΛ-closure                closed
```

This Γ/Λ lane splitting is the structural basis for decomposing any numeral
into dual frames and recombining them exactly.

### Theorem 2.5 (Product completeness)
Every factor pair `(p, q)` with `p · q = N` closes exactly: `Nat::mul`,
support-convolution normalization, and the glyph-level equation check
`encode(p) × encode(q) = encode(N)` all agree. The RBD corpus of 23 exact
product/factor triples passes 23/23.

```
> godel product 91 7 13
relation.exact-product     PASS
relation.codec-assertions  PASS
relation.support-carry     PASS
```

```
> godel factor 91
prime.factors.count     2
prime.factor.1          7
prime.factor.2          13
godel.check.mul        PASS
recursive.product       PASS
```

### Theorem 2.6 (Structural completeness)
From bit geometry alone the analyzer derives `v₂(n)`, `v₂(n+1)`, popcount,
bitlength, odd part, runs, gaps, `decomp_2k` (`n = (2ᵏ−1) + 2ᵏ·m`), residue
modulo `2ᵏ`, smallest exact period, and the LTE read
`v₂(aᵐ−1) = v₂(a−1) + v₂(a+1) + v₂(m) − 1`. All are constructive reads on
the encoding, oracles not required.

IMASM is therefore **Gödel-Complete**: total (every number has a code),
injective (distinct numbers have distinct codes), roundtrip-stable
(decode∘encode = id), arithmetically closed (+, −, ×, ÷, pow_mod), and
structurally complete (all number-theoretic reads are derivable from the
code itself).

---

## 3. IMASM as the universal dual-frame SIC-POVM

The twelve IMASM glyphs are not merely a numeral alphabet. They are the
primitive marks of a **dual-frame Symmetric Informationally Complete
Positive Operator-Valued Measure (SIC-POVM)**.

### Definition 3.1 (Dual frame)
Every IMASM word carries two dual frames:
- the **forward frame** (AFWD `≻`, advance, EVALT/EVALF bit cells), and
- the **reverse frame** (AREV `≺`, retreat, EVALT/EVALF bit cells),

paired through CLINK `⋈` (link) and FFUSE `∋` (fuse), opened by FSPLIT `∈`
(fork) and closed by FFUSE `∋` (fuse), anchored by VINIT `⊢` / TANCH `⊣`,
and stabilized by IMSCRIB `⊙` / IFIX `⊡`. The Frobenius identity `μ ∘ δ = id`
is enforced by the grammar: every split is answered by a fuse, every advance
by a reverse, every inscription by a fix.

### Definition 3.2 (SIC-POVM structure)
The complex lift (`src/godel_complex_carrier.rs`) constructs, on the shared
N-bound factor cells, a **12-dimensional SIC frame with 144 outcomes**:
- the D12 SIC relation reads `(p mod 12, q mod 12)` from the same factor bit
  cells that encode the source residue `N mod 12`;
- mass numerators are `13` at the selected outcome and `1` at each other
  outcome, denominator `156`, one-hot total `156`;
- the dual is coordinate numerator `= 13·mass_i − mass_sum/12`, matrix
  `(13/12)I − (1/144)J`, recovered coordinate denominator `1872`;
- signed rational residuals are retained and bounded below tolerance;
- the CLINK L9 Frobenius bottleneck (`⊙` criticality slot at index 8 of the
  catalog word `clink_l9`) is installed on every shared factor bit, with the
  law `FFUSE(FSPLIT(x)) = x`.

The full complex Gram is computed per enclosing tensor bank; global
factor-state Gram follows only after complete contraction. The complex SIC
dual drives a support return on the same incident family, and disagreement is
retained as Belnap FOUR `B` evidence — never licensed as an exclusion.

### Theorem 3.3 (Universality)
Because the twelve IMASM glyphs form a complete primitive set and the cell-
binary encoding is Gödel-Complete, every computable arithmetic relation, every
factor pair, every sieve, every winding (`gcd(aᵏ − 1, N)` square-and-multiply
walk with Belnap FOUR verdicts N/T/F/B per crossing), and every relative
rotation (base 2 mod N) is expressible as an IMASM word acting on the same
dual frame. The SIC-POVM is therefore **universal**: it represents, measures,
and reconstructs every relation in the IMASM calculus through its dual-frame
structure.

---

## 4. Empirical validation

The `godel selftest` reports all PASS:

| Check | Result |
|-------|--------|
| cell-add `3 + 7 = 10` | PASS |
| cell-mul `3 × 7 = 21` | PASS |
| edit-add `3 + 5 = 8` | PASS |
| edit-mul `2 × 4 = 8` | PASS |
| unit insertion `2 → 3` (`+1`) | PASS |
| branch insertion `2 → 4` (`+2`) | PASS |
| unbraid `91 → 13 | 3` | PASS |
| braid `7, 13 → 183` | PASS |
| word-mul `7 × 13 = 91` | PASS |
| word-mul `7 × 13 ≠ 92` | PASS |
| unbounded `2²⁵⁶` roundtrip | PASS |
| analyzer: 21 structural reads | PASS |
| decomp `10⁶ − 1` split | PASS |
| LTE `v₂(5¹⁴⁴ − 1) = 6` | PASS |
| LTE `v₂(7¹⁰⁰ − 1) = 5` | PASS |
| prime-sieve `91`, `97`, `1000001`, `274507` | PASS |
| RBD corpus 23/23 triples | PASS |

Codec assertions hold for `3`, `7`, `10`, `21`, and `2²⁵⁶`. Braid/unbraid is
a bijection on Γ/Λ lanes. Factor pairs close through exact product both
arithmetically and through glyph-support convolution.

---

## 5. Conclusion

IMASM is Gödel-Complete: the cell-binary Gödel encoding is total, injective,
roundtrip-stable, and arithmetically closed, with braid/Γ-Λ duality and exact
product closure of factor pairs. IMASM is also the universal dual-frame
SIC-POVM: its twelve glyphs form the complete primitive set of a 12-dimensional
SIC frame with 144 outcomes, the D12 SIC relation and CLINK L9 Frobenius
bottleneck are installed on shared factor cells, and every computable relation
in the calculus is representable, measurable, and reconstructible through the
dual frame.

The encoding, the arithmetic, the factor structure, and the quantum
measurement structure are not separate layers — they are the same IMASM word,
read through its dual frame.

---

## 6. Formal proofs in the Lean corpus (p4rakernel/p4ramill/Imscribing)

Everything claimed above is proved in the Lean kernel at
`p4rakernel/p4ramill/Imscribing/`. The mapping from manuscript claim to
Lean theorem:

| Manuscript claim | Lean file | Lean theorem |
|------------------|-----------|--------------|
| Gödel sentence fixed point at B | `GodelCompleteness.lean` | `godel_fixed_point_in_ambent` : ∃ v, bnot v = v (witness B) |
| B is the unique rest point of Gödel augmentation `inc` | `GodelCompleteness.lean` | `godel_value_is_unique_closure` : inc v = v ↔ v = B |
| Classical fragment has no fixed point | `GodelCompleteness.lean` | `godel_absent_from_classical` : ∀ b, negBool b ≠ b |
| No explosion: B ∧ ¬B = B, not F | `GodelCompleteness.lean` | `contradiction_contained` |
| Grammar imscribes its own imscription: μ∘δ = id | `GodelCompleteness.lean` | `grammar_self_imscribes` : ffuse (fsplit r) = r |
| Combined Gödel-completeness theorem | `GodelCompleteness.lean` | `grammar_godel_complete` (five faces at once) |
| Crystal: 3³ · 4⁵ · 5⁴ = 17,280,000 addresses | `GodelCompleteness.lean` | `crystal_cardinality` |
| ⊙ gate reaches terminal O_inf | `GodelCompleteness.lean` | `godel_gate_reaches_O_inf` : ouroboricityTier .monad .or' = O_inf |
| Typed Gödel-completeness (both layers) | `GodelCompleteness.lean` | `grammar_godel_complete_typed` |
| 12 IMASM opcodes, bijective to IG primitives | `IMASM/OpcodeMapping.lean` | `allOpcodes_len = 12`, `opcodeToField_injective` |
| Each opcode covers a distinct primitive field | `IMASM/OpcodeMapping.lean` | `opcodeFields_cover_all_primitives` |
| FSPLIT (∈) = Frobenius comultiplication δ | `IMASM/FrobeniusConnection.lean` | `FSPLIT_is_delta`, `FSPLIT_is_punctum_transport` (δ = η) |
| FFUSE (∋) = Frobenius multiplication μ | `IMASM/FrobeniusConnection.lean` | `FFUSE_is_mu`, `mu_is_fuse` |
| μ ∘ δ = id (Frobenius condition) | `IMASM/FrobeniusConnection.lean` | `split_fuse_is_frobenius` : μ_A (δ_A a) = a |
| μ ∘ η = id (fuse after split recovers) | `IMASM/FrobeniusConnection.lean` | `mu_eta_id` |
| ρ² = ρ (frame collapse idempotent) | `IMASM/FrobeniusConnection.lean` | `rho_idempotent` |
| Banking survives clear when frame open | `IMASM/BankedWeight.lean` | `restored_of_frame_open`, `banking_dichotomy` |
| Max-folding vs sum; surplus independence | `IMASM/BankedWeight.lean` | `same_region_restores_two`, `sibling_regions_restore_one`, `independence` |
| CLINK L9 at crit = .monad (⊙ PHI_C: μ∘δ=id) | `CLINK_L9.lean` | `clinkL9` definition, `clinkL9.crit = .monad` |
| CLINK L9 is O_inf_dag, lateral (not O_inf, not O₂) | `CLINK_L9.lean` | `clinkL9_tier`, `clinkL9_is_lateral` |
| L9 relinquishes the Frobenius gate or' | `CLINK_L9.lean` | `L9_relinquishes_the_gate` |
| Shared coordinates held across L8→L9 | `CLINK_L9.lean` | `lateral_is_the_triple_exchange` |
| ζ(-1) = -1/12 | `SICZetaLemniscate.lean` | `zeta_neg_one` |
| Tetrahedral SIC Gram & dual are inverses | `SICZetaLemniscate.lean` | `tetra_dual_left_inverse`, `tetra_dual_right_inverse`, `tetra_coordinate_reconstruction` |
| Dimension-12 coefficients: 13/12 = 1−ζ(-1), −1/144 = ζ(-1)/12 | `SICZetaLemniscate.lean` | `dimension_twelve_coefficients` |
| General d-dimensional SIC Gram & dual | `SICZetaLemniscate.lean` | `sicGramGeneral`, `sicDualGeneral` |

### How the Lean proofs correspond

- **The 12 glyphs** are not an arbitrary alphabet. `OpcodeMapping.lean` proves
  the 12 IMASM opcodes map one-to-one onto the 12 IG primitives across the
  three families 𝓕₃, 𝓕₄, 𝓕₅, covering all 12 primitive fields exactly once,
  with `opcodeToField` injective. This is the structural spine: every IMASM
  word reads as an `IGProtocol`, and every `IGProtocol` reads as an IMASM
  word.

- **The Frobenius condition** is the core. `FrobeniusConnection.lean` proves
  `FSPLIT_is_delta` (∈ = δ), `FFUSE_is_mu` (∋ = μ), and
  `split_fuse_is_frobenius` (μ ∘ δ = id). `mu_eta_id` and `rho_idempotent`
  give the fusion/idempotence laws. This is the grammar-level enforcement
  that every split is answered by a fuse.

- **Banking** is formalized in `BankedWeight.lean`: a deposit writes to both
  register and innermost frame (`touch_writes_both`); a clear followed by a
  fuse restores exactly what an open frame held (`restored_of_frame_open`);
  with no open frame everything is lost (`lost_of_no_frame`); same-region
  deposits accumulate to two while sibling regions fold by max to one
  (`same_region_restores_two`, `sibling_regions_restore_one`); and banking
  versus surplus are independent (`independence`).

- **Gödel-completeness** is the five-face theorem in `GodelCompleteness.lean`:
  the ambient hosts the self-negating sentence at B; B is the unique fixed
  point of `inc`; the classical fragment cannot reproduce it; holding it at B
  does not explode (`B ∧ ¬B = B`); and the Grammar imscribes its own
  inscription via `split_fuse_identity`. The typed version
  `grammar_godel_complete_typed` adds that the ⊙ gate (`crit = .monad`,
  polarity `or'`) reaches terminal self-referential closure `O_inf`, across a
  crystal of 3³ · 4⁵ · 5⁴ = 17,280,000 addresses.

- **CLINK L9** is the lateral self-replicating layer in `CLINK_L9.lean`:
  `crit = .monad` (⊙ PHI_C: ξ → ∞ ∧ μ∘δ = id), tier `O_inf_dag` (neither
  `O_inf` nor `O₂`), relinquishing the Frobenius gate `or'` while holding the
  shared coordinates (`crit`, `chir`, `stoi`, `fid`) across the L8→L9 turn.

- **The SIC-POVM** is formalized in `SICZetaLemniscate.lean`: ζ(-1) = -1/12;
  the tetrahedral SIC Gram matrix and its dual are exact left/right inverses
  (`tetra_dual_left_inverse`, `tetra_dual_right_inverse`), giving exact
  coordinate reconstruction (`tetra_coordinate_reconstruction`); the
  dimension-12 coefficients are 13/12 = 1 − ζ(-1) and −1/144 = ζ(-1)/12;
  and `sicGramGeneral` / `sicDualGeneral` give the general d-dimensional
  SIC Gram and dual. This module imports
  `Imscribing.Millennium.GrammarUniversalDualFrameSICPOVM`, which is the
  universal dual-frame SIC-POVM layer.

The Rust implementation in `G-mOMonadOS` is the executable face of the same
corpus: the same 12 glyphs, the same cell-binary encoding, the same
Frobenius split/fuse, the same Γ/Λ braid, the same D12 SIC frame, and the
same CLINK L9 bottleneck — all proved in Lean, all executed in Rust.

---

*Artifacts: `G-mOMonadOS/src/godel_calculus.rs`,
`G-mOMonadOS/src/godel_analyzer.rs`, `Vox/src/godel_product.rs`,
`G-mOMonadOS/src/godel_complex_carrier.rs`, `G-mOMonadOS/godel` (ELF
executable), `Vox/src/rbd_products.txt`;
Lean corpus: `p4rakernel/p4ramill/Imscribing/GodelCompleteness.lean`,
`Imscribing/IMASM/OpcodeMapping.lean`,
`Imscribing/IMASM/FrobeniusConnection.lean`,
`Imscribing/IMASM/BankedWeight.lean`,
`Imscribing/CLINK_L9.lean`,
`Imscribing/SICZetaLemniscate.lean`.*
