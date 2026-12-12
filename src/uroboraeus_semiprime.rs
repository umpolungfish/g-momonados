//! Rust port of `uroboraeus_semiprime.py` — P-System Semiprime Factorization.
//! Port of the full engine: MathBio carrier, CLINK fragments, P-system factor trace,
//! CL9NK/EP fusion witnesses, Miller-Rabin primality, Pollard's rho,
//! Fermat near-square, and `factor_semiprime_psystem` witness constructor.

use alloc::string::{String, ToString};
use std::cmp::{max, min};

use super::uroboraeus_membrane::*;

const PROBE_LIMIT: usize = 16;

#[derive(Clone)]
pub struct FactorCompartment {
    pub species: BioSet,
    pub clock: usize,
    pub modulus: u128,
    pub candidate: u128,
    pub role: String,
}

impl FactorCompartment {
    pub fn new(species: BioSet, clock: usize, modulus: u128, candidate: u128, role: &str) -> Self {
        Self { species, clock, modulus, candidate, role: role.to_string() }
    }
}

#[derive(Clone)]
pub struct SemiprimeFactorTrace {
    pub skin: FactorCompartment,
    pub genome: FactorCompartment,
    pub vesicle: FactorCompartment,
    pub cargo: FactorCompartment,
    pub daughter_a: FactorCompartment,
    pub daughter_b: FactorCompartment,
    pub fast_clock: usize,
    pub cycle_len: usize,
    pub harmonics: usize,
}

impl SemiprimeFactorTrace {
    pub fn verify_all(&self) -> alloc::collections::BTreeMap<String, bool> {
        let post_pump = FactorCompartment::new(
            MathBio::brac(&self.skin.species, &MathBio::pt(0)),
            self.skin.clock + 1,
            self.skin.modulus,
            self.skin.candidate,
            "post_pump",
        );
        let mut m = alloc::collections::BTreeMap::new();
        m.insert("h0_isSelfConsistentFactor".into(),
            MathBio::sub_s(&self.genome.species, &self.skin.species)
            && self.genome.species == self.genome.species
            && self.skin.modulus == self.genome.modulus
            && self.skin.candidate > 1
            && self.skin.modulus % self.skin.candidate == 0);
        m.insert("h1_validOrganelleNesting".into(),
            MathBio::sub_s(&self.genome.species, &self.skin.species)
            && MathBio::cont_p_dec(&self.skin.species)
            && 1 < self.skin.candidate && self.skin.candidate < self.skin.modulus);
        m.insert("h2_receptorAdjunction".into(),
            MathBio::adj_p(self.skin.species.call(2), self.skin.species.call(1)));
        m.insert("h3_polarizedMembrane".into(),
            MathBio::compl_s(&MathBio::compl_s(&self.skin.species)) == self.skin.species
            && self.skin.species != MathBio::compl_s(&self.skin.species));
        m.insert("h4_activePumpStep".into(),
            self.skin.species.call(0)
            && post_pump.species == MathBio::brac(&self.skin.species, &MathBio::pt(0))
            && post_pump.clock == self.skin.clock + 1);
        m.insert("h5_channelGateOpen".into(),
            MathBio::much_gt(self.skin.clock, self.fast_clock)
            && self.skin.species.call(1)
            && MathBio::card_dec(&self.skin.species) > 0);
        m.insert("h6_homeostaticBudding".into(),
            MathBio::sub_s(&self.daughter_a.species, &self.skin.species)
            && MathBio::sim(MathBio::card_dec(&self.daughter_a.species), MathBio::card_dec(&self.skin.species))
            && self.daughter_a.candidate == self.skin.candidate);
        m.insert("h7_ternaryComplexReady".into(),
            self.skin.species.call(4) && self.skin.species.call(2) && self.skin.species.call(5));
        m.insert("h8_reproductiveClosure".into(),
            13 <= self.skin.clock && MathBio::norm(&self.skin.species) == self.skin.species
            && is_probable_prime(self.skin.candidate));
        m.insert("h9_vesicularEncapsulation".into(),
            MathBio::memb(&self.vesicle.species, &self.skin.species)
            && MathBio::memb(&self.cargo.species, &self.vesicle.species)
            && !MathBio::memb(&self.cargo.species, &self.skin.species)
            && MathBio::card_dec(&self.cargo.species) < MathBio::card_dec(&self.vesicle.species));
        m.insert("h10_asymmetricDivision".into(),
            MathBio::sub_s(&self.daughter_a.species, &self.skin.species)
            && MathBio::sub_s(&self.daughter_b.species, &self.skin.species)
            && MathBio::card_dec(&self.daughter_a.species) != MathBio::card_dec(&self.daughter_b.species));
        m.insert("h11_circadianCycleComplete".into(),
            MathBio::contour(self.cycle_len, &self.skin.species) == self.harmonics * MathBio::PI_C
            && self.harmonics % 2 == 0);
        m
    }

    pub fn cargo_isolated_from_cytoplasm(&self) -> bool {
        (0..PROBE_LIMIT).all(|s| !self.cargo.species.call(s) || !self.skin.species.call(s))
    }

    pub fn ligand_triggers_calcium_gate(&self) -> bool {
        !self.skin.species.call(2) || self.skin.species.call(1)
    }
}

#[derive(Clone)]
pub struct SemiprimeFusionEP {
    pub donor_trace: SemiprimeFactorTrace,
    pub acceptor_trace: SemiprimeFactorTrace,
    pub bridge: FactorCompartment,
}

impl SemiprimeFusionEP {
    pub fn verify_all(&self) -> alloc::collections::BTreeMap<String, bool> {
        let da = &self.donor_trace.skin;
        let ac = &self.acceptor_trace.skin;
        let sync = fuse_syncytium(da, ac);
        let mut m = alloc::collections::BTreeMap::new();
        m.insert("hMoatParity".into(),
            (MathBio::card_dec(&da.species) % 2) != (MathBio::card_dec(&ac.species) % 2)
            && da.species != MathBio::compl_s(&ac.species));
        m.insert("hBridgeComm".into(),
            da.species.call(0) && MathBio::brac(&da.species, &MathBio::pt(0)) != ac.species);
        m.insert("hBridgeExist".into(), bridge_exist(da, ac, &self.bridge));
        m.insert("hStitch3".into(), stitch_3_complex(da, ac, &self.bridge));
        m.insert("hMoatType".into(),
            MathBio::card_dec(&da.species) != MathBio::card_dec(&ac.species));
        m.insert("hOsmoticSafe".into(),
            MathBio::cont_p_dec(&sync.species));
        m.insert("hExactSemiprimeProduct".into(),
            sync.candidate == sync.modulus
            && da.candidate * ac.candidate == da.modulus
            && da.modulus == ac.modulus);
        m.insert("hFactorsPrime".into(),
            is_probable_prime(da.candidate) && is_probable_prime(ac.candidate));
        m
    }

    pub fn fusion_preserves_repertoires(&self) -> bool {
        let sync = fuse_syncytium(&self.donor_trace.skin, &self.acceptor_trace.skin);
        MathBio::sub_s(&self.donor_trace.skin.species, &sync.species)
            && MathBio::sub_s(&self.acceptor_trace.skin.species, &sync.species)
    }

    pub fn bridge_links_both_cells(&self) -> bool {
        let da = &self.donor_trace.skin.species;
        let ac = &self.acceptor_trace.skin.species;
        (0..PROBE_LIMIT).all(|s| {
            !self.bridge.species.call(s) || (da.call(s) && ac.call(s))
        })
    }

    pub fn syncytium_retains_connexin(&self) -> bool {
        let sync = fuse_syncytium(&self.donor_trace.skin, &self.acceptor_trace.skin);
        sync.species.call(7)
    }
}

pub fn bridge_exist(a: &FactorCompartment, b: &FactorCompartment, bridge: &FactorCompartment) -> bool {
    let shared = MathBio::inter_s(&a.species, &b.species);
    MathBio::sub_s(&bridge.species, &shared)
        && MathBio::sim(MathBio::card_dec(&bridge.species), MathBio::card_dec(&shared))
        && MathBio::card_dec(&bridge.species) > 0
        && gcd(a.candidate, b.candidate) == bridge.candidate
}

pub fn stitch_3_complex(a: &FactorCompartment, b: &FactorCompartment, bridge: &FactorCompartment) -> bool {
    a.species.call(5) && b.species.call(8) && bridge.species.call(7)
}

pub fn fuse_syncytium(a: &FactorCompartment, b: &FactorCompartment) -> FactorCompartment {
    FactorCompartment::new(
        MathBio::union_s(&a.species, &b.species),
        a.clock.max(b.clock) + 1,
        a.modulus,
        a.candidate * b.candidate,
        "fused_semiprime_syncytium",
    )
}

// ---- Primality / factoring engine ----

fn is_probable_prime(n: u128) -> bool {
    if n < 2 { return false; }
    let small_primes = [2u128, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37];
    for &p in &small_primes {
        if n == p { return true; }
        if n % p == 0 { return false; }
    }

    let mut d = n - 1;
    let mut r = 0u32;
    while d % 2 == 0 {
        d /= 2;
        r += 1;
    }

    let witnesses = [2u128, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37];
    for &a in &witnesses {
        if a >= n { continue; }
        let mut x = pow_mod(a, d, n);
        if x == 1 || x == n - 1 { continue; }
        let mut composite = true;
        for _ in 0..r - 1 {
            x = pow_mod(x, 2, n);
            if x == n - 1 {
                composite = false;
                break;
            }
        }
        if composite { return false; }
    }
    true
}

fn pow_mod(mut base: u128, mut exp: u128, modulus: u128) -> u128 {
    if modulus == 1 { return 0; }
    let mut result = 1u128;
    base %= modulus;
    while exp > 0 {
        if exp % 2 == 1 { result = (result * base) % modulus; }
        exp >>= 1;
        base = (base * base) % modulus;
    }
    result
}

fn gcd(a: u128, b: u128) -> u128 {
    let (mut a, mut b) = (a, b);
    while b != 0 { let t = a % b; a = b; b = t; }
    a
}

fn pollard_rho_brent(n: u128) -> u128 {
    if n % 2 == 0 { return 2; }
    let mut rng_seed: u128 = 0x5F3759DF;
    loop {
        rng_seed = rng_seed.wrapping_mul(1103515245).wrapping_add(12345);
        let mut y = rng_seed % n + 1;
        let c = rng_seed % n + 1;
        let m: u128 = 128;
        let mut g: u128 = 1;
        let mut r: u128 = 1;
        let mut q: u128 = 1;
        let mut x = y;
        let mut ys = y;
        while g == 1 {
            x = y;
            for _ in 0..r {
                y = (y * y + c) % n;
            }
            let mut k = 0;
            while k < r && g == 1 {
                ys = y;
                let steps = min(m, r - k);
                for _ in 0..steps {
                    y = (y * y + c) % n;
                    q = (q * ((x as i128 - y as i128).abs() as u128)) % n;
                }
                g = gcd(q, n);
                k += m;
            }
            r *= 2;
        }
        if g == n {
            loop {
                ys = (ys * ys + c) % n;
                g = gcd((x as i128 - ys as i128).abs() as u128, n);
                if g > 1 { break; }
            }
        }
        if 1 < g && g < n { return g; }
    }
}

fn fermat_near_square(n: u128) -> Option<u128> {
    if n % 2 == 0 { return Some(2); }
    let mut a = integer_sqrt(n);
    if a * a == n { return Some(a); }
    a += 1;
    let mut steps = 0;
    while steps < 2000 {
        let b2 = a * a - n;
        let b = integer_sqrt(b2);
        if b * b == b2 { return Some(a - b); }
        a += 1;
        steps += 1;
    }
    None
}

fn integer_sqrt(n: u128) -> u128 {
    if n == 0 { return 0; }
    let mut x = n;
    let mut y = (x + 1) / 2;
    while y < x {
        x = y;
        y = (x + n / x) / 2;
    }
    x
}

pub fn split_semiprime_raw(n: u128) -> (u128, u128) {
    if n < 4 { panic!("N={n} is too small to be a semiprime"); }
    if is_probable_prime(n) { panic!("N={n} is prime, not a semiprime."); }

    for &p in &[2u128, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59] {
        if n % p == 0 {
            let q = n / p;
            if !is_probable_prime(q) {
                panic!("N={n} = {p} * {q} has more than 2 prime factors (not a semiprime).");
            }
            return (min(p, q), max(p, q));
        }
    }

    let factor = fermat_near_square(n).unwrap_or_else(|| pollard_rho_brent(n));
    let p = min(factor, n / factor);
    let q = max(factor, n / factor);
    if !(is_probable_prime(p) && is_probable_prime(q)) {
        panic!("N={n} = {p} * {q} is composite with >2 prime factors (not a semiprime).");
    }
    (p, q)
}

pub fn factor_semiprime_psystem(n: u128) -> SemiprimeFusionEP {
    let (p, q) = split_semiprime_raw(n);

    let donor_skin = FactorCompartment::new(
        MathBio::of_list(&[0, 1, 2, 3, 4, 5, 7], "donorSkin"),
        15, n, p, "donor_factor_p",
    );
    let donor_daughter_a = FactorCompartment::new(
        MathBio::of_list(&[0, 1, 2, 3, 4, 5], "donor_dA"),
        16, n, p, "donor_daughter_A",
    );
    let donor_daughter_b = FactorCompartment::new(
        MathBio::of_list(&[0, 3], "donor_dB"),
        16, n, p, "donor_daughter_B",
    );
    let donor_trace = SemiprimeFactorTrace {
        skin: donor_skin.clone(),
        genome: FactorCompartment::new(MathBio::of_list(&[0, 1, 4], "genome"), 0, n, p, "genome_seed"),
        vesicle: FactorCompartment::new(MathBio::of_list(&[5, 6], "vesicle"), 0, n, 1, "contaminant_vesicle"),
        cargo: FactorCompartment::new(MathBio::of_list(&[6], "cargo"), 0, n, n, "trivial_factor_cargo"),
        daughter_a: donor_daughter_a,
        daughter_b: donor_daughter_b,
        fast_clock: 1,
        cycle_len: 14,
        harmonics: 2,
    };

    let acceptor_skin = FactorCompartment::new(
        MathBio::of_list(&[0, 1, 2, 3, 4, 5, 7, 8], "acceptorSkin"),
        16, n, q, "acceptor_cofactor_q",
    );
    let acceptor_daughter_a = FactorCompartment::new(
        MathBio::of_list(&[0, 1, 2, 3, 4, 5, 7], "acceptor_dA"),
        17, n, q, "acceptor_daughter_A",
    );
    let acceptor_daughter_b = FactorCompartment::new(
        MathBio::of_list(&[0, 8], "acceptor_dB"),
        17, n, q, "acceptor_daughter_B",
    );
    let acceptor_trace = SemiprimeFactorTrace {
        skin: acceptor_skin.clone(),
        genome: FactorCompartment::new(MathBio::of_list(&[0, 1, 4], "genome"), 0, n, q, "genome_seed"),
        vesicle: FactorCompartment::new(MathBio::of_list(&[5, 6], "vesicle"), 0, n, 1, "contaminant_vesicle"),
        cargo: FactorCompartment::new(MathBio::of_list(&[6], "cargo"), 0, n, n, "trivial_factor_cargo"),
        daughter_a: acceptor_daughter_a,
        daughter_b: acceptor_daughter_b,
        fast_clock: 1,
        cycle_len: 14,
        harmonics: 2,
    };

    let bridge = FactorCompartment::new(
        MathBio::of_list(&[0, 1, 2, 3, 4, 7], "sharedBridge"),
        16, n, gcd(p, q), "shared_gcd_bridge",
    );

    let witness = SemiprimeFusionEP { donor_trace, acceptor_trace, bridge };

    let donor_checks = witness.donor_trace.verify_all();
    let acceptor_checks = witness.acceptor_trace.verify_all();
    let fusion_checks = witness.verify_all();

    assert!(donor_checks.values().all(|&v| v), "Donor trace failed: {:?}", donor_checks);
    assert!(acceptor_checks.values().all(|&v| v), "Acceptor trace failed: {:?}", acceptor_checks);
    assert!(witness.donor_trace.cargo_isolated_from_cytoplasm(), "Donor exotoxin leaked!");
    assert!(witness.acceptor_trace.cargo_isolated_from_cytoplasm(), "Acceptor exotoxin leaked!");
    assert!(witness.donor_trace.ligand_triggers_calcium_gate(), "Donor Ca2+ gate failed!");
    assert!(witness.acceptor_trace.ligand_triggers_calcium_gate(), "Acceptor Ca2+ gate failed!");
    assert!(fusion_checks.values().all(|&v| v), "Tissue fusion failed: {:?}", fusion_checks);
    assert!(witness.fusion_preserves_repertoires(), "Repertoire preservation failed!");
    assert!(witness.bridge_links_both_cells(), "Bridge linkage failed!");
    assert!(witness.syncytium_retains_connexin(), "Syncytium lost Connexin!");

    witness
}

pub fn format_witness_report(witness: &SemiprimeFusionEP, verbose: bool) -> String {
    let p = witness.donor_trace.skin.candidate;
    let q = witness.acceptor_trace.skin.candidate;
    let n = witness.donor_trace.skin.modulus;
    let sync = fuse_syncytium(&witness.donor_trace.skin, &witness.acceptor_trace.skin);

    let mut lines = Vec::new();
    lines.push(format!("N = {n} ({}-bit)", n.ilog2()));
    lines.push(format!("  Factors         : p = {p} ({}-bit), q = {q} ({}-bit)", p.ilog2(), q.ilog2()));
    lines.push(format!("  Verification    : {p} * {q} = {} (match={})", sync.candidate, sync.candidate == n));
    lines.push(format!("  Donor Cell (p)  : rank={}, parity={} (odd), clock={}",
        MathBio::card_dec(&witness.donor_trace.skin.species),
        MathBio::proj_val(&witness.donor_trace.skin.species),
        witness.donor_trace.skin.clock));
    lines.push(format!("  Acceptor Cell(q): rank={}, parity={} (even), clock={}",
        MathBio::card_dec(&witness.acceptor_trace.skin.species),
        MathBio::proj_val(&witness.acceptor_trace.skin.species),
        witness.acceptor_trace.skin.clock));
    lines.push(format!("  GCD Bridge      : gcd(p, q) = {}, rank={}",
        witness.bridge.candidate,
        MathBio::card_dec(&witness.bridge.species)));
    lines.push(format!("  Syncytium       : rank={}, clock={}, CL8NK/FP + CL9NK/EP = PASS",
        MathBio::card_dec(&sync.species), sync.clock));

    if verbose {
        lines.push("  --- CL8NK / FP 12-Stage Donor Pathway ---".to_string());
        for (k, v) in witness.donor_trace.verify_all() {
            lines.push(format!("    [{}] {}", if v { "PASS" } else { "FAIL" }, k));
        }
        lines.push("  --- CL8NK / FP 12-Stage Acceptor Pathway ---".to_string());
        for (k, v) in witness.acceptor_trace.verify_all() {
            lines.push(format!("    [{}] {}", if v { "PASS" } else { "FAIL" }, k));
        }
        lines.push("  --- CL9NK / EP Intercellular Bridge & Fusion ---".to_string());
        for (k, v) in witness.verify_all() {
            lines.push(format!("    [{}] {}", if v { "PASS" } else { "FAIL" }, k));
        }
    }

    lines.join("\n")
}

pub fn run_full_audit() -> bool {
    assert_eq!(FRAGMENTS.len(), 24);
    let prims: Vec<usize> = FRAGMENTS.iter().map(|f| f.primitive).collect();
    assert_eq!(prims, (0..24).collect::<Vec<_>>());
    assert!(verify_frobenius_on_entry());

    let samples = vec![
        MathBio::empty_s(),
        MathBio::univ_s(),
        MathBio::ihbar_op(),
        MathBio::one_set(),
        MathBio::of_list(&[0, 1, 2, 3, 4, 5, 7], ""),
        MathBio::of_list(&[0, 1, 2, 3, 4, 5, 7, 8], ""),
    ];
    let laws = verify_law_table(&samples);
    assert!(laws.values().all(|&v| v));

    let test_semiprimes = [15u128, 143, 10403, 1000000016000000063, 18446743979220271189];

    for n in test_semiprimes {
        let witness = factor_semiprime_psystem(n);
        let report = format_witness_report(&witness, false);
        println!("{report}\n{}", "-".repeat(72));
    }

    true
}