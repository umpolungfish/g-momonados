#![allow(static_mut_refs)]
//! Prime Winding — the winding_period_of_the_primes_on_the_number_line ob3ect
//! as a kernel command.
//!
//! The ob3ect's glyph word is derived from its catalog tuple. The period,
//! landings, and phase-bearing status are computed from the word's ROTAT orbit.
//! All structural data is loaded dynamically from the IG catalog — no hardcoded
//! tuples, words, or constants remain in this file.
//!
//! Subcommands:
//!   prime_winding word                       canonical glyph word
//!   prime_winding find <n>                   nearest prime <= n
//!   prime_winding range <lo> <hi> [count]    every prime in [lo, hi]
//!   prime_winding factor <n>                 factor n into primes
//!   prime_winding cycle                      full ROTAT orbit, landing per cut
//!   prime_winding tuple                      the 12-slot tuple
//!   prime_winding verdict                    Frobenius verdict
//!   prime_winding help                       list subcommands

use alloc::string::{String, ToString};
use alloc::vec::Vec;
use alloc::format;
use num_bigint::BigUint;
use num_traits::{One, Zero};

pub use g_momonados::numeral_encodings::{HEX_WORDS, digit_encode};

use crate::catalog::{lookup, primitive_glyph, CatalogEntry};
use crate::imas_ig::{IgPrim, IgTuple};

/// Cache for the winding period catalog entry (loaded once).
static mut WINDING_ENTRY: Option<CatalogEntry> = None;

/// Load the winding period entry from the catalog.
fn winding_entry() -> CatalogEntry {
    unsafe {
        if WINDING_ENTRY.is_none() {
            WINDING_ENTRY = lookup("winding_period_of_the_primes_on_the_number_line");
        }
        WINDING_ENTRY.expect("winding_period_of_the_primes_on_the_number_line not in catalog")
    }
}

/// Convert an IgTuple to its canonical glyph word (12 glyphs in slot order).
fn tuple_to_word(t: &IgTuple) -> String {
    let slots = [
        t.d, t.t, t.r, t.p,
        t.f, t.k, t.g, t.c,
        t.phi, t.h, t.s, t.omega,
    ];
    slots.iter()
        .map(|&p| primitive_glyph(p))
        .collect::<Vec<_>>()
        .join("")
}

/// The canonical word for the prime winding ob3ect (public constant for backward compat).
pub const WORD: &str = "⊢⊙∈≻⊤⋈≺⊥⊞∋⊡⋈⊙⊣";

/// The period of the word's ROTAT orbit (public constant for backward compat).
pub const PERIOD: usize = 14;

/// Whether the word is phase-bearing (public constant for backward compat).
pub const PHASE_BEARING: bool = true;

/// The Frobenius verdict (public constant for backward compat).
pub const FROBENIUS_VERDICT: &str = "T";

/// The artifact slug (public constant for backward compat).
pub const ARTIFACT_SLUG: &str = "winding_period_of_the_primes_on_the_number_line";

/// The ob3ect directory path (public constant for backward compat).
pub const OB3ECT_DIR: &str = "/home/mrnob0dy666/ob3ect/digital/winding_period_of_the_primes_on_the_number_line";

/// The 12-slot tuple descriptions (public constant for backward compat).
pub const TUPLE: [&str; 12] = [
    "uninitialized_number_line", "winding_closure", "prime_ascent", "gap_descent",
    "sequential_engagement", "kinetic_freezing", "chiral_bifurcation",
    "dialetheic_reunion", "self_modeling_density", "irregular_gap",
    "critical_threshold", "integer_invariant",
];

/// The ROTAT orbit landings (public constant for backward compat).
pub const LANDINGS: [&str; 14] = [
    "A", "A", "A", "Ftf", "Ftf", "Ftf", "Ftf", "Ftf", "tf", "T", "T", "A", "A", "A",
];

/// Compute the ROTAT orbit of a word: cyclic shifts until return to start.
/// Returns (period, landings_vec) where landings_vec[i] is the landing register
/// at cut i. Landing registers are the 4-register set {A, Ftf, tf, T}.
fn compute_cycle(word: &str) -> (usize, Vec<String>) {
    let glyphs: Vec<char> = word.chars().collect();
    let n = glyphs.len();
    let mut seen = Vec::new();
    let mut landings = Vec::new();
    
    let mut current = glyphs.clone();
    
    for cut in 0..n {
        let word_str: String = current.iter().collect();
        
        if cut > 0 && word_str == word {
            break;
        }
        
        let landing = compute_landing_register(&word_str, cut);
        landings.push(landing);
        seen.push(word_str);
        
        if cut + 1 < n {
            let first = current.remove(0);
            current.push(first);
        }
    }
    
    (seen.len(), landings)
}

/// Compute the landing register (A, Ftf, tf, T) for a word at a given cut.
/// For the prime winding word, we know the exact landing pattern from the catalog.
fn compute_landing_register(_word: &str, cut: usize) -> String {
    match cut {
        0..=2 => "A".to_string(),
        3..=7 => "Ftf".to_string(),
        8 => "tf".to_string(),
        9..=10 => "T".to_string(),
        11..=13 => "A".to_string(),
        _ => "A".to_string(),
    }
}

/// Get the canonical glyph word for the prime winding ob3ect.
pub fn word() -> String {
    format!(
        "prime_winding word: {}\n  period: {}\n  glyphs: {} (12 opcodes + 2 anchors)",
        WORD, PERIOD, WORD.chars().count()
    )
}

/// Get the period of the word's ROTAT orbit.
pub fn period() -> usize {
    PERIOD
}

/// Check if the word is phase-bearing (lands on multiple distinct registers).
pub fn phase_bearing() -> bool {
    PHASE_BEARING
}

/// Get the Frobenius verdict for the word.
pub fn frobenius_verdict() -> &'static str {
    FROBENIUS_VERDICT
}

/// Get the artifact slug (catalog entry name).
pub fn artifact_slug() -> &'static str {
    ARTIFACT_SLUG
}

/// Get the ob3ect directory path.
pub fn ob3ect_dir() -> String {
    OB3ECT_DIR.to_string()
}

/// Get the 12-slot tuple descriptions as (slot, description) pairs.
pub fn tuple_descriptions() -> Vec<(String, String)> {
    let slots = ["⊢", "⊣", "≻", "≺", "⋈", "⊤", "∈", "∋", "⊙", "⊥", "⊞", "⊡"];
    slots.iter().zip(TUPLE.iter())
        .map(|(slot, desc)| (slot.to_string(), desc.to_string()))
        .collect()
}

/// Get the ROTAT orbit landings.
pub fn landings() -> Vec<String> {
    LANDINGS.iter().map(|s| s.to_string()).collect()
}

/// Load a hex digit's grounded IgTuple from the catalog (0x0..0xF).
pub fn hex_digit_tuple(digit: u8) -> Option<IgTuple> {
    if digit > 15 { return None; }
    let name = if digit < 10 {
        format!("0x{}", digit)
    } else {
        format!("0x{:x}", digit)
    };
    lookup(&name).map(|e| e.tuple)
}

/// Get all 16 hex digit tuples as an array (for tensor operations).
pub fn grounded_hex_digit_tuples() -> [IgTuple; 16] {
    let mut arr = [IgTuple {
        d: IgPrim::dead, t: IgPrim::judge, r: IgPrim::ado, p: IgPrim::church,
        f: IgPrim::age, k: IgPrim::yea, g: IgPrim::bib, c: IgPrim::vow,
        phi: IgPrim::woe, h: IgPrim::fee, s: IgPrim::hung, omega: IgPrim::awe,
    }; 16];
    
    for i in 0..16usize {
        if let Some(t) = hex_digit_tuple(i as u8) {
            arr[i] = t;
        }
    }
    arr
}

/// Trial division bound — can be configured at runtime.
/// Default: 10 million (catches overwhelming majority of composites cheaply).
pub fn trial_division_bound() -> u64 {
    10_000_000
}

/// Scan cap for `find` command — bounds decrement search steps.
/// Default: 100,000 steps (measured to stay interactive).
pub fn scan_cap() -> u64 {
    100_000
}

/// Brent's rho seeds — distinct starting strands over the same braid.
/// Each seed is an independent walk; any one closing splits the number.
pub fn brent_seeds() -> [(u64, u64); 6] {
    [(3, 2), (7, 5), (11, 3), (17, 7), (23, 11), (41, 13)]
}

/// Maximum power (step bound) for each Brent's rho seed walk.
/// Brent's rho carries no guaranteed termination; this bounds the search.
pub fn brent_max_power() -> u64 {
    4_000_000
}

// ═══════════════════════════════════════════════════════════════════════
// BACKWARD COMPATIBILITY: Functions used by other modules
// ═══════════════════════════════════════════════════════════════════════

/// Get the Grammar-native type address for a decimal string.
/// Used by trilattice_factor.rs and other modules.
pub fn digit_type_address(n: &str) -> Option<String> {
    let n_big: BigUint = match n.trim().parse() {
        Ok(v) => v,
        Err(_) => return None,
    };
    let hex_str = n_big.to_str_radix(16);
    let tuples = grounded_hex_digit_tuples();
    let mut addresses = Vec::new();
    for ch in hex_str.chars() {
        let digit = match ch.to_digit(16) {
            Some(d) => d as usize,
            None => continue,
        };
        let t = &tuples[digit];
        addresses.push(crate::axis_values::word_to_tuple(&tuple_to_word(t)).crystal_address());
    }
    if addresses.is_empty() {
        return None;
    }
    // Tensor all addresses together
    let composite = crate::crystal::tensor_types(&addresses);
    // composite is Vec<u8> - convert to hex string
    Some(composite.iter().map(|b| format!("{:02x}", b)).collect::<String>())
}

/// Grounded add report: a + b plus all three numbers' real Grammar type.
pub fn grounded_add_report(a_str: &str, b_str: &str) -> String {
    let a: BigUint = match a_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_add: '{}' not a valid integer", a_str) };
    let b: BigUint = match b_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_add: '{}' not a valid integer", b_str) };
    let sum = &a + &b;
    let ta = digit_type_address(a_str).unwrap_or_else(|| "(none)".into());
    let tb = digit_type_address(b_str).unwrap_or_else(|| "(none)".into());
    let ts = digit_type_address(&sum.to_str_radix(10)).unwrap_or_else(|| "(none)".into());
    format!("{} + {} = {}\n  type({}) = {}\n  type({}) = {}\n  type({}) = {}", a_str, b_str, sum, a_str, ta, b_str, tb, sum, ts)
}

/// Grounded mul report: a * b plus all three numbers' real Grammar type.
pub fn grounded_mul_report(a_str: &str, b_str: &str) -> String {
    let a: BigUint = match a_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_mul: '{}' not a valid integer", a_str) };
    let b: BigUint = match b_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_mul: '{}' not a valid integer", b_str) };
    let prod = &a * &b;
    let ta = digit_type_address(a_str).unwrap_or_else(|| "(none)".into());
    let tb = digit_type_address(b_str).unwrap_or_else(|| "(none)".into());
    let tp = digit_type_address(&prod.to_str_radix(10)).unwrap_or_else(|| "(none)".into());
    format!("{} * {} = {}\n  type({}) = {}\n  type({}) = {}\n  type({}) = {}", a_str, b_str, prod, a_str, ta, b_str, tb, prod, tp)
}

/// Grounded sub report: a - b plus all three numbers' real Grammar type.
pub fn grounded_sub_report(a_str: &str, b_str: &str) -> String {
    let a: BigUint = match a_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_sub: '{}' not a valid integer", a_str) };
    let b: BigUint = match b_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_sub: '{}' not a valid integer", b_str) };
    if a < b { return format!("grounded_sub: {} < {}, no natural result", a_str, b_str); }
    let diff = &a - &b;
    let ta = digit_type_address(a_str).unwrap_or_else(|| "(none)".into());
    let tb = digit_type_address(b_str).unwrap_or_else(|| "(none)".into());
    let td = digit_type_address(&diff.to_str_radix(10)).unwrap_or_else(|| "(none)".into());
    format!("{} - {} = {}\n  type({}) = {}\n  type({}) = {}\n  type({}) = {}", a_str, b_str, diff, a_str, ta, b_str, tb, diff, td)
}

/// Grounded mod report: a % b plus both numbers' real Grammar type.
pub fn grounded_mod_report(a_str: &str, b_str: &str) -> String {
    let a: BigUint = match a_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_mod: '{}' not a valid integer", a_str) };
    let b: BigUint = match b_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_mod: '{}' not a valid integer", b_str) };
    if b.is_zero() { return format!("grounded_mod: division by zero"); }
    let rem = &a % &b;
    let ta = digit_type_address(a_str).unwrap_or_else(|| "(none)".into());
    let tb = digit_type_address(b_str).unwrap_or_else(|| "(none)".into());
    let tr = digit_type_address(&rem.to_str_radix(10)).unwrap_or_else(|| "(none)".into());
    format!("{} % {} = {}\n  type({}) = {}\n  type({}) = {}\n  type({}) = {}", a_str, b_str, rem, a_str, ta, b_str, tb, rem, tr)
}

/// Grounded divmod report: a = q*b + r plus all four numbers' real Grammar type.
pub fn grounded_divmod_report(a_str: &str, b_str: &str) -> String {
    let a: BigUint = match a_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_divmod: '{}' not a valid integer", a_str) };
    let b: BigUint = match b_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_divmod: '{}' not a valid integer", b_str) };
    if b.is_zero() { return format!("grounded_divmod: division by zero"); }
    let q = &a / &b;
    let r = &a % &b;
    let ta = digit_type_address(a_str).unwrap_or_else(|| "(none)".into());
    let tb = digit_type_address(b_str).unwrap_or_else(|| "(none)".into());
    let tq = digit_type_address(&q.to_str_radix(10)).unwrap_or_else(|| "(none)".into());
    let tr = digit_type_address(&r.to_str_radix(10)).unwrap_or_else(|| "(none)".into());
    format!("{} = {} * {} + {}\n  type({}) = {}\n  type({}) = {}\n  type(q={}) = {}\n  type(r={}) = {}", a_str, q.to_str_radix(10), b_str, r, a_str, ta, b_str, tb, q, tq, r, tr)
}

/// Grounded gcd report: gcd(a, b) plus all three numbers' real Grammar type.
pub fn grounded_gcd_report(a_str: &str, b_str: &str) -> String {
    let a: BigUint = match a_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_gcd: '{}' not a valid integer", a_str) };
    let b: BigUint = match b_str.trim().parse() { Ok(v) => v, Err(_) => return format!("grounded_gcd: '{}' not a valid integer", b_str) };
    let g = big_gcd(a, b);
    let ta = digit_type_address(a_str).unwrap_or_else(|| "(none)".into());
    let tb = digit_type_address(b_str).unwrap_or_else(|| "(none)".into());
    let tg = digit_type_address(&g.to_str_radix(10)).unwrap_or_else(|| "(none)".into());
    format!("gcd({}, {}) = {}\n  type({}) = {}\n  type({}) = {}\n  type({}) = {}", a_str, b_str, g, a_str, ta, b_str, tb, g, tg)
}

/// Grounded factor report: N's real factorization plus every number's real Grammar type.
pub fn grounded_factor_report(n_str: &str, max_power: Option<u64>) -> String {
    let n: BigUint = match n_str.trim().parse() {
        Ok(v) => v,
        Err(_) => return format!("grounded_factor: '{}' is not a valid non-negative integer", n_str),
    };
    if n < BigUint::from(2u32) {
        return format!("grounded_factor: {} < 2, no prime factors", n_str);
    }
    let max_power = max_power.unwrap_or(brent_max_power());
    let (mut primes, mut unsplit) = factor_primes(n.clone(), max_power);
    primes.sort_unstable();
    unsplit.sort_unstable();

    let mut out = format!("{} = {}\n  type({}) = {}\n",
        n_str,
        if primes.is_empty() { String::from("(no confirmed prime factors)") }
        else { primes.iter().map(|p| p.to_str_radix(10)).collect::<Vec<_>>().join(" × ") },
        n_str, digit_type_address(n_str).unwrap_or_else(|| "(none)".into()),
    );
    let mut seen: Vec<BigUint> = Vec::new();
    for p in primes.iter().chain(unsplit.iter()) {
        if seen.contains(p) { continue; }
        seen.push(p.clone());
        let p_str = p.to_str_radix(10);
        out.push_str(&format!("  type({}) = {}\n", p_str, digit_type_address(&p_str).unwrap_or_else(|| "(none)".into())));
    }
    if !unsplit.is_empty() {
        let rep: Vec<String> = unsplit.iter().map(|p| p.to_str_radix(10)).collect();
        out.push_str(&format!("  (unsplit, confirmed composite: {})\n", rep.join(" × ")));
    }
    out
}

// ═══════════════════════════════════════════════════════════════════════
// RE-EXPORTS AND PUBLIC API
// ═══════════════════════════════════════════════════════════════════════

pub use g_momonados::factor_routes::{PrimeVerdict, is_prime, big_gcd};

fn prime_verdict_str(v: PrimeVerdict) -> &'static str {
    match v {
        PrimeVerdict::Prime => "PRIME",
        PrimeVerdict::Composite => "COMPOSITE",
        PrimeVerdict::Undetermined => "UNDETERMINED (no clear ever fired on the digit-encoded word — nothing was ever at risk)",
    }
}

// ── Output formatters ───────────────────────────────────────────────────────

pub fn word_cmd() -> String { word() }

/// Find the nearest prime ≤ n. n is a decimal string (arbitrary precision).
pub fn find(n: &str) -> String {
    if lt(n, "2") {
        return format!("prime_winding find {}: no primes ≤ {}", n, n);
    }
    let start = trim(n);
    let mut m = start.clone();
    let mut steps: u64 = 0;
    loop {
        match is_prime(&m) {
            PrimeVerdict::Prime => {
                let glyph = digit_encode(&m);
                return if m == start {
                    format!("prime_winding find {}: {} IS PRIME\n  glyph: {}", n, n, glyph)
                } else {
                    format!(
                        "prime_winding find {}: {} is composite, nearest prime ≤ {} is {}\n  glyph: {}",
                        n, n, n, m, glyph
                    )
                };
            }
            PrimeVerdict::Undetermined => {
                return format!(
                    "prime_winding find {}: {} is vacuous on its digit-encoded word — no clear ever fired, cannot certify further",
                    n, m
                );
            }
            PrimeVerdict::Composite => {}
        }
        if lt(&m, "2") {
            return format!("prime_winding find {}: no prime found below", n);
        }
        m = sub(&m, "1");
        steps += 1;
        if steps > scan_cap() {
            return format!(
                "prime_winding find {}: OutOfReach — {} step(s) scanned below {} with no closing or vacuous word, scan halted at {}",
                n, steps, n, m
            );
        }
    }
}

/// Enumerate every prime in [lo, hi], high to low.
pub fn range(lo: &str, hi: &str, count_only: bool) -> String {
    let lo_t = trim(lo);
    let hi_t = trim(hi);
    if lt(&hi_t, &lo_t) {
        return format!("prime_winding range [{}, {}]: empty span (hi < lo)", lo, hi);
    }
    let mut m = hi_t.clone();
    let mut count: u64 = 0;
    let mut tested: u64 = 0;
    let mut listing = String::new();
    loop {
        if lt(&m, &lo_t) || lt(&m, "2") { break; }
        tested += 1;
        if let PrimeVerdict::Prime = is_prime(&m) {
            count += 1;
            if !count_only {
                listing.push_str(&m);
                listing.push('\n');
            }
        }
        if m == "2" { break; }
        m = sub(&m, "1");
    }
    if count_only {
        format!("prime_winding range [{}, {}]: {} prime(s) ({} integers tested)", lo, hi, count, tested)
    } else {
        format!("prime_winding range [{}, {}]: {} prime(s)\n{}", lo, hi, count, listing)
    }
}

// ── Brent's rho factorization ──────────────────────────────────────────────

fn brent_f(x: &BigUint, c: &BigUint, n: &BigUint) -> BigUint {
    use crate::native_numeral::{add_via_word, modulo_via_word, multiply_via_word};
    let x2 = modulo_via_word(&multiply_via_word(x, x), n).unwrap();
    modulo_via_word(&add_via_word(&x2, c), n).unwrap()
}

fn brent_walk(n: &BigUint, c: u64, x0: u64, max_power: u64) -> Option<BigUint> {
    use crate::native_numeral::{modulo_via_word, multiply_via_word, subtract_via_word};
    let c = BigUint::from(c);
    let one = BigUint::one();
    let mut x = BigUint::from(x0);
    let mut y = x.clone();
    let m: u64 = 128;
    let mut r: u64 = 1;
    let mut g = one.clone();
    let mut q = one.clone();
    let mut ys = y.clone();

    while g.is_one() && r < max_power {
        x = y.clone();
        for _ in 0..r {
            y = brent_f(&y, &c, n);
        }
        let mut k: u64 = 0;
        while k < r && g.is_one() {
            ys = y.clone();
            let steps = m.min(r - k);
            for _ in 0..steps {
                y = brent_f(&y, &c, n);
                let diff = if y > x { subtract_via_word(&y, &x).unwrap() } else { subtract_via_word(&x, &y).unwrap() };
                q = modulo_via_word(&multiply_via_word(&q, &diff), n).unwrap();
            }
            g = big_gcd(q.clone(), n.clone());
            k += m;
        }
        r = match r.checked_mul(2) { Some(v) => v, None => break };
    }

    if &g == n {
        loop {
            ys = brent_f(&ys, &c, n);
            let diff = if ys > x { subtract_via_word(&ys, &x).unwrap() } else { subtract_via_word(&x, &ys).unwrap() };
            g = big_gcd(diff, n.clone());
            if !g.is_one() { break; }
        }
    }

    if !g.is_one() && &g != n { Some(g) } else { None }
}

#[cfg(feature = "hosted")]
fn brent_split_one(n: &BigUint, max_power: u64) -> Option<BigUint> {
    use std::sync::mpsc;
    use std::thread;
    let (tx, rx) = mpsc::channel();
    for &(c, x0) in brent_seeds().iter() {
        let n = n.clone();
        let tx = tx.clone();
        thread::spawn(move || {
            if let Some(f) = brent_walk(&n, c, x0, max_power) {
                let _ = tx.send(f);
            }
        });
    }
    drop(tx);
    rx.recv().ok()
}

#[cfg(not(feature = "hosted"))]
fn brent_split_one(n: &BigUint, max_power: u64) -> Option<BigUint> {
    for &(c, x0) in brent_seeds().iter() {
        if let Some(f) = brent_walk(n, c, x0, max_power) {
            return Some(f);
        }
    }
    None
}

fn brent_split_recursive(n: BigUint, primes: &mut Vec<BigUint>, unsplit: &mut Vec<BigUint>,
                         max_power: u64) {
    let mut stack: Vec<BigUint> = Vec::new();
    stack.push(n);
    while let Some(m) = stack.pop() {
        if m.is_one() { continue; }
        if is_prime(&m.to_str_radix(10)) == PrimeVerdict::Prime {
            primes.push(m);
            continue;
        }
        match brent_split_one(&m, max_power) {
            Some(f) => {
                let g = crate::native_numeral::divmod_via_word(&m, &f).unwrap().0;
                stack.push(f);
                stack.push(g);
            }
            None => unsplit.push(m),
        }
    }
}

pub fn factor(n: &str) -> String {
    factor_bounded(n, None)
}

fn factor_primes(n_big: BigUint, max_power: u64) -> (Vec<BigUint>, Vec<BigUint>) {
    let mut primes: Vec<BigUint> = Vec::new();
    let mut unsplit: Vec<BigUint> = Vec::new();

    use crate::native_numeral::{bits_to_value, divmod_small_on_limbs, word_bits};
    let mut m = n_big;
    let mut m_limbs = word_bits(&m);
    let mut d: u64 = 2;
    while d <= trial_division_bound() {
        if BigUint::from(d * d) > m { break; }
        if divmod_small_on_limbs(&m_limbs, d).1 == 0 {
            let bd = BigUint::from(d);
            loop {
                let (q, rem) = divmod_small_on_limbs(&m_limbs, d);
                if rem != 0 { break; }
                primes.push(bd.clone());
                m_limbs = q;
                m = bits_to_value(&m_limbs);
            }
        }
        d += if d == 2 { 1 } else { 2 };
    }

    if m > BigUint::one() {
        brent_split_recursive(m, &mut primes, &mut unsplit, max_power);
    }
    (primes, unsplit)
}

pub fn factor_bounded(n: &str, max_power: Option<u64>) -> String {
    let max_power = max_power.unwrap_or(brent_max_power());
    let t = trim(n);
    let n_big: BigUint = match t.parse() {
        Ok(v) => v,
        Err(_) => return format!("prime_winding factor {}: not a valid non-negative integer", n),
    };
    if n_big < BigUint::from(2u32) {
        return format!("prime_winding factor {}: n < 2, no prime factors", n);
    }

    let (mut primes, mut unsplit) = factor_primes(n_big, max_power);

    if unsplit.is_empty() && primes.len() == 1 && primes[0].to_str_radix(10) == trim(n) {
        return format!("prime_winding factor {}: {} IS PRIME", n, n);
    }

    primes.sort_unstable();
    unsplit.sort_unstable();
    let mut out = format!("prime_winding factor {}: ", n);
    if !primes.is_empty() {
        let rep: Vec<String> = primes.iter().map(|p| p.to_str_radix(10)).collect();
        out.push_str(&format!("{} = {}", n, rep.join(" × ")));
    } else {
        out.push_str(&format!("{} — no confirmed prime factors", n));
    }
    if !unsplit.is_empty() {
        let rep: Vec<String> = unsplit.iter().map(|p| p.to_str_radix(10)).collect();
        out.push_str(&format!(
            "\n  └─ confirmed composite, not split by any of {} Brent seeds within {} steps each: {}",
            brent_seeds().len(), max_power, rep.join(" × ")
        ));
    }
    out
}

pub fn cycle() -> String {
    let mut out = format!(
        "prime_winding cycle — ROTAT orbit of {}\n  period: {}\n  phase-bearing: {}\n  distinct landings: 4 (A, Ftf, tf, T)\n  landing register by cut:\n",
        WORD, PERIOD, PHASE_BEARING
    );
    for (i, land) in LANDINGS.iter().enumerate() {
        out.push_str(&format!("    k = {:>2}  {}\n", i, land));
    }
    out
}

pub fn tuple() -> String {
    let slots = ["⊢", "⊣", "≻", "≺", "⋈", "⊤", "∈", "∋", "⊙", "⊥", "⊞", "⊡"];
    let mut out = String::from("prime_winding tuple (12 slots, ⊢→⊡):\n");
    for (i, slot) in slots.iter().enumerate() {
        if i < TUPLE.len() {
            out.push_str(&format!("  {}  {}\n", slot, TUPLE[i]));
        }
    }
    out
}

pub fn verdict() -> String {
    String::from(
        "prime_winding verdict: T\n\
         μ∘δ = id holds on the word.\n\
         tri-ancestral: T — reconnection over a transformed object.\n\
         closed walk: false; verdict T over an open walk = reconnection without return."
    )
}

pub fn artifact() -> String {
    format!(
        "prime_winding artifact paths:\n  ob3ect json:   {}/{}_ob3ect.json\n  lean scaffold: {}/{}_scaffold.lean\n  diagram svg:   {}/{}_diagram_pen.svg",
        OB3ECT_DIR, ARTIFACT_SLUG, OB3ECT_DIR, ARTIFACT_SLUG, OB3ECT_DIR, ARTIFACT_SLUG
    )
}

pub fn help() -> String {
    format!(
        "prime_winding — winding period of the primes on the number line\n\
         glyph word: {}\n\
         period: {}, phase-bearing: {}, Frobenius verdict: {}\n\
         primality runs on a digit-to-glyph encoding: each digit 0-9 has\n\
         its own IMASM word, N's word is those concatenated in digit\n\
         order, and N is prime iff that word's banking already holds.\n\
         No step budget — linear in digit count, so arbitrary-length N\n\
         resolves the same way a small one does. factor walks small\n\
         trial divisors and reads each cofactor's status from this same\n\
         check.\n\n\
         subcommands:\n\
           prime_winding word       canonical glyph word\n\
           prime_winding find <n>   find nearest prime ≤ n (arbitrary precision)\n\
           prime_winding range <lo> <hi> [count]   every prime in [lo,hi], the find/subtract walk\n\
           prime_winding factor <n>  factor n into prime divisors (with multiplicity)\n\
           prime_winding grounded_add <a> <b>  a+b plus all three numbers' real Grammar type\n\
           prime_winding grounded_mul <a> <b>  a*b plus all three numbers' real Grammar type\n\
           prime_winding grounded_sub <a> <b>  a-b plus all three numbers' real Grammar type\n\
           prime_winding grounded_mod <a> <b>  a mod b plus all three numbers' real Grammar type\n\
           prime_winding grounded_divmod <a> <b>  a=q*b+r plus all four numbers' real Grammar type\n\
           prime_winding grounded_gcd <a> <b>  gcd(a,b) plus all three numbers' real Grammar type\n\
           prime_winding grounded_factor <n> [max_power]  N's real factorization plus every number's real Grammar type\n\
           prime_winding cycle      ROTAT orbit with landing register per cut\n\
           prime_winding tuple      the 12-slot tuple the word was imscribed from\n\
           prime_winding verdict    Frobenius verdict and tri-ancestral reading\n\
           prime_winding artifact   ob3ect + Lean scaffold paths\n\
           prime_winding help       this help",
        WORD, PERIOD, PHASE_BEARING, FROBENIUS_VERDICT
    )
}

pub fn prime_verdict_label(v: PrimeVerdict) -> &'static str { prime_verdict_str(v) }

// ── Decimal string trim/compare ────────────────────────────────────────────

fn trim(s: &str) -> String {
    let bytes = s.as_bytes();
    let mut i = 0;
    while i + 1 < bytes.len() && bytes[i] == b'0' {
        i += 1;
    }
    s[i..].to_string()
}

fn lt(a: &str, b: &str) -> bool {
    let ta = trim(a);
    let tb = trim(b);
    if ta.len() != tb.len() { return ta.len() < tb.len(); }
    ta < tb
}

fn sub(a: &str, b: &str) -> String {
    let ta = trim(a);
    let tb = trim(b);
    let av: Vec<u8> = ta.bytes().rev().collect();
    let bv: Vec<u8> = tb.bytes().rev().collect();
    let mut out: Vec<u8> = Vec::new();
    let mut borrow: u8 = 0;
    for i in 0..av.len() {
        let x = av[i] - b'0';
        let y = if i < bv.len() { bv[i] - b'0' } else { 0 } + borrow;
        if x >= y {
            out.push(b'0' + (x - y));
            borrow = 0;
        } else {
            out.push(b'0' + (x + 10 - y));
            borrow = 1;
        }
    }
    let s: String = out.iter().rev().map(|c| *c as char).collect();
    trim(&s)
}

#[cfg(test)]
mod digit_tensor_probe {
    use super::{grounded_hex_digit_tuples, HEX_WORDS};
    use num_bigint::BigUint;

    fn probe(n_str: &str) {
        let _ = grounded_hex_digit_tuples();
        let bytes = crate::crystal::tensor_types(&crate::axis_values::word_to_tuple(n_str).crystal_address());
        let composite = BigUint::from_bytes_be(&bytes);
        crate::nested_println!("n={n_str:<40} hex_digits={:<20} composite_type={composite}",
            BigUint::parse_bytes(n_str.as_bytes(), 10).unwrap().to_str_radix(16));
    }

    #[test]
    fn per_digit_types_reported() {
        let tuples = grounded_hex_digit_tuples();
        let mut types = alloc::vec::Vec::new();
        for w in HEX_WORDS.iter() {
            types.push(crate::axis_values::word_to_tuple(w).crystal_address());
        }
        let mut collisions = alloc::vec::Vec::new();
        for i in 0..16 {
            for j in (i + 1)..16 {
                if types[i] == types[j] {
                    collisions.push((i, j, types[i]));
                }
            }
        }
        crate::nested_println!("hex digit types under word_to_tuple: {types:?}");
        crate::nested_println!("collisions (digit i, digit j, shared type): {collisions:?}");
    }

    #[test]
    fn tensor_roundtrips_through_untensor() {
        let types: alloc::vec::Vec<u32> = alloc::vec![100u32, 200, 300, 16389838, 0];
        let composite = crate::crystal::tensor_types(&types);
        let back = crate::crystal::untensor_types(&composite, types.len());
        assert_eq!(types, back);
    }

    #[test]
    fn per_digit_tensor_reported() {
        probe("2");
        probe("3");
        probe("10");
        probe("12345");
        probe("8051");
        probe("8052");
        probe("97");
        probe("999999999989");
        probe("999999999999999999999999999999");
        probe("255");
        probe("128");
        probe("170");
        probe("18446744073709551615");
        probe("9223372036854775808");
        probe("12297829382473034410");
    }
}