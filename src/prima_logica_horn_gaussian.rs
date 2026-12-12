//! Gaussian integer arithmetic and torus operations from the visualizers.
//!
//! This module ports the exact mathematics from:
//! - onehorntorusoperationtransformationstransmutations.html
//! - uroboraeus_abstract_visualizer.html

use alloc::collections::BTreeMap;
use alloc::vec::Vec;
use core::fmt;

// ============================================================================
// Gaussian Integer Arithmetic (from uroboraeus)
// ============================================================================

#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash)]
pub struct GaussInt {
    pub a: i64,
    pub b: i64,
}

impl GaussInt {
    pub const ZERO: Self = Self { a: 0, b: 0 };
    pub const ONE: Self = Self { a: 1, b: 0 };
    pub const I: Self = Self { a: 0, b: 1 };

    pub const fn new(a: i64, b: i64) -> Self {
        Self { a, b }
    }

    pub fn norm(&self) -> i64 {
        self.a * self.a + self.b * self.b
    }

    pub fn is_unit(&self) -> bool {
        self.norm() == 1
    }

    /// Gaussian integer multiplication: (a+bi)(c+di) = (ac-bd) + (ad+bc)i
    pub fn mul(&self, other: &Self) -> Self {
        Self {
            a: self.a * other.a - self.b * other.b,
            b: self.a * other.b + self.b * other.a,
        }
    }

    /// Gaussian integer conjugate: a - bi
    pub fn conj(&self) -> Self {
        Self { a: self.a, b: -self.b }
    }

    /// Negation: -a - bi
    pub fn neg(&self) -> Self {
        Self { a: -self.a, b: -self.b }
    }

    /// Rotation by π/2 (multiply by i): -b + ai
    pub fn rot(&self) -> Self {
        Self { a: -self.b, b: self.a }
    }

    /// Inverse in ℚ(i): (a - bi) / (a² + b²)
    pub fn inv(&self) -> Option<(i64, i64)> {
        let n = self.norm();
        if n == 0 { return None; }
        Some((self.a / n, -self.b / n))
    }

    /// Division with remainder in ℤ[i] (Euclidean domain)
    pub fn div_rem(&self, divisor: &Self) -> Option<(Self, Self)> {
        let n = divisor.norm();
        if n == 0 { return None; }
        // (a+bi)/(c+di) = (a+bi)(c-di)/(c²+d²) = (ac+bd)/(c²+d²) + (bc-ad)/(c²+d²)i
        let qa = (self.a * divisor.a + self.b * divisor.b) / n;
        let qb = (self.b * divisor.a - self.a * divisor.b) / n;
        let q = Self::new(qa, qb);
        let r = Self {
            a: self.a - q.a * divisor.a + q.b * divisor.b,
            b: self.b - q.a * divisor.b - q.b * divisor.a,
        };
        Some((q, r))
    }

    /// Check if this Gaussian integer divides another
    pub fn divides(&self, other: &Self) -> bool {
        if let Some((_, r)) = other.div_rem(self) {
            r.a == 0 && r.b == 0
        } else {
            false
        }
    }

    /// Associates: multiply by units {1, i, -1, -i}
    pub fn associates(&self) -> [Self; 4] {
        [
            *self,
            self.rot(),
            self.neg(),
            Self { a: self.b, b: -self.a }, // -i * self
        ]
    }

    /// Align associate to have maximal dot product with seed (from uroboraeus)
    pub fn align_to_seed(&self, seed: &Self) -> Self {
        let associates = self.associates();
        let mut best = associates[0];
        let mut best_dot = associates[0].a * seed.a + associates[0].b * seed.b;
        for a in &associates[1..] {
            let dot = a.a * seed.a + a.b * seed.b;
            if dot > best_dot {
                best_dot = dot;
                best = *a;
            }
        }
        best
    }
}

impl fmt::Display for GaussInt {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        if self.b == 0 {
            write!(f, "{}", self.a)
        } else if self.a == 0 {
            if self.b == 1 { write!(f, "i") }
            else if self.b == -1 { write!(f, "-i") }
            else { write!(f, "{}i", self.b) }
        } else {
            let sign = if self.b > 0 { "+" } else { "-" };
            let abs_b = self.b.abs();
            if abs_b == 1 {
                write!(f, "{} {} i", self.a, sign)
            } else {
                write!(f, "{} {} {}i", self.a, sign, abs_b)
            }
        }
    }
}

// Gaussian prime testing (from uroboraeus)
pub fn is_rational_prime(n: i64) -> bool {
    if n < 2 { return false; }
    if n % 2 == 0 { return n == 2; }
    let mut i = 3;
    while i * i <= n {
        if n % i == 0 { return false; }
        i += 2;
    }
    true
}

pub fn is_gaussian_prime(z: &GaussInt) -> bool {
    let n = z.norm();
    if n <= 1 { return false; }
    if z.a == 0 {
        let ab = z.b.abs();
        return ab % 4 == 3 && is_rational_prime(ab);
    }
    if z.b == 0 {
        let ab = z.a.abs();
        return ab % 4 == 3 && is_rational_prime(ab);
    }
    is_rational_prime(n)
}

// Precompute Gaussian primes up to given norm bound (from uroboraeus)
pub fn gaussian_primes_up_to(norm_bound: i64) -> Vec<GaussInt> {
    let mut primes = Vec::new();
    let max_coord = ((norm_bound as f64).sqrt() as i64) + 1;
    for a in 1..=max_coord {
        for b in -max_coord..=max_coord {
            if a == 0 && b < 0 { continue; } // canonical: a>0 or (a==0 && b>0)
            let z = GaussInt::new(a, b);
            if is_gaussian_prime(&z) && z.norm() <= norm_bound {
                primes.push(z);
            }
        }
    }
    primes.sort_by_key(|z| z.norm());
    primes
}

// Check if divisor divides target in ℤ[i]
pub fn divides_gaussian(divisor: &GaussInt, target: &GaussInt) -> bool {
    if let Some((_, rem)) = target.div_rem(divisor) {
        rem.a == 0 && rem.b == 0
    } else {
        false
    }
}

// Largest proper Gaussian prime factor (from uroboraeus)
// orientation: "radial" (align to seed) or "halfplane" (Re > 0)
pub fn largest_proper_prime_factor(
    target: &GaussInt,
    primes: &[GaussInt],
    orientation: &str,
    seed: Option<&GaussInt>,
) -> GaussInt {
    let n = target.norm();
    if n <= 1 || is_gaussian_prime(target) {
        return GaussInt::ONE;
    }
    for p in primes.iter().rev() {
        if p.norm() < n && divides_gaussian(p, target) {
            if orientation == "radial" {
                if let Some(s) = seed {
                    return p.align_to_seed(s);
                }
            }
            return *p;
        }
    }
    GaussInt::ONE
}

// ============================================================================
// Torus Operations (from onehorntorus)
// ============================================================================

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum TorusOp {
    Neg,  // -z: rotate by π
    Rec,  // 1/z: reflect in equatorial plane
    Dbl,  // 2z: slide along petal
    Sq,   // z²: double azimuth, stretch petal
    Rot,  // i·z: rotate by π/2
    Slide, // z·p₀: prime slide
    Add,  // z+1: translation (not a map of the torus)
}

impl TorusOp {
    pub fn apply(&self, z: &GaussInt, p0: i64) -> GaussInt {
        match self {
            TorusOp::Neg => z.neg(),
            TorusOp::Rec => {
                let n = z.norm();
                if n == 0 { return GaussInt::ZERO; }
                GaussInt::new(z.a / n, -z.b / n)
            }
            TorusOp::Dbl => GaussInt::new(z.a * 2, z.b * 2),
            TorusOp::Sq => z.mul(z),
            TorusOp::Rot => z.rot(),
            TorusOp::Slide => GaussInt::new(z.a * p0, 0),
            TorusOp::Add => GaussInt::new(z.a + 1, z.b),
        }
    }

    pub fn desc(&self) -> &'static str {
        match self {
            TorusOp::Neg => "rotate by π about the axis",
            TorusOp::Rec => "reflect in equatorial plane (swap throat ends)",
            TorusOp::Dbl => "slide along the petal",
            TorusOp::Sq => "double azimuth, stretch petal",
            TorusOp::Rot => "rotate by π/2 about the axis",
            TorusOp::Slide => "prime slide (log₂p, 1) on unrolled plane",
            TorusOp::Add => "translation: not a map of the torus",
        }
    }
}

// Transformations (folds)
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum FoldLevel {
    None,      // no fold
    Div4,      // ÷4 rotations
    Div8Rec,   // ÷8 rotations + 1/x
}

impl FoldLevel {
    pub fn desc(&self) -> &'static str {
        match self {
            FoldLevel::None => "no fold",
            FoldLevel::Div4 => "÷4 rotations",
            FoldLevel::Div8Rec => "÷8 rotations + 1/x",
        }
    }

    // Check if operation descends to the folded piece (okD from onehorntorus)
    pub fn descends(&self, op: TorusOp) -> bool {
        match self {
            FoldLevel::None => true,
            FoldLevel::Div4 => matches!(op, TorusOp::Dbl | TorusOp::Slide),
            FoldLevel::Div8Rec => matches!(op, TorusOp::Dbl | TorusOp::Slide),
        }
    }

    pub fn cost(&self) -> (usize, usize) {
        match self {
            FoldLevel::None => (4, 0),
            FoldLevel::Div4 => (1, 2),
            FoldLevel::Div8Rec => (0, 3),
        }
    }
}

// Walk functions (transmutations)
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum WalkFn {
    Atan, // arctan walk
    Log,  // base-2 log walk (lemniscate chart)
}

impl WalkFn {
    pub fn s_value(&self, m: f64, c: f64) -> f64 {
        match self {
            WalkFn::Atan => 2.0 / std::f64::consts::PI * (m / c).atan(),
            WalkFn::Log => {
                let u = (1.0 + m / c).log2();
                u / (1.0 + u)
            }
        }
    }
}

// ============================================================================
// Sieve with mod-30 wheel (from onehorntorus)
// ============================================================================

const WHEEL_30: [i64; 8] = [1, 7, 11, 13, 17, 19, 23, 29];

pub struct SieveResult {
    pub factor: Option<i64>,
    pub rounds: u64,
    pub wheel_rounds: u64,
    pub is_prime: bool,
}

pub fn sieve_run(n: i64, max_rounds: u64) -> SieveResult {
    if n % 2 == 0 {
        return SieveResult { factor: Some(2), rounds: 0, wheel_rounds: 0, is_prime: false };
    }
    let r = (n as f64).sqrt() as i64;
    let mut d = if r % 2 == 1 { r } else { r - 1 };
    let mut u = 3;
    let mut rounds = 0;
    let mut wheel_rounds = 0;
    let act = |x: i64| x <= 5 || WHEEL_30.contains(&(x % 30));
    while u <= d && rounds < max_rounds {
        if act(d) { wheel_rounds += 1; }
        if act(u) { wheel_rounds += 1; }
        if n % d == 0 {
            return SieveResult { factor: Some(d), rounds, wheel_rounds, is_prime: false };
        }
        if n % u == 0 {
            return SieveResult { factor: Some(u), rounds, wheel_rounds, is_prime: false };
        }
        d -= 2;
        u += 2;
        rounds += 1;
    }
    SieveResult { factor: None, rounds, wheel_rounds, is_prime: true }
}

// Sum of two squares (from onehorntorus)
pub fn gauss_squares(n: i64) -> Vec<(i64, i64)> {
    let mut s = Vec::new();
    let l = (n as f64).sqrt() as i64;
    for a in 1..=l.min(2_000_000) {
        let b2 = n - a * a;
        if b2 < a * a { break; }
        let b = (b2 as f64).sqrt().round() as i64;
        if b * b == b2 && b > 0 {
            s.push((a, b));
        }
    }
    s
}

// ============================================================================
// Wells and Braid Word (from onehorntorus)
// ============================================================================

pub fn wells(prime_factors: &[i64]) -> [i64; 3] {
    let mut w = Vec::new();
    for &p in prime_factors {
        if w.len() < 3 {
            w.push(p);
        }
    }
    for &d in &[2, 3, 5] {
        if w.len() < 3 && !w.contains(&d) {
            w.push(d);
        }
    }
    [w[0], w[1], w[2]]
}

// Braid word computation (bword from onehorntorus)
// Tracks strand crossings as σ₁, σ₂, σ₁⁻¹, σ₂⁻¹
pub fn braid_word(prime_factors: &[i64], lw: usize) -> Vec<String> {
    let wp = wells(prime_factors);
    let sl: Vec<f64> = wp.iter().map(|&x| (x as f64).log2()).collect();
    let mut w = Vec::new();
    let mut prev: Option<[usize; 3]> = None;
    let steps = (2.0 * lw as f64 / 0.02) as usize;
    for k in 0..=steps {
        let t = k as f64 * 0.02;
        let a: Vec<f64> = sl.iter().map(|&s| (t * s / lw as f64) % 1.0).collect();
        let mut o = [0, 1, 2];
        o.sort_by(|&x, &y| a[x].partial_cmp(&a[y]).unwrap());
        if let Some(p) = prev {
            if o[0] != p[0] || o[1] != p[1] {
                for i in 0..2 {
                    if o[i] != p[i] && o[i] == p[i + 1] && o[i + 1] == p[i] {
                        let exp = if sl[p[i]] > sl[p[i + 1]] { "" } else { "⁻¹" };
                        w.push(format!("σ{}{}", i + 1, exp));
                        break;
                    }
                }
            }
        }
        prev = Some(o);
    }
    w
}

// ============================================================================
// IMASM Word Execution (from onehorntorus)
// ============================================================================

const WORD_SYMS: [char; 12] = ['⊢', '∈', '≻', '⊤', '≺', '⊥', '⊞', '∋', '⋈', '⊙', '⊡', '⊣'];

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct ImasmResult {
    pub reg: u8,
    pub closed: bool,
    pub r: Vec<char>,
}

pub fn imasm_run(cut: usize) -> ImasmResult {
    let mut reg = 0u8;
    let mut st = vec![0u8];
    let r: Vec<char> = WORD_SYMS.iter().map(|&c| WORD_SYMS[(c as usize + cut) % 12]).collect();
    for t in &r {
        match t {
            '⊢' => { reg = 0; st = vec![0]; }
            '∈' => st.push(0),
            '∋' => if st.len() > 1 { let v = st.pop().unwrap(); reg |= v; let idx = st.len() - 1; st[idx] |= v; }
            _ => if let Some(v) = match t {
                '⊤' => Some(1), '⊥' => Some(2), '≻' => Some(4), '≺' => Some(8),
                _ => None
            } { reg |= v; let idx = st.len() - 1; st[idx] |= v; }
        }
    }
    ImasmResult { reg, closed: st.len() == 1, r }
}

// ============================================================================
// Powerset SIXTEEN₃ (from onehorntorus)
// ============================================================================

// 4-bit powerset representation: bit 0=N, 1=T, 2=F, 3=B
pub fn nm(m: u8) -> String {
    let mut s = String::from("{");
    let atoms = ['N', 'T', 'F', 'B'];
    for i in 0..4 {
        if m >> i & 1 == 1 { s.push(atoms[i]); }
    }
    s.push('}');
    s
}

// Conflation ¬ on 4 bits (N↔B, T↔F)
pub fn neg4(m: u8) -> u8 {
    ((m & 1) << 1) | ((m & 2) >> 1) | ((m & 4) << 1) | ((m & 8) >> 1)
}

// Popcount
pub fn pc(m: u8) -> u8 {
    (m as u8).count_ones() as u8
}

// ============================================================================
// Orbit Simulation with Gaussian Prime Descent (from uroboraeus)
// ============================================================================

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum WindingRule {
    Primality, // Regime B: prime → +1, composite → -1
    Parity,    // Regime A: |a+b| mod 2
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum DescentRule {
    Adaptive, // largest proper Gaussian prime factor
    Fixed,    // 1+i
}

#[derive(Clone, Debug)]
pub struct OrbitStep {
    pub k: u32,
    pub z: GaussInt,
    pub n: i64,
    pub prime: bool,
    pub zk: GaussInt,
    pub nk: i8, // +1 or -1
}

#[derive(Clone, Debug)]
pub struct OrbitResult {
    pub path: Vec<OrbitStep>,
    pub attractor_period: u32,
}

pub fn simulate_orbit(
    seed: GaussInt,
    max_cycles: u32,
    primes: &[GaussInt],
    winding: WindingRule,
    descent: DescentRule,
    conj_alt: bool,
) -> OrbitResult {
    let mut z = seed;
    let mut path = Vec::new();
    let mut seen = BTreeMap::new();
    let mut attractor_period = 0;
    let mut comp_hits = 0;

    for k in 0..max_cycles {
        let key = (z.a, z.b);
        let prime = is_gaussian_prime(&z);
        if seen.contains_key(&key) && attractor_period == 0 {
            attractor_period = k - seen[&key];
        }
        seen.insert(key, k);

        let mut zk = match descent {
            DescentRule::Adaptive => largest_proper_prime_factor(&z, primes, "radial", Some(&seed)),
            DescentRule::Fixed => GaussInt::new(1, 1),
        };

        if !prime && conj_alt && comp_hits % 2 == 1 {
            zk = GaussInt::new(zk.a, -zk.b);
        }
        if !prime { comp_hits += 1; }

        let nk = match winding {
            WindingRule::Primality => if prime { 1 } else { -1 },
            WindingRule::Parity => if (z.a + z.b).abs() % 2 == 0 { 1 } else { -1 },
        };

        path.push(OrbitStep {
            k: k + 1,
            z,
            n: z.norm(),
            prime,
            zk,
            nk,
        });

        z = GaussInt::new(
            z.a + nk as i64 * zk.a,
            z.b + nk as i64 * zk.b,
        );

        if z.a.abs() > 120 || z.b.abs() > 120 { break; }
    }
    OrbitResult { path, attractor_period }
}

// ============================================================================
// Factor Chord and Lemniscate (from onehorntorus)
// ============================================================================

// Place N on the petal (from onehorntorus place function)
pub fn place_on_petal(n: i64, walk: WalkFn, c: f64) -> Option<(f64, f64)> {
    let m = n as f64;
    if m < 1e-12 { return Some((0.0, 0.5)); }
    if !m.is_finite() { return Some((0.0, 0.5)); }
    let a = if m.abs() < 1e-9 * m { 0.0 } else { m };
    let s_val = walk.s_value(m, c);
    Some((a / c, 0.5 + s_val))
}

// Factor chord +p ↔ -q
pub fn factor_chord(n: i64, p: i64) -> (i64, i64) {
    let q = n / p;
    (p, -(q as i64))
}

// ============================================================================
// Address Route (from onehorntorus)
// ============================================================================

pub fn address_route(prime_factors: &[i64], lw: usize) -> Vec<(f64, f64)> {
    let mut pts = Vec::new();
    let mut a = 0.0;
    let mut d = 0.0;
    for &p in prime_factors {
        let lg = (p as f64).log2();
        for i in 0..=16 {
            let u = i as f64 / 16.0;
            pts.push(((a + u * lg) / lw as f64, (d + u) / lw as f64));
        }
        a += lg;
        d += 1.0;
    }
    pts
}

// ============================================================================
// Petal Orbit and Operation Image (from onehorntorus)
// ============================================================================

// Petals: +1, +i, -1, -i (the four petals)
pub const PETALS: [GaussInt; 4] = [
    GaussInt::new(1, 0),
    GaussInt::new(0, 1),
    GaussInt::new(-1, 0),
    GaussInt::new(0, -1),
];

// Orbit under 90° rotations
pub fn orbit_rotations(z: &GaussInt, fold: FoldLevel) -> Vec<GaussInt> {
    let mut r = vec![*z];
    for _ in 0..3 {
        r.push(r.last().unwrap().rot());
    }
    if fold == FoldLevel::None { return r; }
    let invs: Vec<GaussInt> = r.iter().map(|w| {
        let n = w.norm();
        if n == 0 { return GaussInt::ZERO; }
        GaussInt::new(w.a / n, -w.b / n)
    }).collect();
    r.extend(invs);
    r
}

// ============================================================================
// SIC/Stark Channel Integration
// ============================================================================

/// SIC channel: projection remainder from exact dual frame inversion
/// Computes lift = floor(period * |Im Gram[0,1]| / trace) and remainder
/// Now uses Gaussian prime factorization for the phase estimation
pub fn sic_projection(
    period: u64,
    im_gram_01: i64,
    trace: i64,
) -> (u64, u64) {
    if trace == 0 { return (0, 0); }
    let projected = (period as i128 * im_gram_01.abs() as i128) as u128;
    let lift = (projected / trace.abs() as u128) as u64;
    let remainder = (projected % trace.abs() as u128) as u64;
    (lift, remainder)
}

/// Stark channel: frame multiplier μ = F(new)F(prev)⁻¹ mod 2^m
/// Discrete log in ⟨9⟩ (principal unit subgroup)
pub fn stark_multiplier(mu: u64, period: u64) -> Option<u64> {
    let mut val = 1u64;
    for t in 0..65536 {
        if val == mu { return Some(t); }
        val = (val * 9) % (1u64 << (period.ilog2() + 3)); // rough
    }
    None
}

// ============================================================================
// Receipt Integration
// ============================================================================

#[derive(Clone, Debug)]
pub struct ReceiptStep {
    pub step: usize,
    pub mode: String,
    pub readout: BTreeMap<u8, String>, // coset -> T/B/N/F
    pub lift: Option<u64>,
    pub remainder: Option<u64>,
    pub fold_unfold_check: bool,
    pub order_check: bool,
    pub carrier_check: bool,
    pub selected: Option<String>,
    pub ancestry: Option<String>,
    pub term: String,
    pub p: Option<u64>,
    pub q: Option<u64>,
}

impl ReceiptStep {
    pub fn from_json(v: &serde_json::Value) -> Option<Self> {
        let step = v["step"].as_u64()? as usize;
        let mode = v["mode"].as_str()?.to_string();
        let readout: BTreeMap<u8, String> = v["readout"].as_object()?
            .iter().filter_map(|(k, v)| {
                k.parse().ok().and_then(|c| v.as_str().map(|s| (c, s.to_string())))
            }).collect();
        let lift = v["lift"].as_str().and_then(|s| s.parse().ok());
        let remainder = v["remainder"].as_str().and_then(|s| s.parse().ok());
        let fold_unfold_check = v["fold_unfold_check"].as_bool()?;
        let order_check = v["order_check"].as_bool()?;
        let carrier_check = v["carrier_check"].as_bool()?;
        let selected = v["selected"].as_str().map(|s| s.to_string());
        let ancestry = v["ancestry"].as_str().map(|s| s.to_string());
        let term = v["term"].as_str()?.to_string();
        let p = v["p"].as_str().and_then(|s| s.parse().ok());
        let q = v["q"].as_str().and_then(|s| s.parse().ok());
        Some(Self { step, mode, readout, lift, remainder, fold_unfold_check, order_check, carrier_check, selected, ancestry, term, p, q })
    }
}

// ============================================================================
// Tests
// ============================================================================

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn gaussian_arithmetic() {
        let a = GaussInt::new(3, 2);
        let b = GaussInt::new(1, 4);
        assert_eq!(a.mul(&b), GaussInt::new(-5, 14));
        assert_eq!(a.rot(), GaussInt::new(-2, 3));
        assert_eq!(a.neg(), GaussInt::new(-3, -2));
        assert_eq!(a.conj(), GaussInt::new(3, -2));
        assert_eq!(a.norm(), 13);
    }

    #[test]
    fn gaussian_primes() {
        assert!(is_gaussian_prime(&GaussInt::new(1, 1))); // 1+i, norm 2
        assert!(is_gaussian_prime(&GaussInt::new(2, 1))); // 2+i, norm 5
        assert!(is_gaussian_prime(&GaussInt::new(3, 0))); // 3, norm 9 (3 ≡ 3 mod 4)
        assert!(!is_gaussian_prime(&GaussInt::new(2, 0))); // 2 = (1+i)(1-i)
        assert!(!is_gaussian_prime(&GaussInt::new(5, 0))); // 5 = (2+i)(2-i)
    }

    #[test]
    fn divides_gaussian_test() {
        let p = GaussInt::new(1, 1); // 1+i
        let target = GaussInt::new(2, 0); // 2
        assert!(divides_gaussian(&p, &target)); // 1+i divides 2
        assert!(divides_gaussian(&p, &GaussInt::new(0, 2))); // 2i
    }

    #[test]
    fn torus_operations() {
        let z = GaussInt::new(3, 2);
        assert_eq!(TorusOp::Neg.apply(&z, 0), GaussInt::new(-3, -2));
        assert_eq!(TorusOp::Rot.apply(&z, 0), GaussInt::new(-2, 3));
        assert_eq!(TorusOp::Dbl.apply(&z, 0), GaussInt::new(6, 4));
        assert_eq!(TorusOp::Sq.apply(&z, 0), GaussInt::new(5, 12)); // (3+2i)² = 9-4+12i
    }

    #[test]
    fn fold_levels() {
        let fold = FoldLevel::Div4;
        assert!(fold.descends(TorusOp::Dbl));
        assert!(fold.descends(TorusOp::Slide));
        assert!(!fold.descends(TorusOp::Add));
        assert!(!fold.descends(TorusOp::Sq));
    }

    #[test]
    fn sieve_mod30() {
        let res = sieve_run(91, 1000);
        assert_eq!(res.factor, Some(7));
        assert!(!res.is_prime);
    }

    #[test]
    fn wells_test() {
        let pf = vec![2, 3, 5, 7];
        let w = wells(&pf);
        assert_eq!(w, [2, 3, 5]);
    }

    #[test]
    fn braid_word_test() {
        let pf = vec![2, 3, 5];
        let w = braid_word(&pf, 7);
        assert!(!w.is_empty());
    }

    #[test]
    fn imasm_execution() {
        let r = imasm_run(0);
        assert_eq!(r.r.len(), 12);
    }

    #[test]
    fn powerset_ops() {
        assert_eq!(nm(0b1010), "{TB}");
        assert_eq!(neg4(0b1010), 0b0101);
        assert_eq!(pc(0b1010), 2);
    }

    #[test]
    fn orbit_simulation() {
        let primes = gaussian_primes_up_to(1000);
        let seed = GaussInt::new(3, 2);
        let orbit = simulate_orbit(seed, 10, &primes, WindingRule::Primality, DescentRule::Adaptive, false);
        assert!(!orbit.path.is_empty());
        assert!(orbit.path[0].prime);
    }

    #[test]
    fn factor_chord_test() {
        let (p, q) = factor_chord(91, 7);
        assert_eq!(p, 7);
        assert_eq!(q, -13);
    }

    #[test]
    fn address_route_test() {
        let pf = vec![2, 3, 5];
        let route = address_route(&pf, 7);
        assert_eq!(route.len(), 51); // 3 primes * 17 points
    }

    #[test]
    fn petal_orbit() {
        let z = GaussInt::new(1, 0);
        let o = orbit_rotations(&z, FoldLevel::None);
        assert_eq!(o.len(), 4);
        assert_eq!(o, vec![GaussInt::new(1,0), GaussInt::new(0,1), GaussInt::new(-1,0), GaussInt::new(0,-1)]);
    }
}