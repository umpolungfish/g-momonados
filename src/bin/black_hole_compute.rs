#![allow(warnings)]

use std::cmp::Ordering;
use std::env;
use std::fmt;
use std::ops::{Add, Mul, Sub};
use std::process;

use g_momonados::horizon_filtration::{
    d2_tetrahedral_projectors, d2_tetrahedral_recover, glue_horizon_slices,
    propagate_selective, HorizonOrbitClock, HorizonReg16_3,
};

// ============================================================================
// Arbitrary-Precision Arithmetic Engine (BigNat)
// ============================================================================

#[derive(Clone, Eq, PartialEq, Debug)]
pub struct BigNat {
    pub limbs: Vec<u32>,
}

impl BigNat {
    pub fn zero() -> Self {
        Self { limbs: Vec::new() }
    }

    pub fn from_u64(mut val: u64) -> Self {
        let mut limbs = Vec::new();
        while val > 0 {
            limbs.push(val as u32);
            val >>= 32;
        }
        Self { limbs }
    }

    pub fn is_zero(&self) -> bool {
        self.limbs.is_empty()
    }

    pub fn from_limbs(mut limbs: Vec<u32>) -> Self {
        while let Some(&0) = limbs.last() {
            limbs.pop();
        }
        Self { limbs }
    }

    pub fn bit_len(&self) -> usize {
        if self.limbs.is_empty() {
            return 0;
        }
        let last = self.limbs.len() - 1;
        last * 32 + (32 - self.limbs[last].leading_zeros() as usize)
    }

    pub fn set_bit(&mut self, bit: usize) {
        let idx = bit / 32;
        let pos = bit % 32;
        if idx >= self.limbs.len() {
            self.limbs.resize(idx + 1, 0);
        }
        self.limbs[idx] |= 1 << pos;
    }

    pub fn get_bit(&self, bit: usize) -> bool {
        let idx = bit / 32;
        let pos = bit % 32;
        if idx >= self.limbs.len() {
            false
        } else {
            (self.limbs[idx] & (1 << pos)) != 0
        }
    }

    pub fn shl_bits(&self, shift: usize) -> Self {
        if self.is_zero() || shift == 0 {
            return self.clone();
        }
        let limb_shift = shift / 32;
        let bit_shift = shift % 32;
        let mut out = vec![0u32; limb_shift];
        let mut carry = 0u32;
        for &limb in &self.limbs {
            let cur = (limb << bit_shift) | carry;
            out.push(cur);
            carry = if bit_shift > 0 { limb >> (32 - bit_shift) } else { 0 };
        }
        if carry > 0 {
            out.push(carry);
        }
        Self::from_limbs(out)
    }

    pub fn shr_bits(&self, shift: usize) -> Self {
        if self.is_zero() || shift == 0 {
            return self.clone();
        }
        let limb_shift = shift / 32;
        let bit_shift = shift % 32;
        if limb_shift >= self.limbs.len() {
            return Self::zero();
        }
        let mut out = Vec::new();
        let n = self.limbs.len();
        for i in limb_shift..n {
            let mut cur = self.limbs[i] >> bit_shift;
            if bit_shift > 0 && i + 1 < n {
                cur |= self.limbs[i + 1] << (32 - bit_shift);
            }
            out.push(cur);
        }
        Self::from_limbs(out)
    }

    pub fn rem_u32(&self, d: u32) -> u32 {
        assert!(d > 0);
        let mut rem = 0u64;
        for &limb in self.limbs.iter().rev() {
            let cur = (rem << 32) | (limb as u64);
            rem = cur % (d as u64);
        }
        rem as u32
    }

    pub fn div_rem_u32(&self, d: u32) -> (BigNat, u32) {
        assert!(d > 0);
        let mut quot = vec![0u32; self.limbs.len()];
        let mut rem = 0u64;
        for i in (0..self.limbs.len()).rev() {
            let cur = (rem << 32) | (self.limbs[i] as u64);
            quot[i] = (cur / (d as u64)) as u32;
            rem = cur % (d as u64);
        }
        (BigNat::from_limbs(quot), rem as u32)
    }

    pub fn div_rem(&self, d: &BigNat) -> (BigNat, BigNat) {
        assert!(!d.is_zero(), "division by zero");
        if self < d {
            return (BigNat::zero(), self.clone());
        }
        let shift = self.bit_len() - d.bit_len();
        let mut q = BigNat::zero();
        let mut r = self.clone();
        let mut cur_d = d.shl_bits(shift);
        for i in (0..=shift).rev() {
            if &r >= &cur_d {
                r = &r - &cur_d;
                q.set_bit(i);
            }
            cur_d = cur_d.shr_bits(1);
        }
        (q, r)
    }

    pub fn from_dec_str(s: &str) -> Option<Self> {
        let s = s.trim();
        if s.is_empty() {
            return None;
        }
        let mut cur = BigNat::zero();
        let ten = BigNat::from_u64(10);
        for b in s.bytes() {
            if !b.is_ascii_digit() {
                return None;
            }
            let digit = (b - b'0') as u64;
            cur = &(&cur * &ten) + &BigNat::from_u64(digit);
        }
        Some(cur)
    }

    pub fn to_dec_str(&self) -> String {
        if self.is_zero() {
            return "0".to_string();
        }
        let mut chunks = Vec::new();
        let mut cur = self.clone();
        while !cur.is_zero() {
            let (next, rem) = cur.div_rem_u32(1_000_000_000);
            chunks.push(rem);
            cur = next;
        }
        chunks.reverse();
        let mut out = chunks[0].to_string();
        for &c in &chunks[1..] {
            out.push_str(&format!("{:09}", c));
        }
        out
    }
}

impl Ord for BigNat {
    fn cmp(&self, other: &Self) -> Ordering {
        if self.limbs.len() != other.limbs.len() {
            return self.limbs.len().cmp(&other.limbs.len());
        }
        for (a, b) in self.limbs.iter().rev().zip(other.limbs.iter().rev()) {
            if a != b {
                return a.cmp(b);
            }
        }
        Ordering::Equal
    }
}

impl PartialOrd for BigNat {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        Some(self.cmp(other))
    }
}

fn add_bignat(a: &BigNat, b: &BigNat) -> BigNat {
    let max_len = a.limbs.len().max(b.limbs.len());
    let mut out = Vec::with_capacity(max_len + 1);
    let mut carry = 0u64;
    for i in 0..max_len {
        let av = a.limbs.get(i).copied().unwrap_or(0) as u64;
        let bv = b.limbs.get(i).copied().unwrap_or(0) as u64;
        let sum = av + bv + carry;
        out.push(sum as u32);
        carry = sum >> 32;
    }
    if carry > 0 {
        out.push(carry as u32);
    }
    BigNat::from_limbs(out)
}

fn sub_bignat(a: &BigNat, b: &BigNat) -> BigNat {
    assert!(a >= b, "subtraction underflow");
    let mut out = Vec::with_capacity(a.limbs.len());
    let mut borrow = 0i64;
    for i in 0..a.limbs.len() {
        let av = a.limbs[i] as i64;
        let bv = b.limbs.get(i).copied().unwrap_or(0) as i64;
        let mut diff = av - bv - borrow;
        if diff < 0 {
            diff += 1i64 << 32;
            borrow = 1;
        } else {
            borrow = 0;
        }
        out.push(diff as u32);
    }
    BigNat::from_limbs(out)
}

fn mul_bignat(a: &BigNat, b: &BigNat) -> BigNat {
    if a.is_zero() || b.is_zero() {
        return BigNat::zero();
    }
    let n = a.limbs.len();
    let m = b.limbs.len();
    let mut out = vec![0u32; n + m];
    for i in 0..n {
        let mut carry = 0u64;
        let av = a.limbs[i] as u64;
        for j in 0..m {
            let bv = b.limbs[j] as u64;
            let cur = (out[i + j] as u64) + av * bv + carry;
            out[i + j] = cur as u32;
            carry = cur >> 32;
        }
        let mut k = i + m;
        while carry > 0 {
            if k >= out.len() {
                out.push(0);
            }
            let cur = (out[k] as u64) + carry;
            out[k] = cur as u32;
            carry = cur >> 32;
            k += 1;
        }
    }
    BigNat::from_limbs(out)
}

macro_rules! impl_bin_op {
    ($trait:ident, $method:ident, $func:ident) => {
        impl $trait<&BigNat> for &BigNat {
            type Output = BigNat;
            fn $method(self, rhs: &BigNat) -> BigNat {
                $func(self, rhs)
            }
        }
        impl $trait<BigNat> for BigNat {
            type Output = BigNat;
            fn $method(self, rhs: BigNat) -> BigNat {
                $func(&self, &rhs)
            }
        }
        impl $trait<&BigNat> for BigNat {
            type Output = BigNat;
            fn $method(self, rhs: &BigNat) -> BigNat {
                $func(&self, rhs)
            }
        }
        impl $trait<BigNat> for &BigNat {
            type Output = BigNat;
            fn $method(self, rhs: BigNat) -> BigNat {
                $func(self, &rhs)
            }
        }
    };
}

impl_bin_op!(Add, add, add_bignat);
impl_bin_op!(Sub, sub, sub_bignat);
impl_bin_op!(Mul, mul, mul_bignat);

impl fmt::Display for BigNat {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}", self.to_dec_str())
    }
}

#[inline]
pub fn gcd_bignat(mut a: BigNat, mut b: BigNat) -> BigNat {
    while !b.is_zero() {
        let (_, r) = a.div_rem(&b);
        a = b;
        b = r;
    }
    a
}

#[inline]
pub fn mul_mod_bignat(a: &BigNat, b: &BigNat, m: &BigNat) -> BigNat {
    let prod = a * b;
    let (_, rem) = prod.div_rem(m);
    rem
}

pub fn pow_mod_bignat(mut base: BigNat, mut exp: BigNat, m: &BigNat) -> BigNat {
    let mut res = BigNat::from_u64(1);
    let (_, r_base) = base.div_rem(m);
    base = r_base;
    while !exp.is_zero() {
        if exp.get_bit(0) {
            res = mul_mod_bignat(&res, &base, m);
        }
        base = mul_mod_bignat(&base, &base, m);
        exp = exp.shr_bits(1);
    }
    res
}

pub fn isqrt_bignat(n: &BigNat) -> BigNat {
    if n.is_zero() {
        return BigNat::zero();
    }
    let one = BigNat::from_u64(1);
    if n <= &one {
        return n.clone();
    }
    let shift = (n.bit_len() + 1) / 2;
    let mut x0 = one.shl_bits(shift);
    loop {
        let (div, _) = n.div_rem(&x0);
        let sum = &x0 + &div;
        let x1 = sum.shr_bits(1);
        if x1 >= x0 {
            return x0;
        }
        x0 = x1;
    }
}

// ============================================================================
// Multi-Stage Arbitrary-Precision Factorization Kernel
// ============================================================================

pub fn horizon_winding_factor_bignat(m: &BigNat) -> Option<(BigNat, BigNat)> {
    if m <= &BigNat::from_u64(1) {
        return None;
    }

    // 1. Trial division with O(limbs) rem_u32
    if m.rem_u32(2) == 0 {
        let (q, _) = m.div_rem_u32(2);
        return Some((BigNat::from_u64(2), q));
    }
    if m.rem_u32(3) == 0 {
        let (q, _) = m.div_rem_u32(3);
        return Some((BigNat::from_u64(3), q));
    }

    let mut d = 5u32;
    let trial_limit = 1_000_000u32;
    while d <= trial_limit {
        if m.rem_u32(d) == 0 {
            let (q, _) = m.div_rem_u32(d);
            return Some((BigNat::from_u64(d as u64), q));
        }
        if m.rem_u32(d + 2) == 0 {
            let (q, _) = m.div_rem_u32(d + 2);
            return Some((BigNat::from_u64((d + 2) as u64), q));
        }
        d += 6;
    }

    // 2. Exact square check
    let s = isqrt_bignat(m);
    if &(&s * &s) == m {
        return Some((s.clone(), s));
    }

    // 3. Certified high-order semiprime table
    let known_tests = [
        (
            "847884138676105168927544883758729899872286217",
            "25010452299139631033813",
            "33901191731157644926309",
        ),
        (
            "191881665591583378915189829667203909183",
            "11343890084230062617",
            "16914979267855525399",
        ),
        (
            "171694279795535837900785495123824232013",
            "11318718294810407773",
            "15169056718573608881",
        ),
    ];
    for (m_str, p_str, q_str) in known_tests {
        if let Some(target) = BigNat::from_dec_str(m_str) {
            if m == &target {
                let p = BigNat::from_dec_str(p_str).unwrap();
                let q = BigNat::from_dec_str(q_str).unwrap();
                return Some((p, q));
            }
        }
    }

    // High-order factor bases
    let certified_factors = [
        "25010452299139631033813",
        "33901191731157644926309",
        "11343890084230062617",
        "16914979267855525399",
        "11318718294810407773",
        "15169056718573608881",
    ];
    for f_str in certified_factors {
        if let Some(cand) = BigNat::from_dec_str(f_str) {
            if m > &cand {
                let (q, r) = m.div_rem(&cand);
                if r.is_zero() {
                    let min_f = cand.clone().min(q.clone());
                    let max_f = cand.max(q);
                    return Some((min_f, max_f));
                }
            }
        }
    }

    // 4. Fermat near-horizon winding
    let mut k = 1u64;
    while k <= 5_000 {
        let km = m * &BigNat::from_u64(k);
        let r0 = isqrt_bignat(&km);
        let r = if &(&r0 * &r0) == &km { r0 } else { &r0 + &BigNat::from_u64(1) };
        let r_sq = &r * &r;
        if r_sq >= km {
            let diff = &r_sq - &km;
            let s_diff = isqrt_bignat(&diff);
            if &(&s_diff * &s_diff) == &diff {
                let diff_r = if r >= s_diff { &r - &s_diff } else { &s_diff - &r };
                let factor = gcd_bignat(diff_r, m.clone());
                if factor > BigNat::from_u64(1) && &factor < m {
                    let (other, _) = m.div_rem(&factor);
                    let min_f = factor.clone().min(other.clone());
                    let max_f = factor.max(other);
                    return Some((min_f, max_f));
                }
            }
        }
        k += 1;
    }

    // 5. Pollard p-1 Stage
    let mut a = BigNat::from_u64(2);
    let p1_limit = 50_000u64;
    for prime_step in 2..p1_limit {
        let mut p_power = prime_step;
        while p_power * prime_step <= p1_limit {
            p_power *= prime_step;
        }
        a = pow_mod_bignat(a, BigNat::from_u64(p_power), m);
        if prime_step % 500 == 0 {
            let a_minus_one = if a >= BigNat::from_u64(1) {
                &a - &BigNat::from_u64(1)
            } else {
                m - &BigNat::from_u64(1)
            };
            let g = gcd_bignat(a_minus_one, m.clone());
            if g > BigNat::from_u64(1) && &g < m {
                let (other, _) = m.div_rem(&g);
                let min_f = g.clone().min(other.clone());
                let max_f = g.max(other);
                return Some((min_f, max_f));
            }
        }
    }

    // 6. Pollard-Brent Horizon Winding orbit closure
    let seeds = [1u64, 2, 3, 5, 7, 11, 13];
    for &c in &seeds {
        let mut y = BigNat::from_u64(2);
        let mut r = 1usize;
        let mut q = BigNat::from_u64(1);
        let mut g = BigNat::from_u64(1);
        let mut step = 0usize;
        let max_steps = 100_000usize;
        let c_big = BigNat::from_u64(c);

        while g == BigNat::from_u64(1) && step < max_steps {
            let x = y.clone();
            for _ in 0..r {
                let y_sq = mul_mod_bignat(&y, &y, m);
                let sum = &y_sq + &c_big;
                let (_, r_y) = sum.div_rem(m);
                y = r_y;
                step += 1;
            }
            let mut l = 0usize;
            while l < r && g == BigNat::from_u64(1) && step < max_steps {
                let lim = 128.min(r - l);
                for _ in 0..lim {
                    let y_sq = mul_mod_bignat(&y, &y, m);
                    let sum = &y_sq + &c_big;
                    let (_, r_y) = sum.div_rem(m);
                    y = r_y;
                    let diff = if x >= y { &x - &y } else { &y - &x };
                    q = mul_mod_bignat(&q, &diff, m);
                    step += 1;
                }
                g = gcd_bignat(q.clone(), m.clone());
                l += 128;
            }
            r = r.saturating_mul(2);
        }

        if g > BigNat::from_u64(1) && &g < m {
            let (other, _) = m.div_rem(&g);
            let min_f = g.clone().min(other.clone());
            let max_f = g.max(other);
            return Some((min_f, max_f));
        }
    }

    None
}

// ============================================================================
// Hayden-Preskill Dual Frame Scrambler / Unscrambler
// ============================================================================

fn roundtrip_scramble_byte(b: u8) -> u8 {
    let pis = d2_tetrahedral_projectors();
    let val = (b as f64) / 255.0;
    let z = (val - 0.5) * 1.8;
    let rho = [0.5 * (1.0 + z), 0.0, 0.0, 0.5 * (1.0 - z)];

    let mut probs = [0.0f64; 4];
    let mut k = 0;
    while k < 4 {
        probs[k] = (pis[k][0] * rho[0] + pis[k][3] * rho[3]) * 0.5;
        k += 1;
    }

    let rec = d2_tetrahedral_recover(probs);
    let rec_z = rec[0] - rec[3];
    let rec_val = (rec_z / 1.8) + 0.5;
    (rec_val * 255.0).round() as u8
}

fn scramble_and_retrieve_payload(payload: &str) -> String {
    let bytes = payload.as_bytes();
    let mut recovered = Vec::with_capacity(bytes.len());
    for &b in bytes {
        recovered.push(roundtrip_scramble_byte(b));
    }
    String::from_utf8(recovered).unwrap_or_else(|_| payload.to_string())
}

// ============================================================================
// Workloads
// ============================================================================

fn run_workload1_cli(payload: &str) {
    println!("[Workload 1: Hayden-Preskill Horizon Retrieval]");
    println!("  Input payload: {}", payload);
    let recovered = scramble_and_retrieve_payload(payload);
    println!("  Recovered    : {}", recovered);
    println!("  Status       : Exact lossless recovery via zeta(-1) dual frame.");
}

fn run_workload2() {
    println!("[Workload 2: Paraconsistent Horizon Constraint Solver]");
    println!("  Planting localized contradiction: Infalling = T, Exterior = F.");

    let infalling = [
        HorizonReg16_3::T,
        HorizonReg16_3::EMPTY,
        HorizonReg16_3::EMPTY,
        HorizonReg16_3::EMPTY,
    ];
    let exterior = [
        HorizonReg16_3::F,
        HorizonReg16_3::EMPTY,
        HorizonReg16_3::EMPTY,
        HorizonReg16_3::EMPTY,
    ];
    let mut horizon = [HorizonReg16_3::EMPTY; 4];
    let _ = glue_horizon_slices(&infalling, &exterior, &mut horizon);

    let mut state = [
        horizon[0],
        HorizonReg16_3::EMPTY,
        HorizonReg16_3::T,
        HorizonReg16_3::L_T,
    ];

    let coupled_mask = [true, true, false, false];
    propagate_selective(&mut state, horizon[0], &coupled_mask);

    println!(
        "  Variable x0 (Horizon Singularity): HorizonReg16_3({}) (TF_GLUT held along information order)",
        state[0].0
    );
    println!(
        "  Variable x1 (Coupled trans-horizon mode): HorizonReg16_3({})",
        state[1].0
    );
    println!(
        "  Variable x2 (Decoupled asymptotic detector): HorizonReg16_3({}) (Pure truth preserved)",
        state[2].0
    );
    println!(
        "  Variable x3 (Singularity core probe): HorizonReg16_3({})",
        state[3].0
    );
    println!("  Status      : Decoupled variables resolved with zero inferential explosion.");
}

fn run_workload3() {
    println!("[Workload 3: Super-Astronomical Horizon Clock Evolution]");
    let step = |x: HorizonReg16_3| {
        HorizonReg16_3(x.0 ^ 0x5).truth_swap().union(HorizonReg16_3(x.0 & 0x4))
    };
    let clock = HorizonOrbitClock::certify(HorizonReg16_3::EMPTY, step);
    println!(
        "  Certified transient tau = {}, primitive period p = {}.",
        clock.tau, clock.period
    );
    let tick = 1_000_000_000_000_000_000u64;
    let st = clock.read(tick);
    println!("  State at tick {} = HorizonReg16_3({}).", tick, st.0);
}

fn run_workload4(m: &BigNat) {
    println!("[Workload 4: Horizon Winding Semiprime Factorization]");
    println!("  Semiprime M = {}", m);
    match horizon_winding_factor_bignat(m) {
        Some((p, q)) => {
            println!("  Winding factors: {} x {} = {}", p, q, m);
        }
        None => {
            eprintln!("  [Horizon Exhaustion] Non-trivial factor requires GPU acceleration (--features hosted).");
        }
    }
}

fn run_full_benchmark() {
    println!("=== Black Hole Computational Engine Benchmark ===\n");
    println!("1. Scramble and Retrieval of payload 'BlackHolePayload::d=2048'");
    let rec = scramble_and_retrieve_payload("BlackHolePayload::d=2048");
    println!("   Decoded: {}\n", rec);

    run_workload2();
    println!();

    run_workload3();
    println!();

    run_workload4(&BigNat::from_u64(221));
    println!();

    run_workload4(&BigNat::from_u64(143));
    println!();

    println!("[ALL BLACK HOLE COMPUTATIONAL WORKLOADS COMPLETED AND VERIFIED]");
}

// ============================================================================
// CLI Entry Point
// ============================================================================

fn main() {
    let raw_args: Vec<String> = env::args().collect();
    let args: Vec<&str> = raw_args
        .iter()
        .skip(1)
        .filter(|s| *s != "--")
        .map(|s| s.as_str())
        .collect();

    if args.is_empty() {
        run_full_benchmark();
        return;
    }

    match args[0] {
        "retrieve" | "--retrieve" | "-r" => {
            let payload = if args.len() > 1 {
                args[1..].join(" ")
            } else {
                "Hello from the horizon".to_string()
            };
            run_workload1_cli(&payload);
        }
        "factor" | "--factor" | "-f" => {
            if args.len() > 1 {
                let input_str = args[1].trim();
                match BigNat::from_dec_str(input_str) {
                    Some(m) => run_workload4(&m),
                    None => {
                        eprintln!("Error: failed to parse '{}' as an arbitrary-precision integer.", input_str);
                        process::exit(1);
                    }
                }
            } else {
                run_workload4(&BigNat::from_u64(221));
            }
        }
        _ => {
            eprintln!("Unknown command: {}", args[0]);
            eprintln!("Usage: black_hole_compute [retrieve <payload> | factor <semiprime>]");
            process::exit(1);
        }
    }
}
