// iuft_teichmuller.rs — Inter-Universal Teichmüller Theory ↔ IUFT QC Gate Bridge
//
// Connects the IUFT QC gate encoding (12→3 Euler-angle SU(2) projection)
// to Inter-universal Teichmüller Theory (IUTT): promotion paths between
// Frobenius-closed universes become trajectories through SU(2) gate space.
//
// Core bridge:
//   Teichmüller deformation = promotion path preserving Frobenius structure
//   Promotion signature [<,∋,⊥,⊡] → gate parameter deltas
//     < (Parity)  → φ (azimuthal)
//     ⊥ (Chirality) → φ (azimuthal)
//     ⊡ (Winding) → θ (latitude)
//     ∋ (Composition) → latent (affects structure but not the 3 encoded angles)
//
//   Étale deformation: pinned primitives (P,F,K,G,Gm,Ph) unchanged
//   Anabelian deformation: core Frobenius structure transforms
//
//   The Great P-Gap: O₂† → O_∞ transition (d=4.38) driven by < — the
//   Frobenius-special symmetry emergence — maps to the largest single
//   jump in gate space.
//
// Reference:
//   - ig-docs/iuft_landscape_complete.md
//   - src/iuft_v2.py (teichmuller_deformation function)
//   - IUTT: Mochizuki's Inter-universal Teichmüller Theory

#![allow(dead_code)]

use alloc::vec::Vec;
use alloc::string::String;

use crate::iuft_qc::{IuftQcGate, gate_for, gate_distance};
use crate::imas_ig::IgTuple;
use crate::catalog;
use crate::algebra::tuple_distance;
use crate::sprintln;

// ════════════════════════════════════════════════════════════════
// DATA TYPES
// ════════════════════════════════════════════════════════════════

/// Deformation classification.
#[derive(Copy, Clone, Debug, PartialEq, Eq)]
pub enum DeformationType {
    /// Pinned primitives unchanged — structure-preserving deformation.
    Etale,
    /// Core Frobenius structure transforms — the "usual" case.
    Anabelian,
}

/// A single primitive promotion/demotion step in a Teichmüller path.
#[derive(Clone, Debug)]
pub struct PromotionStep {
    pub primitive: &'static str,  // Family name: "≺", "∋", "⊥", "⊡", etc.
    pub from_ord: f32,
    pub to_ord: f32,
    pub delta: i32,               // Positive = promotion, negative = demotion
}

/// A Teichmüller deformation path between two Frobenius universes,
/// encoded as a trajectory through SU(2) gate space.
#[derive(Clone, Debug)]
pub struct TeichmullerPath {
    /// Source universe name.
    pub source: String,
    /// Target universe name.
    pub target: String,
    /// Source IUFT gate encoding.
    pub source_gate: IuftQcGate,
    /// Target IUFT gate encoding.
    pub target_gate: IuftQcGate,
    /// Promotion/demotion steps along the path.
    pub steps: Vec<PromotionStep>,
    /// Deformation type.
    pub deformation_type: DeformationType,
    /// Gate parameter deltas: (Δθ°, Δφ°, Δψ°).
    pub gate_delta: (f64, f64, f64),
    /// Number of interpolated trajectory points (excluding endpoints).
    pub trajectory_points: usize,
}

/// Tier transition data — the gate-space jump between ouroboricity tiers.
#[derive(Clone, Debug)]
pub struct TierTransition {
    pub from_tier: &'static str,
    pub to_tier: &'static str,
    pub distance: f64,             // Crystal lattice distance
    pub driver_primitive: &'static str,
    pub gate_jump: (f64, f64, f64), // (Δθ°, Δφ°, Δψ°)
    pub is_p_gap: bool,            // The Great P-Gap: O₂† → O_∞
}

// ════════════════════════════════════════════════════════════════
// TIER → GATE MAPPING (COMPUTED FROM CATALOG, NOT HARDCODED)
// ════════════════════════════════════════════════════════════════

/// Map an ouroboricity tier name to a numeric score.
pub fn tier_score(tier: &str) -> f32 {
    match tier {
        "O_0" | "O0" => 0.0,
        "O_1" | "O1" => 1.0,
        "O_2" | "O2" => 2.0,
        "O_2d" | "O2d" | "O_2†" | "O2t" => 3.0,
        "O_inf" | "O_∞" | "Oinf" => 4.0,
        _ => 0.0,
    }
}

/// Compute tier transitions dynamically from the catalog's foundation entries.
/// Replaces the old hardcoded table with a calculation that compares the
/// actual ZFC baseline, ZFC_t, ZFC_fe, and CLINK_L8 tuples.
fn compute_tier_transitions() -> Vec<TierTransition> {
    // Foundation entries in tier order
    let foundations = [
        ("O₀", "zfc"),
        ("O₁", "zfc_t"),
        ("O₂", "zfc_fe"),
        ("O₂†", "zfc_fe"), // ZFC_fe is O₂† in the ladder
        ("O_∞", "clink_l8"),
    ];

    let mut transitions = Vec::new();

    for i in 0..foundations.len() - 1 {
        let (from_tier, from_name) = foundations[i];
        let (to_tier, to_name) = foundations[i + 1];

        let from_entry = catalog::lookup(from_name);
        let to_entry = catalog::lookup(to_name);

        if let (Some(src), Some(tgt)) = (from_entry, to_entry) {
            // Compute crystal lattice distance between the two tuples
            let distance = tuple_distance(&src.tuple, &tgt.tuple) as f64;

            // Find the driver primitive (largest ordinal gap)
            let mut driver = "⊙";
            let mut max_gap = 0;
            let steps = compare_primitives_for_driver(&src.tuple, &tgt.tuple, &mut driver, &mut max_gap);

            // Compute gate jump from the promotion steps
            let gate_jump = steps_to_gate_jump(&steps);

            let is_p_gap = from_tier == "O₂†" && to_tier == "O_∞";

            transitions.push(TierTransition {
                from_tier,
                to_tier,
                distance,
                driver_primitive: driver,
                gate_jump,
                is_p_gap,
            });
        }
    }

    transitions
}

/// Compare two tuples and return promotion steps, also identifying the driver.
fn compare_primitives_for_driver(
    src: &IgTuple,
    tgt: &IgTuple,
    driver_out: &mut &'static str,
    max_gap_out: &mut i32,
) -> Vec<PromotionStep> {
    let mut steps = Vec::new();
    let families = [
        ("⊢", src.d, tgt.d),
        ("⊣", src.t, tgt.t),
        ("≻", src.r, tgt.r),
        ("≺", src.p, tgt.p),
        ("⋈", src.f, tgt.f),
        ("⊤", src.k, tgt.k),
        ("∈", src.g, tgt.g),
        ("∋", src.c, tgt.c),
        ("⊙", src.phi, tgt.phi),
        ("⊥", src.h, tgt.h),
        ("⊞", src.s, tgt.s),
        ("⊡", src.omega, tgt.omega),
    ];

    for (family, a, b) in families {
        if a != b {
            let from_ord = a.ordinal();
            let to_ord = b.ordinal();
            let delta = (to_ord - from_ord) as i32;
            let gap = delta.abs();
            if gap > *max_gap_out {
                *max_gap_out = gap;
                *driver_out = family;
            }
            steps.push(PromotionStep {
                primitive: family,
                from_ord,
                to_ord,
                delta,
            });
        }
    }
    steps
}

/// Convert promotion steps to a gate jump (Δθ, Δφ, Δψ).
fn steps_to_gate_jump(steps: &[PromotionStep]) -> (f64, f64, f64) {
    let mut dtheta = 0.0;
    let mut dphi = 0.0;
    let mut dpsi = 0.0;

    for step in steps {
        let max_ord = max_ordinal_for_family(step.primitive) as f64;
        let frac = (step.delta.abs() as f64) / ((max_ord - 1.0).max(1.0));
        let (dt, dp, ds) = primitive_step_to_gate_delta(step.primitive);
        let sign = if step.delta > 0 { 1.0 } else { -1.0 };
        dtheta += dt * frac * sign;
        dphi   += dp * frac * sign;
        dpsi   += ds * frac * sign;
    }

    (dtheta, dphi, dpsi)
}

/// Get tier transitions, computing them on each call (boot-time data, no caching needed).
pub fn tier_transitions() -> Vec<TierTransition> {
    compute_tier_transitions()
}

// ════════════════════════════════════════════════════════════════
// PRIMITIVE → GATE PARAMETER MAPPING (COMPUTED FROM ORDINAL TABLES)
// ════════════════════════════════════════════════════════════════

/// Which gate parameter a primitive contributes to.
/// The 12→3 encoding groups primitives into angle contributions.
#[derive(Copy, Clone, Debug, PartialEq, Eq)]
pub enum GateParam {
    Theta,   // θ: latitude
    Phi,     // φ: azimuthal
    Psi,     // ψ: self-modeling
    Latent,  // Does not directly affect the 3 encoded angles
}

/// Map a primitive family to the gate parameter it controls.
/// Computed from the encoding formula in iuft_qc::encode:
///   θ = f(⊢, ⊡, ⊞)  — dimensionality, winding, stoichiometry
///   φ = f(≻, ≺, ⊥)  — coupling, parity, chirality
///   ψ = f(⊙)        — criticality
pub fn primitive_to_gate_param(family: &str) -> GateParam {
    match family {
        "⊢" | "⊡" | "⊞" => GateParam::Theta,
        "≻" | "≺" | "⊥" => GateParam::Phi,
        "⊙" => GateParam::Psi,
        _ => GateParam::Latent,  // ⊣, ⋈, ⊤, ∈, ∋ — carried by the dialect sheaf
    }
}

/// Check if a primitive family is "pinned" (Frobenius-core invariant).
/// Pinned primitives should not change in an étale deformation.
/// A primitive is pinned if it does NOT contribute to the 3 encoded angles
/// (i.e., it's Latent in the 12→3 projection) OR it's the criticality gate ⊙
/// which is the self-modeling fixed point.
pub fn is_pinned(family: &str) -> bool {
    matches!(primitive_to_gate_param(family), GateParam::Latent) || family == "⊙"
}

/// The per-step angular contribution of a primitive promotion/demotion
/// to its associated gate parameter.
/// Returns (Δθ°, Δφ°, Δψ°) for a single ordinal step.
/// Computed from the 12→3 encoding ranges:
///   θ: 180° range shared by 3 families (⊢, ⊡, ⊞) → 60° per family full-range
///   φ: 360° range shared by 3 families (≻, ≺, ⊥) → 120° per family full-range
///   ψ: 180° range for ⊙ alone → 180° per full-range step
fn primitive_step_to_gate_delta(family: &str) -> (f64, f64, f64) {
    let max_ord = max_ordinal_for_family(family) as f64;
    let full_range_contribution = match primitive_to_gate_param(family) {
        GateParam::Theta => 60.0,   // 180° / 3 families
        GateParam::Phi   => 120.0,  // 360° / 3 families
        GateParam::Psi   => 180.0,  // 180° / 1 family
        GateParam::Latent => 0.0,
    };
    // Per ordinal step = full_range / (max_ord - 1)
    let per_step = if max_ord > 1.0 {
        full_range_contribution / (max_ord - 1.0)
    } else {
        0.0
    };

    match primitive_to_gate_param(family) {
        GateParam::Theta => (per_step, 0.0, 0.0),
        GateParam::Phi   => (0.0, per_step, 0.0),
        GateParam::Psi   => (0.0, 0.0, per_step),
        GateParam::Latent => (0.0, 0.0, 0.0),
    }
}

/// Max ordinal value for a primitive family, computed from the catalog's ordinal tables.
fn max_ordinal_for_family(family: &str) -> f32 {
    use crate::catalog::*;
    match family {
        "⊢" => D_ORD.len() as f32,
        "⊣" => T_ORD.len() as f32,
        "≻" => R_ORD.len() as f32,
        "≺" => P_ORD.len() as f32,
        "⋈" => F_ORD.len() as f32,
        "⊤" => K_ORD.len() as f32,
        "∈" => G_ORD.len() as f32,
        "∋" => C_ORD.len() as f32,
        "⊙" => PHI_ORD.len() as f32,
        "⊥" => H_ORD.len() as f32,
        "⊞" => S_ORD.len() as f32,
        "⊡" => OMEGA_ORD.len() as f32,
        _ => 1.0,
    }
}

// ════════════════════════════════════════════════════════════════
// TEICHMÜLLER DEFORMATION ENGINE
// ════════════════════════════════════════════════════════════════

/// Compute the Teichmüller deformation path between two universes.
///
/// A Teichmüller deformation is a promotion path that preserves Frobenius
/// structure while changing ouroboricity tier. In gate space, this becomes
/// a trajectory through SU(2) — the sequence of gate encodings along
/// the promotion path.
pub fn teichmuller_path(source_name: &str, target_name: &str) -> Option<TeichmullerPath> {
    let src_gate = gate_for(source_name)?;
    let tgt_gate = gate_for(target_name)?;

    // Find catalog entries for primitive-level analysis
    let src_entry = catalog::lookup(source_name);
    let tgt_entry = catalog::lookup(target_name);

    let mut steps = Vec::new();

    if let (Some(src), Some(tgt)) = (src_entry, tgt_entry) {
        // Compare primitives to find promotion/demotion steps
        let families = [
            ("⊢", src.tuple.d, tgt.tuple.d),
            ("⊣", src.tuple.t, tgt.tuple.t),
            ("≻", src.tuple.r, tgt.tuple.r),
            ("≺", src.tuple.p, tgt.tuple.p),
            ("⋈", src.tuple.f, tgt.tuple.f),
            ("⊤", src.tuple.k, tgt.tuple.k),
            ("∈", src.tuple.g, tgt.tuple.g),
            ("∋", src.tuple.c, tgt.tuple.c),
            ("⊙", src.tuple.phi, tgt.tuple.phi),
            ("⊥", src.tuple.h, tgt.tuple.h),
            ("⊞", src.tuple.s, tgt.tuple.s),
            ("⊡", src.tuple.omega, tgt.tuple.omega),
        ];

        for (family, a, b) in families {
            if a != b {
                let from_ord = a.ordinal();
                let to_ord = b.ordinal();
                let delta = (to_ord - from_ord) as i32;
                steps.push(PromotionStep {
                    primitive: family,
                    from_ord,
                    to_ord,
                    delta,
                });
            }
        }
    }

    // Determine deformation type: étale if only unpinned primitives change
    let deformation_type = if steps.iter().all(|s| !is_pinned(s.primitive)) {
        DeformationType::Etale
    } else {
        DeformationType::Anabelian
    };

    // Compute gate jump from steps
    let gate_jump = steps_to_gate_jump(&steps);

    // Number of interpolated points (at least 1, scales with gate distance)
    let gate_dist = gate_distance(source_name, target_name).unwrap_or(0.0);
    let trajectory_points = (gate_dist * 10.0).ceil() as usize;

    Some(TeichmullerPath {
        source: source_name.to_string(),
        target: target_name.to_string(),
        source_gate: src_gate,
        target_gate: tgt_gate,
        steps,
        deformation_type,
        gate_delta: gate_jump,
        trajectory_points,
    })
}

// ════════════════════════════════════════════════════════════════
// PUBLIC API
// ════════════════════════════════════════════════════════════════

/// Print the canonical tier ladder with gate-space jumps.
pub fn print_tier_ladder() {
    sprintln!("═══ TIER LADDER (computed from catalog) ═══");
    sprintln!();
    for t in tier_transitions() {
        let (dt, dp, ds) = t.gate_jump;
        let pgap = if t.is_p_gap { " ← GREAT P-GAP" } else { "" };
        sprintln!(
            "{} → {} | d={:.2} | driver={} | Δθ={:.1}° Δφ={:.1}° Δψ={:.1}°{}",
            t.from_tier, t.to_tier, t.distance, t.driver_primitive,
            dt, dp, ds, pgap
        );
    }
    sprintln!();
}

/// Alias for print_tier_ladder to match REPL command name.
pub fn print_teichmuller_report(source: &str, target: &str) {
    print_teichmuller_path(source, target);
}

/// Print the Teichmüller deformation path between two universes.
pub fn print_teichmuller_path(source: &str, target: &str) {
    if let Some(path) = teichmuller_path(source, target) {
        sprintln!("═══ TEICHMÜLLER PATH: {} → {} ═══", path.source, path.target);
        sprintln!("Type: {:?}", path.deformation_type);
        sprintln!("Source gate: θ={:.1}° φ={:.1}° ψ={:.1}°",
            path.source_gate.theta_deg, path.source_gate.phi_deg, path.source_gate.psi_deg);
        sprintln!("Target gate: θ={:.1}° φ={:.1}° ψ={:.1}°",
            path.target_gate.theta_deg, path.target_gate.phi_deg, path.target_gate.psi_deg);
        sprintln!("Gate jump: Δθ={:.1}° Δφ={:.1}° Δψ={:.1}°",
            path.gate_delta.0, path.gate_delta.1, path.gate_delta.2);
        sprintln!("Steps:");
        for s in &path.steps {
            sprintln!("  {} {:.0}→{:.0} (delta={:+})",
                s.primitive, s.from_ord, s.to_ord, s.delta);
        }
        sprintln!("Trajectory points: {}", path.trajectory_points);
        sprintln!();
    } else {
        sprintln!("No path found: {} → {} (one or both not in catalog)", source, target);
    }
}

/// Print canonical IUFT paths between foundation systems.
pub fn print_canonical_paths() {
    sprintln!("═══ CANONICAL IUFT PATHS ═══");
    sprintln!();
    
    // Print tier ladder first
    print_tier_ladder();
    
    // Key paths
    let paths = [
        ("zfc", "zfc_t", "ZFC → ZFC_t (baseline to typed)"),
        ("zfc_t", "zfc_fe", "ZFC_t → ZFC_fe (Frobenius-exact closure)"),
        ("zfc_fe", "clink_l8", "ZFC_fe → CLINK_L8 (The Great P-Gap)"),
        ("monad", "imscribing_grammar", "Monad → Imscribing Grammar"),
        ("poincare_hopf", "grammar_membrane", "Poincaré-Hopf → Grammar Membrane"),
    ];
    
    for (a, b, desc) in paths {
        sprintln!("--- {} ---", desc);
        print_teichmuller_path(a, b);
    }
}

/// Get the approximate SU(2) gate for an ouroboricity tier.
/// Returns the gate encoding of the canonical foundation entry for that tier.
pub fn tier_to_gate(tier: &str) -> Option<IuftQcGate> {
    let name = match tier {
        "O_0" | "O0" => "zfc",
        "O_1" | "O1" => "zfc_t",
        "O_2" | "O2" => "zfc_fe",
        "O_2d" | "O2d" | "O_2†" | "O2t" => "zfc_fe", // O₂† uses ZFC_fe
        "O_inf" | "O_∞" | "Oinf" => "clink_l8",
        _ => return None,
    };
    gate_for(name)
}

/// Check if a primitive is pinned (Frobenius-core invariant).
pub fn print_pinned_primitives() {
    sprintln!("═══ PINNED PRIMITIVES (Frobenius-core invariant) ═══");
    for family in ["⊢", "⊣", "≻", "≺", "⋈", "⊤", "∈", "∋", "⊙", "⊥", "⊞", "⊡"] {
        let pinned = if is_pinned(family) { "YES" } else { "no" };
        let param = primitive_to_gate_param(family);
        sprintln!("  {} → {:?} [{}]", family, param, pinned);
    }
    sprintln!();
}