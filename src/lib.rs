//! Host-testable surface of the kernel.
//!
//! The kernel is a bare-metal binary, which is why `braid_protocol`'s dual pair
//! was written correctly and then never checked: there was nowhere to run it.
//! A dual that has never been closed is a claim, not a verification, and the
//! Frobenius condition is the one thing this module exists to make checkable.
//!
//! Only the portable modules are carried here. Nothing that touches serial,
//! interrupts, the entry point or the halt is included, but cargo does build
//! this target alongside the binary.
//!
//! Author: Lando⊗⊙perator

#![cfg_attr(not(feature = "hosted"), no_std)]
#![allow(uncommon_codepoints)]
#![allow(dead_code)]
#![allow(non_snake_case)]

pub mod horizon_filtration;
extern crate alloc;
pub use vox_core::ordering;

#[cfg(feature = "hosted")]
#[path = "../../p4rakernel/bridge/client.rs"]
pub mod lean_kernel;

#[cfg(feature = "hosted")]
pub mod conventional_translation;
#[cfg(feature = "hosted")]
pub mod conventional_spectrum;
pub mod idempotent_moment;
#[cfg(feature="hosted")]
pub mod source_braid_state;
pub mod idempotent_projector;
#[cfg(feature="hosted")]
pub mod godel_complex_carrier;
#[cfg(feature="hosted")]
pub mod reentry_wells;
#[cfg(feature="hosted")]
pub mod conventional_protocol;
#[cfg(feature="hosted")]
pub mod ququart4;
pub mod idempotent_point;
pub mod belnap;
pub mod parasm;

// Local godel modules (copied from Vox)
pub mod godel_calculus;
pub mod godel_analyzer;
// godel_support is a submodule of godel_calculus
pub mod prime_tool_logic;
pub mod semiprime_tool_logic;
pub mod factor_routes;
#[cfg(feature = "hosted")]
pub mod semiprimeorbit;
#[cfg(feature = "hosted")]
pub mod arbitrary_factor;
pub mod afa_semiprime;

#[cfg(feature = "hosted")]
pub mod runtime_nesting;
pub mod word_tape;

#[cfg(feature = "hosted")]
#[path = "../point_build.rs"]
pub mod point_build;
#[cfg(feature = "hosted")]
pub mod source_braid_contraction;
#[cfg(feature = "hosted")]
pub mod horn_torus_carrier;
pub mod reentry_powerset;
pub mod baked_resident;
#[cfg(feature="hosted")]
pub mod baked_point;
#[cfg(feature = "hosted")]
pub mod gpu_ecm_word;
#[cfg(feature = "hosted")]
pub mod factor_observable;
#[cfg(feature = "hosted")]
pub mod gpu_ecm;
pub mod gpu_rho;
pub mod gpu_rho_ml;
pub mod native_numeral;
pub mod numeral_encodings;
pub mod phase_unbraid;
pub mod reversible_modular;
pub mod fibonacci_shor_plan;
pub mod recycled_carrier;
pub mod anyon_local;
pub mod anyon_pair;
pub mod anyon_fusion_kernel;
pub mod anyon_qutrit;
pub mod anyon_ququart;
pub mod ququart_factor;
pub mod ququart_reentry_clock;
pub mod ququart_work;
#[cfg(feature = "hosted")]
pub mod sic;
#[cfg(feature = "hosted")]
pub mod belnap_residual;
#[cfg(feature = "hosted")]
pub mod belnap_integration;
pub mod anyon_weave;
pub mod factor_phase;
pub mod tokens;
pub mod word_nesting;
pub mod token_refinement;
pub mod factor_relation;
pub mod binary_membrane;
#[cfg(feature = "hosted")]
pub mod gpu_graph;
pub mod braid_protocol;
pub mod vox;
pub mod period_finding_ecdlp;
pub mod secp256k1_unwinder;
pub mod factor_membrane;
/// Separate bounded IMASM-word-only factorization entry point.
pub mod pure_topological_factor;

#[cfg(feature = "hosted")]
pub mod membrane_family;
#[cfg(feature = "hosted")]
pub mod gpu_glut;
#[cfg(feature = "hosted")]
pub mod lwe_dual_navigate;

#[cfg(all(test, feature = "hosted"))]
mod braid_frobenius_tests;
mod btc_key_deriver;

#[cfg(test)]
mod godel_calculus_tests {
    use super::{godel_analyzer, godel_calculus};

    #[test]
    fn vendored_godel_calculus_selftest() {
        assert!(godel_calculus::selftest_report().is_ok());
        assert!(godel_analyzer::selftest_report().is_ok());
    }
}

pub mod ququart_decision;
pub mod ququart_folded_work;
pub mod ququart_symbolic;
pub mod arm_trap;
pub mod whole_register_phase;
pub mod factor_synthesis;
pub mod resident_glut;
pub mod resident_frame;

#[cfg(feature = "hosted")]
pub mod codex_isomorphism;
pub mod godel_winding;
pub mod godel_semiprime3;

// Prime Whorl Stage 6; operates inside the library's crate-private WordTape boundary.
#[cfg(feature = "hosted")]
pub mod whorl_sic_native;

// Prime Whorl Stage 7: genuine source-bound DecisionArena execution/readout.
#[cfg(feature = "hosted")]
pub mod whorl_resident_bridge;
pub mod whorl_resident_replay;
pub mod whorl_execution_replay;
pub mod whorl_geometric_transport;
pub mod whorl_ordered_geometry;
pub mod whorl_topological_witness;

// Added by apply_g_momonados_patches.py
pub mod crystal_canonical;
pub mod reg16_3_ext;
pub mod crystal_ipc;
pub mod rns_afwd;
pub mod cyclotomic_exact;
pub mod imasm_arith_bridge;
pub mod encoding_order_observable;
pub mod protein_cm_refine;
pub mod trilattice_ym;
pub mod codex_fibonacci_residual;
pub mod cyc40_unified;
