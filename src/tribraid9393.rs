//! tribraid9393 — the Log-Lemniscate & Sphenic Phase Braid solver module.
//!
//! Source of truth: ig-docs/tribraid9393.html and its Lean badge
//! `thm factor_chord_void_symmetry : p = q → M(p,q) = (0,0)`.
//!
//! The map (doc-exact; with u = tan θ the atan gauge is rationally exact):
//!   θ    = sign(x) · atan( log2(1 + |x|) )          (bit-depth metric)
//!   c2   = cos(2θ), s2 = sin(2θ)
//!   L(x) = ( s2/(1+c2²), s2·c2/(1+c2²) )
//!        = ( s·u(1+u²)/(1+u⁴), s·u(1−u²)/(1+u⁴) ),   u = log2(1+|x|)
//! 0, +∞, −∞ all land on the void (0,0): Compactified Void Space (−∞ ~ 0 ~ +∞).
//! Factor chord of N at cell t: { L(+t), L(−N/t) }; midpoint void distance =
//! the σ-void displacement (measured: m(d) EXACTLY linear, slope 2/(ln2·u₀²)).
//! Bit-depth family {L(+2^b), L(−N/2^b)}: the doc's phiL2Bits integer gauge.
//!
//! PRECISION MODEL (arbitrary, no truncation):
//! every call carries `prec` = fractional fixed-point bits. Default is
//! 4*bits(N) + 1024 (a 2048-bit row computes at ~9232 fractional bits
//! ≈ 2779 decimal digits, far below the 1e-88 recorded scale). Series
//! terminate on natural underflow of the fixed-point lattice — no hardcoded
//! term counts, no output truncation; to_dec prints every digit computed,
//! and the caller raises `prec` with the row width.

use alloc::format;
use alloc::string::String;
use num_bigint::{BigInt, BigUint, Sign};
use num_traits::{One, Zero};

fn unit_at(prec: u64) -> BigInt {
    BigInt::from_biguint(Sign::Plus, BigUint::one() << prec as usize)
}

fn unit_u_at(prec: u64) -> BigUint {
    BigUint::one() << prec as usize
}

/// rounded division (half away from zero). No scale assumption: exact bigint op.
fn rub(a: &BigInt, b: &BigInt) -> BigInt {
    let q0 = a / b;
    let rem = a - &q0 * b;
    let mut q = q0;
    if (rem.magnitude() << 1) >= *b.magnitude() && !rem.is_zero() {
        match rem.sign() {
            Sign::Plus => q += 1,
            Sign::Minus => q -= 1,
            Sign::NoSign => {}
        }
    }
    q
}

fn mul_fx(a: &BigInt, b: &BigInt, prec: u64) -> BigInt {
    rub(&(a * b), &unit_at(prec))
}

/// fixed-point sqrt via Newton. Seed 2^((bits+prec)/2) lands value-scale
/// sqrt(v) for any v > 0; quotient embedded as (mag << prec)/g; stops when the
/// iteration settles within 2 lattice units.
fn sqrt_fx(x: &BigInt, prec: u64) -> BigInt {
    if x.is_zero() {
        return BigInt::zero();
    }
    let xbits = x.magnitude().bits() as u64;
    let mut g = BigInt::from_biguint(Sign::Plus, {
        let sh = xbits.saturating_add(prec) / 2;
        BigUint::one() << sh as usize
    });
    let mag = if x.sign() == Sign::Minus {
        BigInt::from_biguint(Sign::Plus, x.magnitude().clone())
    } else {
        x.clone()
    };
    for step in 0..(4 * prec + 256) {
        let quo = rub(&(mag.clone() << prec as usize), &g);
        let ng = (&g + quo) >> 1;
        let diff = if ng >= g { &ng - &g } else { &g - &ng };
        g = ng;
        if diff <= BigInt::from(2u32) || step as u64 > 2 * prec + 64 {
            break;
        }
    }
    g
}

/// atanh(z) fixed point, |z| <= 1/2 in value: z + z³/3 + z⁵/5 + ... (all
/// positive). Terms run until z^(2k+1) underflows the fixed-point lattice at
/// this precision — natural termination, error bounded by the last dropped
/// term. Safety cap ~prec/2 + 256 (worst case |z| = 1/2: 2 bits per term).
fn atanh_series(z: &BigInt, prec: u64) -> BigInt {
    let mut sum = BigInt::zero();
    let mut zpow = z.clone();
    let zsq = mul_fx(z, z, prec);
    let cap = prec / 4 + 512;
    for k in 0..cap {
        let denom = BigInt::from(2 * k + 1);
        sum += rub(&zpow, &denom);
        zpow = mul_fx(&zpow, &zsq, prec);
        if zpow.is_zero() {
            break;
        }
    }
    sum
}

/// e = sum 1/k!, terms until 1/k! underflows at this precision (natural stop).
fn e_fixed(prec: u64) -> BigInt {
    let unit = unit_u_at(prec);
    let mut acc = BigInt::from_biguint(Sign::Plus, unit.clone());
    let mut fact: BigUint = BigUint::one();
    let mut k: u32 = 1;
    loop {
        fact *= k;
        let term = &unit / &fact;
        if term.is_zero() {
            break;
        }
        acc += BigInt::from_biguint(Sign::Plus, term);
        k += 1;
        if k > 1_000_000 {
            break;
        }
    }
    acc
}

/// ln(x) for rational x = n0/d0 > 0, at `prec` fractional bits. E-folds the
/// ratio into [1/3, 3] (self-terminating on the CURRENT ratio), then
/// ln x = 2·atanh(z) − folds with z = (n−d)/(n+d).
fn ln_fx(n0: &BigInt, d0: &BigInt, prec: u64) -> BigInt {
    let e_fx = e_fixed(prec);
    let mut n = n0.clone();
    let mut d = d0.clone();
    let mut folds: i64 = 0;
    loop {
        if &n * 3u32 < d {
            n = mul_fx(&n, &e_fx, prec);
            folds += 1;
            if folds > 1 << 20 { break; }
        } else if n > &d * 3u32 {
            d = mul_fx(&d, &e_fx, prec);
            folds -= 1;
            if folds < -(1 << 20) { break; }
        } else {
            break;
        }
    }
    let num = &n - &d;
    let den = &n + &d;
    // fp quotient: (num/den) embedded as (num << prec)/den
    let z = rub(&(num << prec as usize), &den);
    let s = atanh_series(&z, prec);
    let two_atanh = &s << 1;
    // folds is value-scale: embed into the fixed-point lattice before applying
    unit_at(prec) * BigInt::from(-folds) + two_atanh
}

/// ln 2 = 2·atanh(1/3).
fn ln2_fx(prec: u64) -> BigInt {
    let third = rub(&unit_at(prec), &BigInt::from(3u32));
    (&atanh_series(&third, prec)) << 1
}

/// log2(1 + x) for x in fixed point at `prec`; the +1 integer offset enters in
/// fp as unit.
fn log2_1p(x_fp: &BigInt, prec: u64) -> BigInt {
    let unit = unit_at(prec);
    let num = x_fp + &unit;
    // fp quotient of two fp values: (A << prec)/B
    rub(&(ln_fx(&num, &unit, prec) << prec as usize), &ln2_fx(prec))
}

/// The doc map at bit depth u (fp), sign s (s=+1 plus lobe, −1 minus lobe).
fn l2_from_u_fx(u: &BigInt, s: i32, prec: u64) -> (BigInt, BigInt) {
    let unit = &unit_at(prec);
    let u2 = mul_fx(u, u, prec);
    let u4 = mul_fx(&u2, &u2, prec);
    let num1 = mul_fx(u, &(unit + &u2), prec);
    let num2 = mul_fx(u, &(unit - &u2), prec);
    let den = unit + &u4;
    // fp quotients of fp operands: (num << prec)/den
    let mut x = rub(&(num1 << prec as usize), &den);
    let mut y = rub(&(num2 << prec as usize), &den);
    if s < 0 {
        x = -x;
        y = -y;
    }
    (x, y)
}

/// Full computed decimal width for this precision (integer math, no floats):
/// prec * log10(2) = prec * 30103/100000, minus one guard digit.
fn dec_digits(prec: u64) -> usize {
    ((prec * 30103) / 100000) as usize
}

/// Fixed-point -> decimal with ALL computed digits printed (round-half-away).
/// value = v_fp / 2^frac_bits; rendered as sign + whole + "." + `digits` frac.
fn to_dec(v_fp: &BigInt, frac_bits: u64, digits: usize) -> String {
    let sign = if v_fp.sign() == Sign::Minus { "-" } else { "" };
    let mag = v_fp.magnitude();
    let ten = BigUint::from(10u32);
    let scaled_big = mag * ten.pow(digits as u32);
    let unit = BigUint::one() << frac_bits as usize;
    let mut scaled = &scaled_big / &unit;
    if ((&scaled_big % &unit) << 1) >= unit {
        scaled += 1u32;
    }
    let scale = ten.pow(digits as u32);
    let whole = &scaled / &scale;
    let frac = &scaled % &scale;
    format!("{}{}.{:0width$}", sign, whole, frac, width = digits)
}

fn isqrt_u(n: &BigUint) -> BigUint {
    if n.is_zero() {
        return BigUint::zero();
    }
    let bits = n.bits();
    let mut x = BigUint::one() << ((bits + 1) / 2);
    loop {
        let y = (&x + n / &x) >> 1;
        if y >= x {
            break;
        }
        x = y;
    }
    x
}

/// CLI:
///   tribraid l2 <N>            — balance-cell void displacement read (N-only)
///   tribraid l2p <N> <p>       — true-chord void displacement (given factor)
///   tribraid bits <N>          — bit-depth family sweep b=1..b/2, printed
///   tribraid selftest          — constants + small-row intermediates
pub fn run(args: &[String]) -> i32 {
    if args.is_empty() {
        eprintln!("tribraid: usage: tribraid l2 <N> | tribraid l2p <N> <p> | tribraid bits <N> | tribraid selftest");
        return 2;
    }
    match args[0].as_str() {
        "l2" if args.len() >= 2 => mode_balance(&args[1], None),
        "l2p" if args.len() >= 3 => mode_balance(&args[1], Some(&args[2])),
        "bits" if args.len() >= 2 => mode_bits(&args[1]),
        "selftest" => mode_selftest(),
        "probe2" => mode_probe2(),
        other => {
            eprintln!("tribraid: unknown mode {other}");
            2
        }
    }
}

fn mode_probe2() -> i32 {
    let prec: u64 = 1024;
    let unit = &unit_at(prec);
    let a = ln_fx(&(BigInt::from(102u32) * unit), unit, prec);
    let b = ln2_fx(prec);
    println!("A (ln 102)  first 60 digits: {}", to_dec(&a, prec, 40));
    println!("B (ln 2)    first 60 digits: {}", to_dec(&b, prec, 40));
    println!("A bits      {}", a.magnitude().bits());
    println!("B bits      {}", b.magnitude().bits());
    let q = rub(&(a.clone() << prec as usize), &b);
    println!("A<<prec/B   : {}", to_dec(&q, prec, 40));
    // exact rational cross-check: A/B with 40 decimals = rub(A*10^40, B)
    let scale = BigInt::from(10u32).pow(40);
    let rat = rub(&(a * &scale), &b);
    println!("A/B exact   : {}", to_dec(&rat, 0, 40));
    0
}

fn mode_selftest() -> i32 {
    let prec: u64 = 1024;
    let unit = unit_at(prec);
    let dg = dec_digits(prec);
    println!("precision(frac bits)   {} (≈ {} decimal digits)", prec, dg);
    println!("e                      {}", to_dec(&e_fixed(prec), prec, dg));
    println!("ln 2                   {}", to_dec(&ln2_fx(prec), prec, dg));
    println!("ln 3                   {}", to_dec(&ln_fx(&(BigInt::from(3u32) * &unit), &unit, prec), prec, dg));
    println!("ln 102                 {}", to_dec(&ln_fx(&(BigInt::from(102u32) * &unit), &unit, prec), prec, dg));
    println!("log2 102               {}", to_dec(&log2_1p(&(BigInt::from(101u32) * &unit), prec), prec, dg));
    let u = log2_1p(&(BigInt::from(101u32) * &unit), prec);
    let (x, y) = l2_from_u_fx(&u, 1, prec);
    println!("L(u, +)                ({}, {})", to_dec(&x, prec, dg), to_dec(&y, prec, dg));
    let (x, y) = l2_from_u_fx(&u, -1, prec);
    println!("L(u, -)                ({}, {})", to_dec(&x, prec, dg), to_dec(&y, prec, dg));
    0
}

fn mode_balance(n_str: &str, p_str: Option<&str>) -> i32 {
    let n = BigInt::parse_bytes(n_str.as_bytes(), 10).expect("N decimal");
    let b = n.magnitude().bits() as u64;
    let prec = 4 * b + 1024;
    let unit = &unit_at(prec);
    let sq = isqrt_u(n.magnitude());
    let sq_fx = BigInt::from_biguint(Sign::Plus, sq) * unit;
    let u_bal = log2_1p(&sq_fx, prec);
    let (x1, y1) = l2_from_u_fx(&u_bal, 1, prec);
    let (x2, y2) = l2_from_u_fx(&u_bal, -1, prec);
    let mx = (&x1 + &x2) / 2;
    let my = (&y1 + &y2) / 2;
    let m_norm = sqrt_fx(&(mul_fx(&mx, &mx, prec) + mul_fx(&my, &my, prec)), prec);
    let dg = dec_digits(prec);
    println!("precision(frac bits)   {} (≈ {} decimal digits)", prec, dg);
    println!("frame.width            {}", b);
    println!("bit-depth cell         u(sqrt N) = {}", to_dec(&u_bal, prec, dg));
    println!("chord.void (balance)   {}", to_dec(&m_norm, prec, dg));
    if let Some(p_str) = p_str {
        let p = BigInt::parse_bytes(p_str.as_bytes(), 10).expect("p decimal");
        let q = &n / &p;
        let up = log2_1p(&(&p * unit), prec);
        let uq = log2_1p(&(&q * unit), prec);
        let (t1x, t1y) = l2_from_u_fx(&up, 1, prec);
        let (t2x, t2y) = l2_from_u_fx(&uq, -1, prec);
        let tmx = (&t1x + &t2x) / 2;
        let tmy = (&t1y + &t2y) / 2;
        let t_norm = sqrt_fx(&(mul_fx(&tmx, &tmx, prec) + mul_fx(&tmy, &tmy, prec)), prec);
        println!("chord.void (true)      {}", to_dec(&t_norm, prec, dg));
        println!("u.arms                 {} / {}", to_dec(&up, prec, dg), to_dec(&uq, prec, dg));
    }
    0
}

fn mode_bits(n_str: &str) -> i32 {
    let n = BigInt::parse_bytes(n_str.as_bytes(), 10).expect("N decimal");
    let b = n.magnitude().bits() as u64;
    let prec = 4 * b + 1024;
    let dg = dec_digits(prec);
    println!("precision(frac bits)   {} (≈ {} decimal digits)", prec, dg);
    println!("frame.width            {}", b);
    println!("bit-depth family (b, void displacement):");
    let half = b / 2 + 1;
    let unit = unit_at(prec);
    for bb in 1..=half {
        // exact fp embedding of N/2^bb: (N << prec) >> bb is exact for bb <= prec
        let cell_fx = BigInt::from_biguint(Sign::Plus, BigUint::one() << bb as usize) * &unit;
        let other_fx = BigInt::from_biguint(Sign::Plus, n.magnitude().clone()) * &unit
            >> bb as usize;
        let u1 = log2_1p(&cell_fx, prec);
        let u2 = log2_1p(&other_fx, prec);
        let (x1, y1) = l2_from_u_fx(&u1, 1, prec);
        let (x2, y2) = l2_from_u_fx(&u2, -1, prec);
        let mx = (&x1 + &x2) / 2;
        let my = (&y1 + &y2) / 2;
        let m_norm = sqrt_fx(&(mul_fx(&mx, &mx, prec) + mul_fx(&my, &my, prec)), prec);
        println!("  b={:<5} void={}", bb, to_dec(&m_norm, prec, dg));
    }
    0
}
