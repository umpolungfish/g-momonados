//! Winding One-Shot Primality & Factoring
//! Implementing oneshot_prime_winder (BSGS multiplicative winding_order returning Belnap
//! T/F/B verdicts), nested_oneshot, and doubly_nested_oneshot with Brent cycle factorization.

use crate::trilattice::Belnap4;
use crate::imasm::{
    parse_word, canonical_program, winding_order, imasm_powmod, imasm_gcd, mod_mul_u64,
};

/// Result of the one-shot prime winder.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct PrimeWinderResult {
    pub n: u64,
    pub verdict: Belnap4,
    pub word_period: u64,
    pub fermat_base2_passes: bool,
    pub winding_ord_base2: Option<u64>,
}

/// One-shot prime winder (canonical program V: ⊢⊙∈≻⊤⋈≺⊥⊞∋⊡⋈⊙⊣, period 20).
/// Returns Belnap4 verdict: T = prime, F = composite, B = Fermat pseudoprime (contradictory).
pub fn oneshot_prime_winder(n: u64) -> PrimeWinderResult {
    if n < 2 {
        return PrimeWinderResult {
            n,
            verdict: Belnap4::F,
            word_period: 0,
            fermat_base2_passes: false,
            winding_ord_base2: None,
        };
    }

    let prog = parse_word(canonical_program("V").unwrap()).unwrap();
    let period = crate::imasm::crystal_period(&prog);

    if n == 2 {
        return PrimeWinderResult {
            n,
            verdict: Belnap4::T,
            word_period: period,
            fermat_base2_passes: true,
            winding_ord_base2: winding_order(2, n),
        };
    }
    if n % 2 == 0 {
        return PrimeWinderResult {
            n,
            verdict: Belnap4::F,
            word_period: period,
            fermat_base2_passes: false,
            winding_ord_base2: None,
        };
    }

    // Fermat base-2 test
    let fermat_passes = imasm_powmod(2, n - 1, n) == 1;

    // BSGS winding order of 2 mod n
    let wo = winding_order(2, n);

    // Verdict: T if prime (Fermat passes AND winding order = n-1), F if composite,
    // B if Fermat pseudoprime (passes Fermat but not prime)
    let verdict = if fermat_passes {
        if wo == Some(n - 1) {
            Belnap4::T
        } else {
            Belnap4::B
        }
    } else {
        Belnap4::F
    };

    PrimeWinderResult {
        n,
        verdict,
        word_period: period,
        fermat_base2_passes: fermat_passes,
        winding_ord_base2: wo,
    }
}

/// Brent cycle detection factorization.
pub fn brent_factor(n: u64) -> Option<u64> {
    if n % 2 == 0 {
        return Some(2);
    }
    if n < 2 {
        return None;
    }

    let mut y = 2u64;
    let mut c = 1u64;
    let m = 128u64;
    let mut g = 1u64;
    let mut r = 1u64;
    let mut q = 1u64;

    while g == 1 {
        let x = y;
        for _ in 0..r {
            y = (mod_mul_u64(y, y, n) + c) % n;
        }
        let mut k = 0;
        while k < r && g == 1 {
            let mut ys = y;
            for _ in 0..m.min(r - k) {
                ys = (mod_mul_u64(ys, ys, n) + c) % n;
                let diff = if x > ys { x - ys } else { ys - x };
                q = mod_mul_u64(q, diff, n);
            }
            g = imasm_gcd(q, n);
            k += m;
        }
        r <<= 1;
    }

    if g == n {
        // Retry with different parameters
        c = (c + 1) % n;
        if c == 0 { c = 1; }
        y = 2;
        g = 1;
        r = 1;
        q = 1;
        // Second attempt (simplified)
        while g == 1 {
            y = (mod_mul_u64(y, y, n) + c) % n;
            let diff = if y > 2 { y - 2 } else { 2 - y };
            g = imasm_gcd(diff, n);
        }
    }

    if g > 1 && g < n {
        Some(g)
    } else {
        None
    }
}

/// Full factorization using nested one-shot + Brent.
pub fn factor_oneshot_brent(n: u64) -> Vec<u64> {
    let mut factors = Vec::new();
    let mut m = n;

    while m > 1 {
        let result = oneshot_prime_winder(m);
        if result.verdict == Belnap4::T {
            factors.push(m);
            break;
        }
        if let Some(f) = brent_factor(m) {
            factors.push(f);
            m /= f;
        } else {
            factors.push(m);
            break;
        }
    }

    factors.sort();
    factors
}