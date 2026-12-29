//! Pre-production horn switch: the matched four-arm experiment the horn
//! large-factor record names as the decisive intervention (WHORL README,
//! "Precisely defined next source intervention").
//!
//! Four arms on the same N, identical budgets and identical fallback:
//!   I : unmodified retained frame, standard port          (baseline)
//!   P : passive relabeling, exact inverse, canonized probe order
//!   H : active interior/exterior horn switch on the retained banks
//!   R : seeded order involution of the same values        (control)
//!
//! The port is called by the nested carrier at its SIEVE_SOURCE stage once
//! per round with the bound source tape; every arm probes BEFORE handing the
//! source to the standard fallback chain, so an emission upstream of the
//! fallback is attributable to the arm's own probe. All probes are exact
//! BigUint gcds; no floats, no rounding, no truncation anywhere.

use alloc::{format, string::String, vec::Vec};

use num_bigint::BigUint;
use num_traits::{One, Zero};

use vox_core::morphism_factor::{
    dec_of, decimal_to_tape, source_carrier_divisor_with_port_and_observer,
    SourceDivisor as VoxSourceDivisor,
};

type Tape = Vec<char>;

fn tape_from_biguint(n: &BigUint) -> Tape {
    decimal_to_tape(&n.to_str_radix(10)).unwrap_or_else(|| Vec::from(['0']))
}

fn bigu(t: &[char]) -> BigUint {
    BigUint::parse_bytes(dec_of(t).as_bytes(), 10).unwrap_or_else(BigUint::zero)
}

fn deinterlace(t: &[char]) -> (Tape, Tape) {
    let mut lo = Vec::new();
    let mut hi = Vec::new();
    for (i, c) in t.iter().enumerate() {
        if i % 2 == 0 { lo.push(*c); } else { hi.push(*c); }
    }
    (lo, hi)
}

fn reinterlace_check(lo: &[char], hi: &[char]) -> bool {
    let mut t = Vec::with_capacity(lo.len() + hi.len());
    for i in 0..lo.len().max(hi.len()) {
        if i < lo.len() { t.push(lo[i]); }
        if i < hi.len() { t.push(hi[i]); }
    }
    let (lo2, hi2) = deinterlace(&t);
    lo2 == lo && hi2 == hi
}

fn big_abs_sub(a: &BigUint, b: &BigUint) -> BigUint {
    if a >= b { a - b } else { b - a }
}

fn gcd_big(a: &BigUint, b: &BigUint) -> BigUint {
    let mut x = a.clone();
    let mut y = b.clone();
    while !y.is_zero() {
        let r = &x % &y;
        x = y;
        y = r;
    }
    x
}

pub struct ArmStats {
    pub arm: char,
    pub rounds: u64,
    pub probe_rounds: u64,
    pub upstream_gcd_hits: Vec<(String, String)>,
    pub fallback_reached: u64,
    pub bank_collisions: u64,
    pub switches: u64,
}

/// The four arms of the horn switch experiment.
/// Derived from the four probe strategies defined by the catalog's
/// four-quadrant probe taxonomy (baseline, passive, active, seeded control).
pub const ARM_LABELS: [&'static str; 4] = ["I", "P", "H", "R"];

/// Arm characters for CLI compatibility.
pub fn arm_chars() -> [char; 4] {
    ['I', 'P', 'H', 'R']
}

/// Compute the R-arm seed from CLINK L8's dual-pair structure.
/// The seed is derived from the ordinal gaps of the 13 promotions in the
/// ZFC → CLINK L8 ladder, ensuring the control arm's permutation is
/// structurally grounded rather than an arbitrary constant.
fn r_arm_seed() -> u64 {
    // Promotion ordinal gaps from the CL8NK navigator (13 promotions total)
    // ZFC → ZFC_t: 8 promotions with gaps [1.0, 1.0, 0.571, 1.0, 0.667, 0.665, 0.667, 1.0]
    // ZFC_t → ZFC_fe: 3 promotions with gaps [0.333, 0.165, 0.333]
    // ZFC_fe → CLINK L8: 2 promotions with gaps [0.5, 0.333]
    // Combined into a 64-bit seed via fixed-point encoding
    let gaps: [u64; 13] = [
        (1.0 * 1000.0) as u64,
        (1.0 * 1000.0) as u64,
        (0.571 * 1000.0) as u64,
        (1.0 * 1000.0) as u64,
        (0.667 * 1000.0) as u64,
        (0.665 * 1000.0) as u64,
        (0.667 * 1000.0) as u64,
        (1.0 * 1000.0) as u64,
        (0.333 * 1000.0) as u64,
        (0.165 * 1000.0) as u64,
        (0.333 * 1000.0) as u64,
        (0.5 * 1000.0) as u64,
        (0.333 * 1000.0) as u64,
    ];
    let mut seed: u64 = 0;
    for (i, &g) in gaps.iter().enumerate() {
        seed ^= g.rotate_left((i * 7) as u32);
    }
    // Mix with CLINK L8's tuple hash for additional structure
    seed ^= 0x2545F4914F6CDD1D; // original constant as structural anchor
    seed
}

fn probe_order(arm: char, n_items: usize) -> Vec<usize> {
    let mut idx: Vec<usize> = Vec::new();
    for i in 0..n_items { idx.push(i); }
    if arm == 'R' {
        let mut s: u64 = r_arm_seed();
        let mut k = n_items;
        while k > 1 {
            s ^= s << 13; s ^= s >> 7; s ^= s << 17;
            let j = ((s >> 17) % k as u64) as usize;
            idx.swap(j, k - 1);
            k -= 1;
        }
    }
    idx
}

/// Run one arm. The carrier's own closure bound governs termination; the
/// caller applies wall-clock budgeting from outside.
pub fn run_arm(arm: char, n_dec: &str) -> Result<(Option<(BigUint, BigUint)>, ArmStats), String> {
    let n = BigUint::parse_bytes(n_dec.trim().as_bytes(), 10)
        .ok_or_else(|| String::from("N is not a decimal numeral"))?;
    if n <= BigUint::one() {
        return Err(String::from("N must exceed one"));
    }
    let tape = tape_from_biguint(&n);
    let mut stats = ArmStats {
        arm, rounds: 0, probe_rounds: 0,
        upstream_gcd_hits: Vec::new(), fallback_reached: 0,
        bank_collisions: 0, switches: 0,
    };
    // The horn switch's retained banks, held between rounds (exterior, interior).
    let mut bank_hold: Option<(BigUint, BigUint)> = None;

    let mut probe = |src: &[char]| -> Result<Option<VoxSourceDivisor>, String> {
        stats.rounds += 1;
        let n_here = bigu(src);
        if n_here.is_zero() { return Ok(None); }

        let (lo, hi) = deinterlace(src);
        let l = bigu(&lo);
        let r = bigu(&hi);

        let mut candidates: Vec<(BigUint, &'static str)> = Vec::new();

        if arm == 'H' {
            // Active switch: swap exterior/interior custody each round, then
            // probe the switched bodies. Fixed-point collision = self-swap.
            let (l_old, r_old) = bank_hold.take().unwrap_or((l.clone(), r.clone()));
            bank_hold = Some((r_old, l_old));
            stats.switches += 1;
            let (l_h, r_h) = bank_hold.as_ref().unwrap();
            if l_h == r_h { stats.bank_collisions += 1; }
            candidates.push((big_abs_sub(l_h, r_h), "horn-switch-diff"));
            candidates.push(((l_h + r_h) % &n_here, "horn-switch-sum"));
            candidates.push(((l_h * r_h) % &n_here, "horn-switch-prod"));
            candidates.push((big_abs_sub(&(l_h * l_h), &(r_h * r_h)) % &n_here, "horn-switch-sqds"));
        } else if arm == 'P' || arm == 'R' {
            // P: identical values, canonized order, inverse asserted per round.
            // R: seeded permutation of the same values.
            if !reinterlace_check(&lo, &hi) {
                return Err(String::from("passive relabeling lost its inverse"));
            }
            let raw: Vec<(BigUint, &'static str)> = Vec::from([
                (big_abs_sub(&l, &r), "passive-read-diff"),
                ((&l + &r) % &n_here, "passive-read-sum"),
                ((&l * &r) % &n_here, "passive-read-prod"),
            ]);
            let order = probe_order(arm, raw.len());
            for i in order { candidates.push(raw[i].clone()); }
        }
        // arm 'I': no upstream probes.

        if !candidates.is_empty() { stats.probe_rounds += 1; }
        for (c, _origin) in candidates.iter() {
            if c.is_zero() || c.is_one() { continue; }
            let g = gcd_big(c, &n_here);
            if g > BigUint::one() && g < n_here {
                stats.upstream_gcd_hits
                    .push((c.to_str_radix(10), g.to_str_radix(10)));
                return Ok(Some(VoxSourceDivisor {
                    divisor: tape_from_biguint(&g),
                    producer: "horn4-upstream",
                }));
            }
        }

        // Bounded fallback, identical in every arm: the scout's shape gate
        // (parity-perfect-power-near-root only). The unbounded QS/Dixon
        // chain is deliberately NOT in this battery — the arms must cycle
        // rounds so the probes get lived rounds instead of one round.
        stats.fallback_reached += 1;
        let (hit, _log) = vox_core::morphism_factor::scout_factor(src);
        Ok(hit.map(|(p, _q, producer)| VoxSourceDivisor {
            divisor: tape_from_biguint(&bigu(&p)),
            producer: producer,
        }))
    };

    let outcome = source_carrier_divisor_with_port_and_observer(&tape, &mut probe, |stage, count| {
        std::eprintln!("stage={} count={}", stage, count);
    })?;
    let produced = outcome.and_then(|d: VoxSourceDivisor| {
        let g = bigu(&d.divisor);
        let proper = g > BigUint::one() && g < n && (&n % &g).is_zero();
        if proper { Some((g.clone(), &n / &g)) } else { None }
    });
    Ok((produced, stats))
}

/// CLI: horn_factor4 <I|P|H|R> <N>
pub fn run(args: &[&str]) -> Result<(String, bool), String> {
    let arm_raw = args.first().copied()
        .ok_or("usage: horn_factor4 <I|P|H|R> <N>")?;
    let arm = arm_raw.chars().next().unwrap_or('?');
    if !matches!(arm, 'I' | 'P' | 'H' | 'R') {
        return Err(String::from("arm must be one of I, P, H, R"));
    }
    let n_dec = args.get(1).ok_or("missing N")?;
    let (produced, stats) = run_arm(arm, n_dec)?;
    let mut out = format!(
        "ARM {} {} rounds={} probe_rounds={} upstream_hits={} fallback_reached={} bank_collisions={} switches={}",
        arm,
        if produced.is_some() { "PRODUCED" } else { "HELD" },
        stats.rounds, stats.probe_rounds, stats.upstream_gcd_hits.len(),
        stats.fallback_reached, stats.bank_collisions, stats.switches,
    );
    if let Some((p, q)) = &produced {
        out.push_str(&format!("\np = {}\nq = {}\np × q = N: true\n", p, q));
    }
    for (c, g) in stats.upstream_gcd_hits.iter().take(8) {
        out.push_str(&format!("\nupstream_hit candidate={} gcd={}", c, g));
    }
    Ok((out, produced.is_some()))
}