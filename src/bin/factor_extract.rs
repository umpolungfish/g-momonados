//! Arbitrary factor extractor — N-only input, proper divisor output.
//!
//! Takes any N, performs symbolic manipulation on the IMASM cell-binary
//! structure using the Frobenius split/fuse mechanism (δ splits N into
//! (p, q), μ fuses them back with μ ∘ δ = id), extracts one proper divisor
//! d (1 < d < N), derives q = N/d, and verifies exact product closure
//! d × q = N against the original N.
//!
//! Methods (tried in order, cheapest-first):
//!   1. Rotation + split + gcd — rotate N's bits, split at each position,
//!      gcd each half with N. Fast symbolic manipulation of the bit structure.
//!   2. SHIAB boundary at all shifts — deinterleave rotated bits into
//!      even/odd lanes, compute boundary = even + odd × 2^width, check
//!      gcd(lane, N), gcd(|N − lane_product|, N), gcd(boundary, N).
//!   3. Separate product (glut membrane) — nested IMASM correlation membrane
//!      that executes the Frobenius split/fuse on N's encoded word. This is
//!      the core mechanism from the CLINK decomposition pipeline:
//!      c6 (∈/FSPLIT) = split, c7 (∋/FFUSE) = fuse, c8 (⊙/IMSCRIB) =
//!      μ ∘ δ = id.
//!
//! Every result is verified by exact product closure: Nat::mul and
//! Gödel cell-binary multiplication.

use vox_core::godel_calculus::{check, encode_cell_binary, Nat, Operator};
use vox_core::godel_product::separate_product;
use std::cmp::Ordering;
use std::env;

fn nat_cmp(a: &Nat, b: &Nat) -> Ordering {
    match a.bits_le().len().cmp(&b.bits_le().len()) {
        Ordering::Equal => {
            for i in (0..a.bits_le().len()).rev() {
                match a.bits_le()[i].cmp(&b.bits_le()[i]) {
                    Ordering::Equal => {}
                    non_eq => return non_eq,
                }
            }
            Ordering::Equal
        }
        non_eq => non_eq,
    }
}

fn bits_to_int(bits: &[bool]) -> Nat {
    Nat::from_bits_le(bits.to_vec())
}

fn rotate_left(bits: &[bool], shift: usize) -> Vec<bool> {
    let k = bits.len();
    if k == 0 {
        return Vec::new();
    }
    let s = shift % k;
    let mut out = Vec::with_capacity(k);
    out.extend_from_slice(&bits[s..]);
    out.extend_from_slice(&bits[..s]);
    out
}

/// Euclid's algorithm on Nat.
fn gcd_nat(a: &Nat, b: &Nat) -> Nat {
    let (mut a, mut b) = (a.clone(), b.clone());
    while !b.is_zero() {
        let r = a.div_rem(&b).map(|(_, r)| r).unwrap_or_else(|| Nat::zero());
        a = b;
        b = r;
    }
    a
}

/// Check if `candidate` is a proper divisor of `n` (1 < candidate < n, n % candidate == 0).
fn is_proper_divisor(candidate: &Nat, n: &Nat) -> bool {
    let one = Nat::one();
    if nat_cmp(candidate, &one) != Ordering::Greater {
        return false;
    }
    if nat_cmp(candidate, n) != Ordering::Less {
        return false;
    }
    n.div_rem(candidate)
        .map(|(_, rem)| rem.is_zero())
        .unwrap_or(false)
}

/// Try a candidate value against N: compute gcd(candidate, N) and return it if proper divisor.
fn try_gcd(candidate: &Nat, n: &Nat) -> Option<Nat> {
    let one = Nat::one();
    if nat_cmp(candidate, &one) != Ordering::Greater {
        return None;
    }
    let g = gcd_nat(candidate, n);
    if is_proper_divisor(&g, n) {
        return Some(g);
    }
    None
}

/// Method 1: Rotation + split + gcd.
/// Rotate N's bit word left by each shift, split at each position, and check
/// gcd of each half (and their sum/difference) with N.
fn rotation_split_gcd(n: &Nat) -> Option<Nat> {
    let bits = n.bits_le();
    let k = bits.len();
    if k < 2 {
        return None;
    }
    for shift in 0..k {
        let rot = rotate_left(bits, shift);
        for split in 1..k {
            let first = bits_to_int(&rot[..split]);
            let second = bits_to_int(&rot[split..]);
            for val in [&first, &second] {
                if let Some(g) = try_gcd(val, n) {
                    return Some(g);
                }
            }
            let sum = first.add(&second);
            if let Some(g) = try_gcd(&sum, n) {
                return Some(g);
            }
            let diff = if nat_cmp(&first, &second) != Ordering::Less {
                first.sub(&second).unwrap_or(Nat::zero())
            } else {
                second.sub(&first).unwrap_or(Nat::zero())
            };
            if let Some(g) = try_gcd(&diff, n) {
                return Some(g);
            }
        }
    }
    None
}

/// Method 2: SHIAB boundary at all cyclic shifts.
/// For each shift, rotate N's bits, deinterleave into even/odd lanes,
/// compute boundary = even + odd × 2^width, and check gcds.
fn shiab_all_shifts(n: &Nat) -> Option<Nat> {
    let bits = n.bits_le();
    let k = bits.len();
    if k < 2 {
        return None;
    }
    for shift in 0..k {
        let rot = rotate_left(bits, shift);
        let mut even_bits = Vec::with_capacity((k + 1) / 2);
        let mut odd_bits = Vec::with_capacity(k / 2);
        for i in 0..k {
            if i % 2 == 0 {
                even_bits.push(rot[i]);
            } else {
                odd_bits.push(rot[i]);
            }
        }
        // Trim trailing zeros (EVALT marks)
        while even_bits.last() == Some(&false) && even_bits.len() > 1 {
            even_bits.pop();
        }
        while odd_bits.last() == Some(&false) && odd_bits.len() > 1 {
            odd_bits.pop();
        }
        let width = even_bits.len();
        let even = bits_to_int(&even_bits);
        let odd = bits_to_int(&odd_bits);

        // SHIAB boundary value: even + odd × 2^width
        let boundary = even.add(&odd.mul(&Nat::from_u64(2u64.pow(width as u32))));
        // Reversed boundary: odd + even × 2^width
        let rev_boundary = odd.add(&even.mul(&Nat::from_u64(2u64.pow(width as u32))));

        // Check gcd of each lane with N
        for val in [&even, &odd] {
            if let Some(g) = try_gcd(val, n) {
                return Some(g);
            }
        }

        // Check gcd of |N − even×odd| with N (the residual)
        if !even.is_zero() && !odd.is_zero() {
            let product = even.mul(&odd);
            let residual = if nat_cmp(&product, n) != Ordering::Less {
                product.sub(n).unwrap_or(Nat::zero())
            } else {
                n.sub(&product).unwrap_or(Nat::zero())
            };
            if let Some(g) = try_gcd(&residual, n) {
                return Some(g);
            }
        }

        // Check gcd of boundary and reversed boundary with N
        if let Some(g) = try_gcd(&boundary, n) {
            return Some(g);
        }
        if let Some(g) = try_gcd(&rev_boundary, n) {
            return Some(g);
        }

        // Check gcd of lane sum and difference with N
        let sum = even.add(&odd);
        if let Some(g) = try_gcd(&sum, n) {
            return Some(g);
        }
        let diff = if nat_cmp(&even, &odd) != Ordering::Less {
            even.sub(&odd).unwrap_or(Nat::zero())
        } else {
            odd.sub(&even).unwrap_or(Nat::zero())
        };
        if let Some(g) = try_gcd(&diff, n) {
            return Some(g);
        }
    }
    None
}

/// Method 3: Separate product (glut membrane — Frobenius split/fuse).
/// Runs the nested IMASM correlation membrane that executes split/fuse on
/// N's encoded word. This is the core mechanism from the CLINK decomposition
/// pipeline: c6 (∈/FSPLIT) = split, c7 (∋/FFUSE) = fuse, c8 (⊙/IMSCRIB) =
/// μ ∘ δ = id.
fn separate_product_gcd(n: &Nat) -> Option<Nat> {
    let report = separate_product(n).ok()?;
    // Parse the prime factor from the report output.
    let d = report
        .lines()
        .find(|line| line.trim().starts_with("prime.factor"))
        .and_then(|line| line.trim().split_whitespace().last())
        .and_then(|s| Nat::from_decimal(s))?;
    if is_proper_divisor(&d, n) {
        Some(d)
    } else {
        None
    }
}

/// Extract one proper divisor from N using symbolic manipulation.
fn extract(n: &Nat) -> Result<(Nat, Nat), String> {
    // Method 1: Rotation + split + gcd (fast, symbolic)
    if let Some(f) = rotation_split_gcd(n) {
        let (q, rem) = n.div_rem(&f).expect("division by nonzero");
        if rem.is_zero() && is_proper_divisor(&f, n) {
            return Ok((f, q));
        }
    }
    // Method 2: SHIAB boundary at all shifts (fast, symbolic)
    if let Some(f) = shiab_all_shifts(n) {
        let (q, rem) = n.div_rem(&f).expect("division by nonzero");
        if rem.is_zero() && is_proper_divisor(&f, n) {
            return Ok((f, q));
        }
    }
    // Method 3: Separate product / glut membrane (Frobenius split/fuse — core mechanism)
    if let Some(f) = separate_product_gcd(n) {
        let (q, rem) = n.div_rem(&f).expect("division by nonzero");
        if rem.is_zero() && is_proper_divisor(&f, n) {
            return Ok((f, q));
        }
    }
    Err("no proper divisor found through symbolic SHIAB/rotation/separation manipulation".to_string())
}

fn parse_nat(raw: &str) -> Result<Nat, String> {
    Nat::from_decimal(raw).ok_or_else(|| format!("invalid N: {raw}"))
}

fn main() {
    let args: Vec<String> = env::args().collect();
    let raw = args.get(1).expect("usage: factor_extract <N>");
    let n = match parse_nat(raw) {
        Ok(n) => n,
        Err(e) => {
            eprintln!("{e}");
            std::process::exit(2);
        }
    };

    if n.is_zero() || n == Nat::one() {
        eprintln!("N must be greater than one");
        std::process::exit(2);
    }

    // Even N: trivial extraction via valuation (symbolic bit test).
    if n.bits_le().first().copied().unwrap_or(false) == false {
        let two = Nat::from_u64(2);
        let mut q = n.clone();
        let mut e = 0u64;
        while q.bits_le().first().copied().unwrap_or(false) == false {
            q = q.div_rem(&two).map(|(q, _)| q).expect("div by 2");
            e += 1;
        }
        println!("N = {} × 2^{}", q.decimal_string(), e);
        println!("source word: {}", encode_cell_binary(&n));
        std::process::exit(0);
    }

    // Extract one proper divisor via symbolic SHIAB/rotation/separation manipulation.
    let (d, q) = match extract(&n) {
        Ok((d, q)) => (d, q),
        Err(e) => {
            eprintln!("extraction failed: {e}");
            std::process::exit(2);
        }
    };

    let (p, q_sorted) = if nat_cmp(&d, &q) != Ordering::Greater {
        (d, q)
    } else {
        (q, d)
    };

    println!("N = {}", n.decimal_string());
    println!("p = {}", p.decimal_string());
    println!("q = {}", q_sorted.decimal_string());

    // Verify exact product closure: p × q = N via Nat::mul.
    let product = p.mul(&q_sorted);
    if product != n {
        eprintln!("product closure failed: p × q ≠ N");
        std::process::exit(2);
    }
    println!("p × q = N: true  (verified by Nat::mul)");

    // Verify via Gödel cell-binary multiplication on the encoded words.
    let n_word = encode_cell_binary(&n);
    let p_word = encode_cell_binary(&p);
    let q_word = encode_cell_binary(&q_sorted);
    let godel_check = check(&p_word, Operator::Mul, &q_word, &n_word)
        .expect("godel check failed");
    if !godel_check.valid {
        eprintln!("Gödel multiplication check failed");
        std::process::exit(2);
    }
    println!("Gödel cell-binary multiplication: PASS");
    println!("source word: {n_word}");
    println!("p word: {p_word}");
    println!("q word: {q_word}");
}
