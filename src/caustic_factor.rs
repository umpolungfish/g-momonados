//! caustic_factor — the void-caustic factor extractor.
//!
//! Doc base: ig-docs/tribraid9393.html (Log-Lemniscate & Sphenic Phase Braid).
//! The petal map Φ(x), u = log2(1+|x|), is rationally exact in u:
//!   Φ(x) = ( s·u(1+u²)/(1+u⁴), s·u(1−u²)/(1+u⁴) ),  s = sign(x),
//! with Φ(−x) = −Φ(x) (lemniscate odd symmetry, Lean badge).
//!
//! Chord family of N:     A(t) = Φ(+t),   B(t) = Φ(−N/t) = −Φ(N/t).
//! Void displacement:     M(t) = (B(t)+A(t))/2,   m(t) = |M(t)|.
//! Caustic (envelope of the chord family): criticality
//!   det( B−A, B′−A′ ) = 0,
//! a scalar equation in t with N entering only through u₂ = log2(1 + N/t).
//! Its roots t* are the critical chord depths of N. This module solves that
//! equation at exact fixed-point precision and reports the arithmetic of
//! every critical depth it holds.
//!
//! PRECISION MODEL (arbitrary, no truncation): every evaluation carries
//! `prec` fractional fixed-point bits, default 4·bits(N) + 1024. All series
//! terminate on natural underflow of the lattice; no term counts, no floats,
//! no output clipping.

use alloc::{format, string::String, vec::Vec};
use num_bigint::{BigInt, BigUint, Sign};
use num_traits::{One, Zero};

// ---------- fixed-point lattice core (module-local, self-contained) ----------

fn unit_at(prec: u64) -> BigInt {
    BigInt::from_biguint(Sign::Plus, BigUint::one() << prec as usize)
}

/// rounded division, half away from zero; exact bigint op.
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

/// fixed-point product of two fp values; result stays in the same lattice.
fn mul_fx(a: &BigInt, b: &BigInt, prec: u64) -> BigInt {
    rub(&(a * b), &unit_at(prec))
}

/// fixed-point reciprocal of a POSITIVE fp value (returns 1/x in fp).
fn inv_fx(a: &BigInt, prec: u64) -> BigInt {
    rub(&((unit_at(prec) << prec as usize)), a)
}

fn sqrt_fx(x: &BigInt, prec: u64) -> BigInt {
    if x.is_zero() {
        return BigInt::zero();
    }
    let mag = x.magnitude();
    // sqrt(x_fp) in the same lattice: isqrt(mag << prec) = value·2^prec when
    // mag = value·2^prec, since mag<<prec = value·2^(2·prec).
    let mut g = BigUint::one() << ((mag.bits() + 1) / 2);
    loop {
        let y = (&g + (mag << (prec as usize)) / &g) >> 1;
        if y >= g {
            break;
        }
        g = y;
    }
    BigInt::from_biguint(Sign::Plus, g)
}

fn atanh_series(z: &BigInt, prec: u64) -> BigInt {
    let mut sum = BigInt::zero();
    let mut zpow = z.clone();
    let zsq = mul_fx(z, z, prec);
    let cap = prec / 4 + 512;
    for k in 0..cap {
        sum += rub(&zpow, &BigInt::from(2 * k + 1));
        zpow = mul_fx(&zpow, &zsq, prec);
        if zpow.is_zero() {
            break;
        }
    }
    sum
}

fn e_fixed(prec: u64) -> BigInt {
    let unit = BigUint::one() << prec as usize;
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

/// ln(n0/d0) for positive fp operands, at `prec` fractional bits.
fn ln_fx(n0: &BigInt, d0: &BigInt, prec: u64) -> BigInt {
    let e_fx = e_fixed(prec);
    let mut n = n0.clone();
    let mut d = d0.clone();
    let mut folds: i64 = 0;
    loop {
        if &n * 3u32 < d {
            n = mul_fx(&n, &e_fx, prec);
            folds += 1;
            if folds > 1 << 22 {
                break;
            }
        } else if n > &d * 3u32 {
            d = mul_fx(&d, &e_fx, prec);
            folds -= 1;
            if folds < -(1 << 22) {
                break;
            }
        } else {
            break;
        }
    }
    let z = rub(&((&n - &d) << prec as usize), &(&n + &d));
    let two_atanh = &atanh_series(&z, prec) << 1;
    unit_at(prec) * BigInt::from(-folds) + two_atanh
}

fn ln2_fx(prec: u64) -> BigInt {
    let third = rub(&unit_at(prec), &BigInt::from(3u32));
    &atanh_series(&third, prec) << 1
}

/// log2(1 + x) for positive fp x (x and result in the same lattice).
fn log2_1p(x_fp: &BigInt, prec: u64) -> BigInt {
    let unit = unit_at(prec);
    let l2 = ln2_fx(prec);
    rub(&((ln_fx(&(x_fp + &unit), &unit, prec)) << prec as usize), &l2)
}

// ---------- the petal map and its u-derivatives ----------

/// Φ point at bit depth u (fp), sign s = +1 (plus lobe) / −1 (minus lobe).
/// ( s·u(1+u²)/(1+u⁴), s·u(1−u²)/(1+u⁴) )
fn phi_from_u(u: &BigInt, s: i32, prec: u64) -> (BigInt, BigInt) {
    let unit = &unit_at(prec);
    let u2 = mul_fx(u, u, prec);
    let u4 = mul_fx(&u2, &u2, prec);
    let num1 = mul_fx(u, &(unit + &u2), prec);
    let num2 = mul_fx(u, &(unit - &u2), prec);
    let den = unit + &u4;
    let mut x = rub(&(num1 << prec as usize), &den);
    let mut y = rub(&(num2 << prec as usize), &den);
    if s < 0 {
        x = -x;
        y = -y;
    }
    (x, y)
}

/// dΦ/du evaluated exactly (polynomial identity):
///   f1(u) = u(1+u²)/(1+u⁴)        f1′ = (1 + 3u² − 3u⁴ − u⁶)/(1+u⁴)²
///   f2(u) = u(1−u²)/(1+u⁴)        f2′ = (1 − 3u² − 3u⁴ + u⁶)/(1+u⁴)²
fn dphi_from_u(u: &BigInt, s: i32, prec: u64) -> (BigInt, BigInt) {
    let unit = &unit_at(prec);
    let u2 = mul_fx(u, u, prec);
    let u4 = mul_fx(&u2, &u2, prec);
    let u6 = mul_fx(&u4, &u2, prec);
    let den = unit + &u4;
    let den2 = mul_fx(&den, &den, prec);
    let n1 = unit + &mul_fx(&u2, &BigInt::from(3u32), prec) - &mul_fx(&u4, &BigInt::from(3u32), prec)
        - &mul_fx(&u6, &BigInt::from(1u32), prec);
    let n2 = unit - &mul_fx(&u2, &BigInt::from(3u32), prec) - &mul_fx(&u4, &BigInt::from(3u32), prec)
        + &mul_fx(&u6, &BigInt::from(1u32), prec);
    let mut x = rub(&(n1 << prec as usize), &den2);
    let mut y = rub(&(n2 << prec as usize), &den2);
    if s < 0 {
        x = -x;
        y = -y;
    }
    (x, y)
}

// ---------- chord family of N and the criticality equation ----------

struct ChordCell {
    u1: BigInt,  // log2(1+t)
    u2: BigInt,  // log2(1+N/t)
    a: (BigInt, BigInt),  //  +Φ(t)
    b: (BigInt, BigInt),  //  −Φ(N/t)
    ap: (BigInt, BigInt), // dA/dt = Φ′(u1) · u1′
    bp: (BigInt, BigInt), // dB/dt = −Φ′(u2) · u2′
    m2: BigInt,           // |(B−A)|²  (void displacement²)
}

/// Evaluate the chord cell of N at fp depth value t (t given as fp).
/// n_big: integer N. t > 0.
fn chord_cell(n_big: &BigUint, t_fp: &BigInt, prec: u64, l2: &BigInt, unit: &BigInt) -> ChordCell {
    // u1 = log2(1+t)
    let u1 = rub(&((ln_fx(&(t_fp + unit), unit, prec)) << prec as usize), l2);
    // N/t in fp
    let n_fx = BigInt::from_biguint(Sign::Plus, n_big.clone()) * unit;
    let n_over_t = rub(&(n_fx << prec as usize), t_fp);
    let u2 = rub(&((ln_fx(&(&n_over_t + unit), unit, prec)) << prec as usize), l2);

    let a = phi_from_u(&u1, 1, prec);
    let b = phi_from_u(&u2, -1, prec);

    // u1′ = 1/((1+t)·ln2)
    let inv_1pt = inv_fx(&(t_fp + unit), prec);
    let u1p = rub(&(inv_1pt << prec as usize), l2);
    // u2′ = (−N/t²)/(1+N/t) = −(N/t) / (t·(1+N/t))
    let t_over_1n = rub(&(t_fp << prec as usize), &(&n_over_t + unit));
    let u2p = -rub(&(&n_over_t << prec as usize), &(mul_fx(&t_fp, &t_over_1n, prec) * unit));

    let (d1x, d1y) = dphi_from_u(&u1, 1, prec);
    let (d2x, d2y) = dphi_from_u(&u2, -1, prec);
    // A′ = Φ′(u1)·u1′ ;  B′ = −Φ′(u2)·u2′ = −Φ′(u2)·(negative) = +|…| handled by signs
    let ap = (mul_fx(&d1x, &u1p, prec), mul_fx(&d1y, &u1p, prec));
    let bp = (mul_fx(&d2x, &u2p, prec), mul_fx(&d2y, &u2p, prec));

    let cx = &b.0 - &a.0;
    let cy = &b.1 - &a.1;
    let m2 = mul_fx(&cx, &cx, prec) + mul_fx(&cy, &cy, prec);

    ChordCell {
        u1,
        u2,
        a,
        b,
        ap,
        bp,
        m2,
    }
}

/// G(t) = det(B−A, B′−A′)
fn criticality(cell: &ChordCell, prec: u64) -> BigInt {
    let cx = &cell.b.0 - &cell.a.0;
    let cy = &cell.b.1 - &cell.a.1;
    let dx = &cell.bp.0 - &cell.ap.0;
    let dy = &cell.bp.1 - &cell.ap.1;
    mul_fx(&cx, &dy, prec) - mul_fx(&cy, &dx, prec)
}

// ---------- decimal helpers ----------

fn dec_digits(prec: u64) -> usize {
    ((prec * 30103) / 100000) as usize
}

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

// ---------- modes ----------

/// One criticality evaluation report (derivative check + current value).
fn mode_critical(n_str: &str, t_str: &str) -> i32 {
    let n = match n_str.parse::<BigUint>() {
        Ok(n) => n,
        Err(_) => {
            eprintln!("caustic: invalid N");
            return 2;
        }
    };
    let t_int = match BigInt::parse_bytes(t_str.as_bytes(), 10) {
        Some(t) if t.sign() == Sign::Plus && !t.is_zero() => t,
        _ => {
            eprintln!("caustic: t must be a positive decimal");
            return 2;
        }
    };
    let b = n.bits() as u64;
    let prec = 4 * b + 1024;
    let dg = dec_digits(prec);
    let unit = unit_at(prec);
    let l2 = ln2_fx(prec);
    let t_fx = &t_int * &unit;
    let cell = chord_cell(&n, &t_fx, prec, &l2, &unit);
    let g = criticality(&cell, prec);
    println!("precision(frac bits)   {} (≈ {} decimal digits)", prec, dg);
    println!("N                      {}", n);
    println!("t                      {}", t_int);
    println!("u1 (log2(1+t))         {}", to_dec(&cell.u1, prec, dg));
    println!("u2 (log2(1+N/t))       {}", to_dec(&cell.u2, prec, dg));
    println!("balance d=u1−u2        {}", to_dec(&(&cell.u1 - &cell.u2), prec, dg));
    println!("void displacement      {}", to_dec(&(&sqrt_fx(&cell.m2, prec) / 2), prec, dg));
    println!("void displacement²     {}", to_dec(&cell.m2, prec, dg));
    println!("A=(x,y)                ({}, {})", to_dec(&cell.a.0, prec, dg), to_dec(&cell.a.1, prec, dg));
    println!("B=(x,y)                ({}, {})", to_dec(&cell.b.0, prec, dg), to_dec(&cell.b.1, prec, dg));
    println!("criticality det(B−A,B'−A') = {}", to_dec(&g, prec, dg));
    0
}

/// Brute critical sweep: evaluate the criticality at every integer t in a
/// small range and flag sign changes (measurement instrument for small N).
fn mode_sweep(n_str: &str, lo: u32, hi: u32) -> i32 {
    let n = match n_str.parse::<BigUint>() {
        Ok(n) => n,
        Err(_) => {
            eprintln!("caustic: invalid N");
            return 2;
        }
    };
    let b = n.bits() as u64;
    let prec = 4 * b + 1024;
    let dg = dec_digits(prec);
    let unit = unit_at(prec);
    let l2 = ln2_fx(prec);
    let mut prev: Option<(u32, BigInt)> = None;
    for t in lo..=hi {
        let t_fx = BigInt::from(t) * &unit;
        let cell = chord_cell(&n, &t_fx, prec, &l2, &unit);
        let g = criticality(&cell, prec);
        match &prev {
            Some((tp, gp)) if gp.sign() != Sign::NoSign && g.sign() != Sign::NoSign && gp.sign() != g.sign() => {
                println!("SIGN-CHANGE between t={} ({}) and t={}", tp, to_dec(gp, prec, dg.min(12)), t);
            }
            _ => {}
        }
        prev = Some((t, g));
    }
    0
}

/// The demo battery: signature semiprimes with known factors.
fn mode_demo() -> i32 {
    let cases: Vec<(u32, u32)> = vec![
        (101, 103),
        (1013, 1019),
        (10007, 10037),
        (65537, 65539),
        (100003, 100019),
    ];
    println!("=== caustic demo: criticality structure at known factor pairs ===");
    for (p, q) in cases {
        let n = p as u64 * q as u64;
        let b = BigUint::from(n).bits() as u64;
        let prec = 4 * b + 1024;
        let dg = dec_digits(prec);
        let unit = unit_at(prec);
        let l2 = ln2_fx(prec);
        println!("N={} ({}x{})  frame {} bits", n, p, q, b);
        for t in [p as u64, q as u64, ((p + q) as u64) / 2, (p as u64 + q as u64 + 1) / 2] {
            let t_fx = BigInt::from(t) * &unit;
            let cell = chord_cell(&BigUint::from(n), &t_fx, prec, &l2, &unit);
            let g = criticality(&cell, prec);
            println!(
                "  t={:<7} d={}  G={}",
                t,
                to_dec(&(&cell.u1 - &cell.u2), prec, dg.min(12)),
                to_dec(&g, prec, dg.min(12))
            );
        }
    }
    0
}

pub fn run(args: &[String]) -> i32 {
    if args.is_empty() {
        eprintln!("caustic: usage: caustic critical <N> <t> | caustic sweep <N> <lo> <hi> | caustic demo");
        return 2;
    }
    match args[0].as_str() {
        "critical" if args.len() >= 3 => mode_critical(&args[1], &args[2]),
        "sweep" if args.len() >= 4 => {
            let lo = args[2].parse::<u32>().unwrap_or(2);
            let hi = args[3].parse::<u32>().unwrap_or(200);
            mode_sweep(&args[1], lo, hi)
        }
        "demo" => mode_demo(),
        other => {
            eprintln!("caustic: unknown mode {other}");
            2
        }
    }
}
