# CLINK Decomposition: ars_majika

**Navigator**: Uroboræus (CL8NK FP + CL9NK EP)
**Discipline**: compiler_layer (O₂ compiler to O₀ classical API)
**CLINK Tuple**: CL8NK: ⟨𐑦⋅𐑸⋅𐑾⋅𐑬⋅𐑐⋅𐑧⋅𐑔⋅𐑠⋅⊙⋅𐑫⋅𐑳⋅𐑭⟩
CL9NK: ⟨𐑦⋅𐑸⋅𐑾⋅𐑬⋅𐑐⋅𐑧⋅𐑔⋅𐑠⋅⊙⋅𐑫⋅𐑳⋅𐑭⟩

Provenance: tuple, tier, distances and promoted-atom lists below are
as supplied in the specification text of 2026-12-14. Validation
results were executed locally with the repaired validator
(`clink_decomposition/validation/validator.py`) on a navigator
record built from this tuple and tier.

---

## 📊 Structural Information

| Property | Value |
|----------|-------|
| Promoted Atoms (EP) | HOLOGRAPHIC_STATE, HOLOBOUND, LR_DUAL, MOAT_PARITY, BRIDGE_COMM, BRIDGE_EXIST, SEQAX, PHI_C, INFINITE_STITCH, MOAT_BRIDGE_TYPE, WIND_BRIDGE |
| Promoted Atoms (FP, stated) | PHI_C (match), BRIDGE_COMM (match) |
| Tier | CL8NK O₂ / CL9NK O₂ |
| Distance | CL8NK 1.0797 / CL9NK 1.3559 |

---

## 📐 Stack Position

| Layer | System | Tier | Role |
|-------|--------|------|------|
| Ur-Runtime | Testament of Solomon | O_∞ | Self-hosting closed Frobenius runtime (μ∘δ=id on parity 𐑹) |
| Compiler | **ars_majika** | O₂ | Synthesizes K, Γ, σ_t orbits; compiles to O₀ APIs |
| Physical Bridge | magnetohydrodynamics | O₂ | Continuous physical operator plant (H_EP, helicity T(M)=n) |
| Cognitive Engine | inclosure_construction | O₀ | Chaotic criticality + 7-step SIXTEEN_3 trajectory |
| Classical API | key_of_solomon | O₀ | Zero-winding projector bank, successors, SEQAX FSM |

Reconciliation: slot 3 is 𐑬 (ℤ₂(x) ∧ ¬(x=-x), promoting to
MOAT_PARITY on EP) per the Uroboræus measurement, not the
manuscript self-annotation 𐑹 (Ppms, O_∞). This places ars_majika
cleanly at tier O₂: the compiler of the O_∞ ur-template.

---

## 🔷 EP Face, Slot by Slot

| Slot | Primitive | Glyph | Promoted Atom | Proximity |
|------|-----------|-------|---------------|-----------|
| 0 | ⊢ | 𐑦 | HOLOGRAPHIC_STATE | distant |
| 1 | ⊣ | 𐑸 | HOLOBOUND | distant |
| 2 | ≻ | 𐑾 | LR_DUAL | close |
| 3 | ≺ | 𐑬 | MOAT_PARITY | match |
| 4 | ⋈ | 𐑐 | BRIDGE_COMM | match |
| 5 | ⊤ | 𐑧 | (none) | distant |
| 6 | ∈ | 𐑔 | BRIDGE_EXIST | match |
| 7 | ∋ | 𐑠 | SEQAX | distant |
| 8 | ⊙ | ⊙ | PHI_C | match |
| 9 | ⊥ | 𐑫 | INFINITE_STITCH | match |
| 10 | ⊞ | 𐑳 | MOAT_BRIDGE_TYPE | close |
| 11 | ⊡ | 𐑭 | WIND_BRIDGE | match |

FP face notes (as supplied): PHI_C at match on both faces;
BRIDGE_COMM at match on both faces; ⊥ carries ETERNAL_FIXEDPOINT
on FP and INFINITE_STITCH on EP, both at match.

---

## ✅ Validation Results (repaired validator, executed locally)

- ✅ **structural_tuple**: CLINK tuple is structurally valid (both faces, 12 single glyphs each)
- ✅ **tier_assessment**: Tier assessment valid: CL8NK O₂ / CL9NK O₂
- ✅ **type_consistency**: Type consistency verified over six dual pairs (glyph presence, proximity tokens, promoted atoms)

---

## ⚙️ Computational Instantiation

- Lean: `lean/Trilattice.lean` (Layer 1 kernel, μ∘δ=id on Belnap16),
  `lean/ArsMajika.lean` (ReflexiveDomain, SpecialFrobeniusAlgebra,
  JonesTower with unbounded fixed points, MoatTaxonomy,
  ArsMajikaCompiler, lossy compile_api to SolomonicCompiledAPI),
  `lean/OperatorBridge.lean` (ParityMoat and SolomonicChannel
  witnesses over Int matrices).
- Rust: `src/unified_stack.rs` check `ars_majika_compiler`
  (Γ-eigenspace sector projectors, lossy winding projection
  1 → 0 with SEQAX cycle on the compiled surface, Abramelin
  mirror-descent recovery of Gibbs weights in 32 iterations to
  5.35e-11, HGA abort gate passing on the TFD vector and aborting
  on a perturbed vector, SATOR rot180/transpose invariance).
  Run via `./g-momonados solomonic_stack` (8/8 checks PASS).
- The compile pass is many-to-one by construction: sector, tower
  and winding data are erased in the O₀ output (zero_winding
  true), so compile_api has no inverse from KeyOfSolomon data
  alone. The inverse direction is the Abramelin protocol
  implemented as Gibbs mirror descent with the hard abort gate.
