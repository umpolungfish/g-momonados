//! factor_pipeline.rs: SEQAX-orchestrated hybrid factorization over
//! arbitrary-precision integers (BigUint throughout; no u64 range limit
//! on the target).
//!
//! Stages, driven forward through the unified_stack SEQAX machine
//! (PREPARE -> DELTA_SPLIT -> CONSTRAIN -> TASK -> MU_FUSE_LICENSE ->
//! CLOSE -> IDLE, never skipping MU_FUSE_LICENSE):
//!   PREPARE       projector sieve: first 95 primes, trial division and
//!                 quadratic-residue (Legendre) mask counts.
//!   DELTA_SPLIT   sieving quadratic sieve over the first 669 primes
//!                 (<= 5000): log-weight sieve over interval batches,
//!                 exact strip confirmation per candidate, SIXTEEN_3
//!                 claim-pack state tracking per candidate (0 untested,
//!                 1 stripped, 3 smooth, 7 colliding partial), GF(2)
//!                 dependency elimination to a congruence of squares.
//!   CONSTRAIN     reduced binary quadratic forms of discriminant -4N:
//!                 ambiguous forms (b'=0, a=2b', or a=c) checked for a
//!                 nontrivial gcd(a, N), within a pair budget.
//!   TASK          period extraction: batched BSGS order via
//!                 gpu_shor::order_bsgs when N fits u64 and the table
//!                 is tractable; capped-table BigUint BSGS
//!                 (winding_period::winding_order_big_capped) above
//!                 u64 as a last resort after semiprimeorbit fails
//!                 (its table cost must not block the proven path);
//!                 belnap coherence ratio reported where the
//!                 classical period loop is affordable.
//!   MU_FUSE_LICENSE  certification: exact BigUint product check plus
//!                 factor_operator::certify on the ambient lanes.
//! Failed stages are archived in a local museum log; every stage runs
//! and reports independently, the first certified candidate wins.

use alloc::format;
use alloc::string::String;
use alloc::vec::Vec;
use num_bigint::BigUint;
use num_traits::ToPrimitive;

use crate::unified_stack::{SeqState, Seqax};

fn gcd_big(mut a: BigUint, mut b: BigUint) -> BigUint {
    while b != BigUint::from(0u32) {
        let t = a.clone() % &b;
        a = b;
        b = t;
    }
    a
}

fn powmod_u64(mut base: u64, mut exp: u64, modulus: u64) -> u64 {
    if modulus == 1 {
        return 0;
    }
    let mut result: u128 = 1;
    let m = modulus as u128;
    base %= modulus;
    let mut b = base as u128;
    while exp > 0 {
        if exp & 1 == 1 {
            result = result * b % m;
        }
        exp >>= 1;
        b = b * b % m;
    }
    result as u64
}

fn powmod_big(base: &BigUint, exp: &BigUint, modulus: &BigUint) -> BigUint {
    base.modpow(exp, modulus)
}

fn small_div_exact(v: &mut BigUint, p: u64) -> u64 {
    let pd = BigUint::from(p);
    let mut count = 0u64;
    loop {
        if &*v % &pd != BigUint::from(0u32) {
            break;
        }
        *v /= &pd;
        count += 1;
    }
    count
}

fn first_primes(count: usize) -> Vec<u64> {
    let mut primes = Vec::new();
    let mut cand = 2u64;
    while primes.len() < count {
        let mut is_p = true;
        for &p in &primes {
            if p * p > cand {
                break;
            }
            if cand % p == 0 {
                is_p = false;
                break;
            }
        }
        if is_p {
            primes.push(cand);
        }
        cand += 1;
    }
    primes
}

#[derive(Clone)]
struct Candidate {
    p: BigUint,
    q: BigUint,
    stage: &'static str,
}

fn make_candidate(p: BigUint, n: &BigUint, stage: &'static str) -> Option<Candidate> {
    let one = BigUint::from(1u32);
    if p > one && p < *n {
        let q = n / &p;
        let (lo, hi) = if p < q { (p, q) } else { (q, p) };
        return Some(Candidate {
            p: lo,
            q: hi,
            stage,
        });
    }
    None
}

fn stage_projector(n: &BigUint, primes: &[u64]) -> (Option<Candidate>, String) {
    let mut found = None;
    let mut legendre_neg = 0usize;
    let mut legendre_pos = 0usize;
    for &p in primes {
        let pd = BigUint::from(p);
        if pd >= *n {
            continue;
        }
        if n % &pd == BigUint::from(0u32) {
            found = make_candidate(pd.clone(), n, "projector_trial_division");
            break;
        }
        let nmodp = (n % &pd).to_u64().unwrap_or(0);
        let v = powmod_u64(nmodp, (p - 1) / 2, p);
        if v == p - 1 {
            legendre_neg += 1;
        } else if v == 1 {
            legendre_pos += 1;
        }
    }
    let detail = format!(
        "channels=95 trial_division_found={} legendre_neg={} legendre_pos={}",
        found.is_some(),
        legendre_neg,
        legendre_pos
    );
    (found, detail)
}

/// Tonelli-Shanks square root of a modulo prime p (u64, p <= 5000).
fn tonelli(a: u64, p: u64) -> Option<u64> {
    if a == 0 {
        return Some(0);
    }
    if powmod_u64(a, (p - 1) / 2, p) != 1 {
        return None;
    }
    if p % 4 == 3 {
        return Some(powmod_u64(a, (p + 1) / 4, p));
    }
    let mut q = p - 1;
    let mut s = 0u32;
    while q % 2 == 0 {
        q /= 2;
        s += 1;
    }
    let mut z = 2u64;
    while powmod_u64(z, (p - 1) / 2, p) != p - 1 {
        z += 1;
    }
    let mut c = powmod_u64(z, q, p);
    let mut x = powmod_u64(a, (q + 1) / 2, p);
    let mut t = powmod_u64(a, q, p);
    let mut m = s;
    while t != 1 {
        let mut i = 1u32;
        let mut t2 = (t as u128 * t as u128 % p as u128) as u64;
        while i < m && t2 != 1 {
            t2 = (t2 as u128 * t2 as u128 % p as u128) as u64;
            i += 1;
        }
        let b = powmod_u64(c, 1u64 << (m - i - 1), p);
        x = (x as u128 * b as u128 % p as u128) as u64;
        c = (b as u128 * b as u128 % p as u128) as u64;
        t = (t as u128 * c as u128 % p as u128) as u64;
        m = i;
    }
    Some(x)
}

const FB_PRIMES: usize = 669;
const FB_WORDS: usize = 11;
const MAX_RELATIONS: usize = 1024;
const REL_WORDS: usize = 16;
const SIEVE_BATCH: usize = 1 << 21;
const MAX_BATCHES: usize = 16;

fn highest_bit(mask: &[u64; FB_WORDS]) -> Option<usize> {
    for w in (0..FB_WORDS).rev() {
        if mask[w] != 0 {
            return Some(w * 64 + (63 - mask[w].leading_zeros() as usize));
        }
    }
    None
}

const FB_BITS_LEN: usize = FB_PRIMES;

fn sieve_logs_for(
    _kn: &BigUint,
    x0: &BigUint,
    batch: usize,
    base_primes: &[u64],
    prime_roots: &[(usize, u64, f64)],
) -> Vec<f64> {
    let mut logs = vec![0.0f64; batch];
    for &(idx, r, lp) in prime_roots {
        let p = base_primes[idx];
        let x0mod = (x0 % BigUint::from(p)).to_u64().unwrap_or(0);
        let starts = [(r + p - x0mod) % p, (p - r + p - x0mod) % p];
        for &st in &starts {
            let mut x_idx = st as usize;
            while x_idx < batch {
                logs[x_idx] += lp;
                x_idx += p as usize;
            }
        }
    }
    logs
}

fn prime_roots_for(kn: &BigUint, base_primes: &[u64]) -> Vec<(usize, u64, f64)> {
    let mut out = Vec::new();
    for (idx, &p) in base_primes.iter().enumerate() {
        let nmodp = (kn % &BigUint::from(p)).to_u64().unwrap_or(0);
        if let Some(r) = tonelli(nmodp, p) {
            out.push((idx, r, (p as f64).ln()));
        }
    }
    out
}

fn is_prob_prime_big(n: &BigUint) -> bool {
    // Miller-Rabin with the first 12 prime bases (deterministic below
    // 3.3e24; probabilistic above). Used only to classify large-prime
    // cofactors; a misclassification yields an invalid merged relation
    // whose dependency simply fails the gcd/certify checks downstream.
    let small: [u64; 12] = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37];
    let one = BigUint::from(1u32);
    let zero = BigUint::from(0u32);
    if n < &BigUint::from(2u32) {
        return false;
    }
    for &p in &small {
        let pb = BigUint::from(p);
        if n == &pb {
            return true;
        }
        if n % &pb == zero {
            return false;
        }
    }
    let mut d = n - &one;
    let mut s = 0u32;
    while &d % &BigUint::from(2u32) == zero {
        d /= &BigUint::from(2u32);
        s += 1;
    }
    let nm1 = n - &one;
    'bases: for &a in &small {
        let mut x = powmod_big(&BigUint::from(a), &d, n);
        if x == one || x == nm1 {
            continue;
        }
        for _ in 0..s - 1 {
            x = (&x * &x) % n;
            if x == nm1 {
                continue 'bases;
            }
        }
        return false;
    }
    true
}

fn stage_qs(n: &BigUint) -> (Option<Candidate>, String) {
    let base_primes = first_primes(FB_PRIMES);
    // Multiplier selection: score each candidate k by total sieve
    // log-weight over a sample interval (higher weight = denser
    // smoothness for k*N), pick the maximum.
    let sample = 1usize << 18;
    let mut best_k: u64 = 1;
    let mut best_score = f64::NEG_INFINITY;
    for &k in &[1u64, 2, 3, 5, 6, 7, 10, 11, 14, 15, 21, 22, 30] {
        let kn = n * BigUint::from(k);
        let mut x0 = kn.sqrt();
        if &x0 * &x0 < kn {
            x0 += BigUint::from(1u32);
        }
        let roots = prime_roots_for(&kn, &base_primes);
        let logs = sieve_logs_for(&kn, &x0, sample, &base_primes, &roots);
        let score: f64 = logs.iter().sum();
        if score > best_score {
            best_score = score;
            best_k = k;
        }
    }
    let kn = n * BigUint::from(best_k);
    let roots = prime_roots_for(&kn, &base_primes);
    // Relation tuple: (x, parity mask, smooth exponents, large-prime
    // factor for merged relations). A merged relation satisfies
    // x^2 = smooth_part * lp^2, so dependency evaluation must fold
    // one factor of lp per included merged relation into Y.
    let mut relations: Vec<(BigUint, [u64; FB_WORDS], Vec<u16>, Option<BigUint>)> = Vec::new();
    let mut lp_map: std::collections::HashMap<
        String,
        (BigUint, [u64; FB_WORDS], Vec<u16>, BigUint),
    > = std::collections::HashMap::new();
    let mut lp_harvested: u64 = 0;
    let mut lp_merged: u64 = 0;
    let mut state_counts = [0u64; 16];
    let mut trials: u64 = 0;
    let mut x0 = kn.sqrt();
    if &x0 * &x0 < kn {
        x0 += BigUint::from(1u32);
    }
    let batch_base = x0.clone();
    'batches: for batch in 0..MAX_BATCHES {
        let bx = &batch_base + BigUint::from(batch as u64 * SIEVE_BATCH as u64);
        let logs = sieve_logs_for(&kn, &bx, SIEVE_BATCH, &base_primes, &roots);
        for t in 0..SIEVE_BATCH {
            if relations.len() >= MAX_RELATIONS {
                break 'batches;
            }
            trials += 1;
            state_counts[0] += 1;
            let xv = &bx + BigUint::from(t as u64);
            let mut v = &xv * &xv - &kn;
            let lnv = v.to_f64().map(|f| f.ln()).unwrap_or(f64::INFINITY);
            if logs[t] < 0.5 * lnv {
                continue;
            }
            let mut exps = vec![0u16; FB_BITS_LEN];
            let mut stripped_any = false;
            for (idx, &p) in base_primes.iter().enumerate() {
                let cnt = small_div_exact(&mut v, p);
                if cnt > 0 {
                    exps[idx] = cnt.min(255) as u16;
                    stripped_any = true;
                }
                if v == BigUint::from(1u32) {
                    break;
                }
            }
            let is_one = v == BigUint::from(1u32);
            let is_lp = !is_one
                && stripped_any
                && v > BigUint::from(base_primes[FB_BITS_LEN - 1])
                && is_prob_prime_big(&v);
            let state = if is_one {
                3 // {N, T} smooth
            } else if is_lp {
                7 // {N, T, F} 1-large-prime partial
            } else if stripped_any {
                1 // {N} stripped, composite cofactor
            } else {
                0
            };
            state_counts[state] += 1;
            if is_one {
                let mut mask = [0u64; FB_WORDS];
                for (idx, &e) in exps.iter().enumerate() {
                    if e % 2 == 1 {
                        mask[idx / 64] |= 1u64 << (idx % 64);
                    }
                }
                relations.push((xv, mask, exps, None));
            } else if is_lp {
                lp_harvested += 1;
                let key = v.to_string();
                let mut mask = [0u64; FB_WORDS];
                for (idx, &e) in exps.iter().enumerate() {
                    if e % 2 == 1 {
                        mask[idx / 64] |= 1u64 << (idx % 64);
                    }
                }
                if let Some((prev_x, prev_mask, prev_exps, prev_lp)) = lp_map.get(&key) {
                    // Merge: same large prime twice cancels in parity.
                    // Only merged relations enter the elimination pool;
                    // singletons are stored solely as merge partners.
                    let mut mexps = vec![0u16; FB_BITS_LEN];
                    for a in 0..FB_BITS_LEN {
                        mexps[a] = prev_exps[a] + exps[a];
                    }
                    let mut mmask = [0u64; FB_WORDS];
                    for w in 0..FB_WORDS {
                        mmask[w] = prev_mask[w] ^ mask[w];
                    }
                    let mx = (prev_x * &xv) % n;
                    relations.push((mx, mmask, mexps, Some(prev_lp.clone())));
                    lp_merged += 1;
                } else {
                    lp_map.insert(key, (xv, mask, exps, v.clone()));
                }
            }
        }
    }
    // GF(2) elimination with combination tracking.
    let mut basis: [Option<([u64; FB_WORDS], [u64; REL_WORDS])>; FB_BITS_LEN] =
        [None; FB_BITS_LEN];
    let mut dependencies: Vec<[u64; REL_WORDS]> = Vec::new();
    for (i, &(_, mask0, _, _)) in relations.iter().enumerate() {
        let mut mask = mask0;
        let mut combo = [0u64; REL_WORDS];
        combo[i / 64] |= 1u64 << (i % 64);
        while let Some(hb) = highest_bit(&mask) {
            match basis[hb] {
                Some((bm, bc)) => {
                    for w in 0..FB_WORDS {
                        mask[w] ^= bm[w];
                    }
                    for w in 0..REL_WORDS {
                        combo[w] ^= bc[w];
                    }
                }
                None => {
                    basis[hb] = Some((mask, combo));
                    break;
                }
            }
        }
        if highest_bit(&mask).is_none() && combo.iter().any(|&c| c != 0) {
            dependencies.push(combo);
        }
    }
    let mut found = None;
    for combo in &dependencies {
        let mut xv = BigUint::from(1u32);
        let mut esum = vec![0u64; FB_BITS_LEN];
        for i in 0..relations.len() {
            if combo[i / 64] & (1u64 << (i % 64)) != 0 {
                xv = (&xv * &relations[i].0) % n;
                for a in 0..FB_BITS_LEN {
                    esum[a] += relations[i].2[a] as u64;
                }
            }
        }
        let mut yv = BigUint::from(1u32);
        for a in 0..FB_BITS_LEN {
            if esum[a] > 0 {
                let pbig = BigUint::from(base_primes[a]);
                yv = (&yv * powmod_big(&pbig, &BigUint::from(esum[a] / 2), n)) % n;
            }
        }
        for i in 0..relations.len() {
            if combo[i / 64] & (1u64 << (i % 64)) != 0 {
                if let Some(lp) = &relations[i].3 {
                    yv = (&yv * lp) % n;
                }
            }
        }
        for cand in [
            gcd_big((xv.clone() + n - &yv) % n, n.clone()),
            gcd_big((xv.clone() + &yv) % n, n.clone()),
        ] {
            if let Some(cd) = make_candidate(cand, n, "qs_inclosure_lattice") {
                found = Some(cd);
                break;
            }
        }
        if found.is_some() {
            break;
        }
    }
    let detail = format!(
        "multiplier_k={best_k} base_primes={FB_BITS_LEN} sieve_batches={MAX_BATCHES}x{SIEVE_BATCH} trials={trials} relations={} lp_harvested={lp_harvested} lp_merged={lp_merged} dependencies={} states[0,1,3,7]=[{},{},{},{}] saturated15_pending_dependency_check",
        relations.len(),
        dependencies.len(),
        state_counts[0],
        state_counts[1],
        state_counts[3],
        state_counts[7]
    );
    (found, detail)
}
fn stage_forms(n: &BigUint) -> (Option<Candidate>, String) {
    let sqrt_n_big = n.sqrt();
    let sqrt_n: u64 = sqrt_n_big.to_u64().unwrap_or(u64::MAX);
    let a_max: u64 = ((BigUint::from(4u32) * n / BigUint::from(3u32))
        .sqrt())
    .to_u64()
    .unwrap_or(u64::MAX);
    let budget: u64 = 5_000_000;
    let mut checked: u64 = 0;
    let mut ambiguous: u64 = 0;
    let mut found = None;
    'outer: for a in 1..=a_max {
        let lo = if sqrt_n > a { sqrt_n - a } else { 0 };
        let mut bp = lo + 1;
        while bp <= sqrt_n {
            checked += 1;
            if checked > budget {
                break 'outer;
            }
            let bp_big = BigUint::from(bp);
            let numer = &bp_big * &bp_big + n;
            if &numer % &BigUint::from(a) == BigUint::from(0u32) {
                let c_big = &numer / &BigUint::from(a);
                let is_ambig = bp == 0
                    || BigUint::from(a) == BigUint::from(2u32) * &bp_big
                    || c_big == BigUint::from(a);
                if is_ambig {
                    ambiguous += 1;
                    let g = gcd_big(BigUint::from(a), n.clone());
                    if let Some(cd) = make_candidate(g, n, "quadratic_forms_ambiguous") {
                        found = Some(cd);
                        break 'outer;
                    }
                }
            }
            if bp == sqrt_n {
                break;
            }
            bp += 1;
        }
        if a > budget {
            break;
        }
    }
    let detail = format!(
        "forms_checked={checked} ambiguous_found={ambiguous} budget_exhausted={}",
        checked > budget
    );
    (found, detail)
}

fn stage_period(n: &BigUint) -> (Option<Candidate>, String) {
    let Some(n64) = n.to_u64() else {
        // Above u64 the capped BigUint BSGS table build (2M word-native
        // steps) takes minutes in debug and must not block the proven
        // semiprimeorbit path, so it runs as a last resort after that
        // stage fails (see stage_period_big and its call site below).
        // Measured 2026-12-14: running it inline before semiprimeorbit
        // pushed the 46-digit target past a 900 s timeout.
        return (
            None,
            format!(
                "bits={} period_r=0 method=biguint_bsgs_deferred_after_semiprimeorbit",
                n.bits()
            ),
        );
    };
    let bits = 64 - n64.leading_zeros() as usize;
    let m_needed = {
        let mut r = (n64 as f64).sqrt() as u64;
        while (r + 1) * (r + 1) <= n64 {
            r += 1;
        }
        while r * r > n64 {
            r -= 1;
        }
        r + 1
    };
    let (r_opt, method) = if m_needed <= 20_000_000 {
        (crate::gpu_shor::order_bsgs(2, n64, m_needed), "gpu_bsgs")
    } else {
        (None, "bsgs_skipped_table_too_large")
    };
    let r = r_opt.unwrap_or(0);
    let mut found = None;
    if r > 0 && r % 2 == 0 {
        let h = powmod_u64(2, r / 2, n64);
        for cand in [gcd_u64((h + n64 - 1) % n64, n64), gcd_u64((h + 1) % n64, n64)] {
            if cand > 1 && cand < n64 {
                found = make_candidate(BigUint::from(cand), n, "belnap_shor_period");
                break;
            }
        }
    }
    let ratio_detail = if n64 <= 10_000_000_000 {
        format!(
            "belnap_coherence_ratio={:.4}",
            crate::belnap_shor::run_belnap_shor(bits, 2, n64).ratio
        )
    } else {
        "belnap_coherence_ratio=skipped_large_n".to_string()
    };
    let detail = format!(
        "bits={} period_r={r} method={method} bsgs_table_m={m_needed} {ratio_detail}",
        bits + 1
    );
    (found, detail)
}

/// Last-resort capped BigUint BSGS period stage for n above u64:
/// finds ord_n(2) when r < cap*(cap+1), then the usual
/// gcd(2^(r/2) ± 1, n) split. Runs only after semiprimeorbit has
/// failed, so its table cost never delays a certified path.
fn stage_period_big(n: &BigUint) -> (Option<Candidate>, String) {
    if n.to_u64().is_some() {
        return (None, "method=biguint_bsgs_skipped_u64_range".to_string());
    }
    let cap: u64 = 2_000_000;
    let two = BigUint::from(2u32);
    let (found, r, method) = match crate::winding_period::winding_order_big_capped(&two, n, cap) {
        crate::winding_period::WindingBig::Order(r) => {
            let mut found = None;
            if r > 0 && r % 2 == 0 {
                let h = powmod_big(&two, &BigUint::from(r / 2), n);
                let one = BigUint::from(1u32);
                for cand in [gcd_big((h.clone() + n - &one) % n, n.clone()), gcd_big((h + &one) % n, n.clone())] {
                    if cand > one && cand < *n {
                        found = make_candidate(cand, n, "belnap_shor_period_big");
                        break;
                    }
                }
            }
            (found, r, "biguint_bsgs_capped")
        }
        crate::winding_period::WindingBig::NotInGroup => (None, 0, "biguint_bsgs_not_in_group"),
        crate::winding_period::WindingBig::OutOfReach => (None, 0, "biguint_bsgs_out_of_reach"),
    };
    let detail = format!(
        "bits={} period_r={r} method={method} bsgs_cap={cap} coverage_r_lt={}",
        n.bits(),
        cap.saturating_mul(cap + 1)
    );
    (found, detail)
}

fn stage_semiprimeorbit(n: &BigUint) -> (Option<Candidate>, String) {
    // In-process y_divisor path (resident-glut producer via
    // FactorSynthesis), captured instead of the lib wrapper's bridge
    // subprocess dispatch, which fails inside a seeded REPL session.
    let args: Vec<String> = alloc::vec!["factor".to_string(), n.to_string()];
    let mut output: Vec<u8> = Vec::new();
    let code = crate::run_y_divisor(&args, |bytes| output.extend_from_slice(bytes));
    if code != 0 {
        return (None, format!("semiprimeorbit_failed_code={code}"));
    }
    let text = String::from_utf8_lossy(&output).to_string();
    let mut divisor: Option<BigUint> = None;
    let mut quotient: Option<BigUint> = None;
    let mut producer = String::new();
    for line in text.lines() {
        for part in line.split_whitespace() {
            if let Some(v) = part.strip_prefix("factor=") {
                divisor = v.parse::<BigUint>().ok();
            } else if let Some(v) = part.strip_prefix("cofactor=") {
                quotient = v.parse::<BigUint>().ok();
            } else if let Some(v) = part.strip_prefix("producer=") {
                producer = v.to_string();
            }
        }
    }
    let (Some(p), Some(q)) = (divisor, quotient) else {
        return (None, "semiprimeorbit_failed=no_factor_line".to_string());
    };
    let product_ok = &p * &q == *n;
    let stage: &'static str = match producer.as_str() {
        "prepared-glut" => "semiprimeorbit_prepared_glut",
        "resident-glut" => "semiprimeorbit_resident_glut",
        "arm-trap-mu-delta" => "semiprimeorbit_arm_trap",
        "bitfold" => "semiprimeorbit_bitfold",
        "winding" => "semiprimeorbit_winding",
        _ => "semiprimeorbit",
    };
    let cand = if product_ok {
        make_candidate(p, n, stage)
    } else {
        None
    };
    (
        cand,
        format!(
            "producer={producer} evidence_lines={} product_ok={product_ok}",
            text.lines().count()
        ),
    )
}

fn gcd_u64(mut a: u64, mut b: u64) -> u64 {
    while b != 0 {
        let t = a % b;
        a = b;
        b = t;
    }
    a
}

pub fn run(n_val: &BigUint) -> String {
    let mut out = format!("factor_pipeline: N={n_val} SEQAX-orchestrated hybrid factorization (arbitrary precision)\n");
    let mut museum: Vec<String> = Vec::new();
    let mut fsm = Seqax::new();
    let step = |fsm: &mut Seqax, s: SeqState, museum: &mut Vec<String>| {
        if let Err(e) = fsm.transition(s) {
            museum.push(format!("SEQAX trap: {e}"));
        }
    };

    step(&mut fsm, SeqState::Prepare, &mut museum);
    let primes95 = first_primes(95);
    let (cand_sieve, det_sieve) = stage_projector(n_val, &primes95);
    out.push_str(&format!("  [PREPARE projector_sieve] {det_sieve}\n"));

    step(&mut fsm, SeqState::DeltaSplit, &mut museum);
    // Above 100 bits the sieve smoothness density over primes <= 5000
    // collapses (measured: 342 relations from 33.5M candidates at
    // 30 digits); skip QS there and let the semiprimeorbit path in
    // TASK carry large targets.
    let (cand_qs, det_qs) = if n_val.bits() > 100 {
        (None, "qs_skipped_bits_gt_100_sieve_density".to_string())
    } else {
        stage_qs(n_val)
    };
    out.push_str(&format!("  [DELTA_SPLIT qs_sieve] {det_qs}\n"));

    step(&mut fsm, SeqState::Constrain, &mut museum);
    // Forms enumeration has produced no candidate at any measured
    // size; above 100 bits its BigUint pair budget only delays the
    // semiprimeorbit stage. Skip there, keep it for small targets.
    let (cand_forms, det_forms) = if n_val.bits() > 100 {
        (None, "forms_skipped_bits_gt_100_budget".to_string())
    } else {
        stage_forms(n_val)
    };
    out.push_str(&format!("  [CONSTRAIN quadratic_forms] {det_forms}\n"));

    step(&mut fsm, SeqState::Task, &mut museum);
    let (cand_period_bsgs, det_period) = stage_period(n_val);
    out.push_str(&format!("  [TASK belnap_period] {det_period}\n"));
    // OS semiprimeorbit path (resident-glut/prepared-glut producer via
    // y_divisor) as the large-N carrier, invoked only when no earlier
    // stage produced a candidate.
    let (mut cand_period, det_orbit) =
        if cand_sieve.is_none() && cand_qs.is_none() && cand_forms.is_none() && cand_period_bsgs.is_none() {
            let (c, d) = stage_semiprimeorbit(n_val);
            out.push_str(&format!("  [TASK semiprimeorbit] {d}\n"));
            (c, d)
        } else {
            (cand_period_bsgs, String::new())
        };
    let _ = det_orbit;
    // Last resort above u64: capped BigUint BSGS period. Its table
    // cost runs only here, after every proven stage has failed.
    if cand_sieve.is_none() && cand_qs.is_none() && cand_forms.is_none() && cand_period.is_none() {
        let (c, d) = stage_period_big(n_val);
        out.push_str(&format!("  [TASK belnap_period_big] {d}\n"));
        cand_period = c;
    }

    let candidate = cand_sieve
        .clone()
        .or_else(|| cand_qs.clone())
        .or_else(|| cand_forms.clone())
        .or_else(|| cand_period.clone());
    if candidate.is_none() {
        museum.push(format!("no certified candidate for N={n_val}"));
    }
    for (label, c) in [
        ("projector", &cand_sieve),
        ("qs", &cand_qs),
        ("forms", &cand_forms),
        ("period", &cand_period),
    ] {
        match c {
            Some(cd) => out.push_str(&format!(
                "    stage {} (via {label}): candidate {} x {} = {}\n",
                cd.stage,
                cd.p,
                cd.q,
                &cd.p * &cd.q
            )),
            None => museum.push(format!("stage {label}: no candidate")),
        }
    }

    step(&mut fsm, SeqState::MuFuseLicense, &mut museum);
    let mut certified = false;
    if let Some(cd) = &candidate {
        let product_ok = &cd.p * &cd.q == *n_val;
        let m = n_val.bits() as usize;
        let p_lane = crate::factor_operator::lane_from_biguint(&cd.p, m);
        let q_lane = crate::factor_operator::lane_from_biguint(&cd.q, m);
        let k_lane = crate::factor_operator::mul_ambient(&p_lane, &q_lane);
        let state = crate::factor_operator::FactorState {
            p: p_lane,
            q: q_lane,
            k: k_lane,
        };
        let cert = crate::factor_operator::certify(n_val, m, &state);
        certified = product_ok && cert.all_pass();
        out.push_str(&format!(
            "  [MU_FUSE_LICENSE certify] product_ok={product_ok} reconstruction={} classical={}/{} coupling={} symmetric={} fixed_point={} all_pass={}\n",
            cert.reconstruction,
            cert.classical_p,
            cert.classical_q,
            cert.coupling_preserved,
            cert.symmetric,
            cert.fixed_point,
            cert.all_pass()
        ));
        if !certified {
            museum.push(format!(
                "certification incomplete for candidate {}x{} of N={n_val}",
                cd.p, cd.q
            ));
        }
    } else {
        out.push_str("  [MU_FUSE_LICENSE certify] no candidate to certify\n");
    }

    step(&mut fsm, SeqState::Close, &mut museum);
    step(&mut fsm, SeqState::Idle, &mut museum);
    out.push_str(&format!(
        "  [CLOSE] seqax_state={:?} winding={} chain_verified={} museum_entries={}\n",
        fsm.state(),
        fsm.winding(),
        fsm.verify_chain(),
        museum.len()
    ));
    for entry in &museum {
        out.push_str(&format!("    museum: {entry}\n"));
    }
    out.push_str(&format!(
        "\n  {}\n",
        if certified {
            match &candidate {
                Some(cd) => format!(
                    "CERTIFIED FACTORIZATION {} = {} x {} (stage {})",
                    n_val, cd.p, cd.q, cd.stage
                ),
                None => "CERTIFIED (no candidate recorded)".to_string(),
            }
        } else {
            "NO CERTIFIED FACTORIZATION".to_string()
        }
    ));
    out
}
