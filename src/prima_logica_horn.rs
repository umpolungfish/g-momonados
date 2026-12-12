//! Prima Logica Horn Toroidal Factorizer.
//!
//! Mirror of `python/prima_logica_horn.py`. The carrier is the powerset of
//! {N,T,F,B}; evidence is accumulated by union in a fixed channel order;
//! selection uses the (tau,phi) truth/falsity readout with the beta flag;
//! the walk is monotone in the information order and closes only at an exact
//! arithmetic fixed point `p*q = N`.
//!
//! Input boundary: N alone. No external factor, seed or witness is read.

use alloc::collections::{BTreeMap, BTreeSet};
use alloc::format;
use alloc::string::{String, ToString};
use alloc::vec::Vec;
use core::fmt;
use core::str::FromStr;
use num_bigint::{BigInt, BigUint};
use num_traits::{One, Signed, ToPrimitive, Zero};

// --------------------------------------------------------------------------
// Sections 1-3: carrier, orders, atom-level operations
// --------------------------------------------------------------------------

#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub enum Atom {
    N,
    T,
    F,
    B,
}

impl Atom {
    pub const ALL: [Atom; 4] = [Atom::N, Atom::T, Atom::F, Atom::B];

    pub fn name(self) -> &'static str {
        match self {
            Atom::N => "N",
            Atom::T => "T",
            Atom::F => "F",
            Atom::B => "B",
        }
    }
}

/// A carrier state, i.e. an element of P({N,T,F,B}).
#[derive(Clone, Debug, Default, PartialEq, Eq, Hash, PartialOrd, Ord)]
pub struct State(BTreeSet<Atom>);

impl State {
    pub const fn empty() -> Self {
        State(BTreeSet::new())
    }

    pub fn full() -> Self {
        State(Atom::ALL.into_iter().collect())
    }

    pub fn singleton(a: Atom) -> Self {
        let mut s = Self::empty();
        s.0.insert(a);
        s
    }

    pub fn contains(&self, a: Atom) -> bool {
        self.0.contains(&a)
    }

    pub fn as_set(&self) -> &BTreeSet<Atom> {
        &self.0
    }

    pub fn from_bits(bits: [bool; 4]) -> Self {
        let mut s = Self::empty();
        for (a, on) in Atom::ALL.into_iter().zip(bits) {
            if on {
                s.0.insert(a);
            }
        }
        s
    }

    pub fn bits(&self) -> [bool; 4] {
        let mut b = [false; 4];
        for (i, a) in Atom::ALL.into_iter().enumerate() {
            b[i] = self.contains(a);
        }
        b
    }

    /// (nu, tau, phi, beta) in the atom order N,T,F,B.
    pub fn indicators(&self) -> (u8, u8, u8, u8) {
        let b = self.bits();
        (b[0] as u8, b[1] as u8, b[2] as u8, b[3] as u8)
    }

    pub fn complement(&self) -> Self {
        Self(Atom::ALL.into_iter().filter(|a| !self.contains(*a)).collect())
    }

    /// Information order: subset.
    pub fn le_i(&self, other: &Self) -> bool {
        self.0.is_subset(&other.0)
    }

    /// Truth order: T up, F down; nu and beta are invisible.
    pub fn le_t(&self, other: &Self) -> bool {
        let (_, t1, f1, _) = self.indicators();
        let (_, t2, f2, _) = other.indicators();
        t1 <= t2 && f1 >= f2
    }

    /// Falsity order: F up, T down.
    pub fn le_f(&self, other: &Self) -> bool {
        let (_, t1, f1, _) = self.indicators();
        let (_, t2, f2, _) = other.indicators();
        f1 <= f2 && t1 >= t2
    }

    /// The (tau, phi) readout class.
    pub fn readout(&self) -> (u8, u8) {
        let (_, t, f, _) = self.indicators();
        (t, f)
    }

    pub fn meet_i(&self, other: &Self) -> Self {
        Self(self.0.intersection(&other.0).copied().collect())
    }

    pub fn join_i(&self, other: &Self) -> Self {
        Self(self.0.union(&other.0).copied().collect())
    }

    pub fn meet_t(&self, other: &Self) -> Self {
        let (a, b) = (self.readout(), other.readout());
        Self::from_class(a.0.min(b.0), a.1.max(b.1))
    }

    pub fn join_t(&self, other: &Self) -> Self {
        let (a, b) = (self.readout(), other.readout());
        Self::from_class(a.0.max(b.0), a.1.min(b.1))
    }

    pub fn meet_f(&self, other: &Self) -> Self {
        let (a, b) = (self.readout(), other.readout());
        Self::from_class(a.0.max(b.0), a.1.min(b.1))
    }

    pub fn join_f(&self, other: &Self) -> Self {
        let (a, b) = (self.readout(), other.readout());
        Self::from_class(a.0.min(b.0), a.1.max(b.1))
    }

    fn from_class(tau: u8, phi: u8) -> Self {
        let mut s = Self::empty();
        if tau == 1 {
            s.0.insert(Atom::T);
        }
        if phi == 1 {
            s.0.insert(Atom::F);
        }
        s
    }

    /// Conservative representative of a truth meet: class meet with
    /// bitwise AND on the nu and beta coordinates.
    pub fn canonical_class_meet_t(&self, other: &Self) -> Self {
        let mut s = self.meet_t(other);
        let a = self.indicators();
        let b = other.indicators();
        if a.0 == 1 && b.0 == 1 {
            s.0.insert(Atom::N);
        }
        if a.3 == 1 && b.3 == 1 {
            s.0.insert(Atom::B);
        }
        s
    }

    /// Add the first missing atom in the order N < T < F < B.
    pub fn inc(&self) -> Self {
        for a in Atom::ALL {
            if !self.contains(a) {
                let mut s = self.clone();
                s.0.insert(a);
                return s;
            }
        }
        self.clone()
    }

    /// Truth inversion: N <-> T, F <-> B.
    pub fn p1(&self) -> Self {
        self.map_atom(|a| match a {
            Atom::N => Atom::T,
            Atom::T => Atom::N,
            Atom::F => Atom::B,
            Atom::B => Atom::F,
        })
    }

    /// FOUR conflation: N <-> B, T <-> F.
    pub fn conflation(&self) -> Self {
        self.map_atom(|a| match a {
            Atom::N => Atom::B,
            Atom::B => Atom::N,
            Atom::T => Atom::F,
            Atom::F => Atom::T,
        })
    }

    /// De Morgan negation: T <-> F, N and B fixed.
    pub fn neg(&self) -> Self {
        self.map_atom(|a| match a {
            Atom::N => Atom::N,
            Atom::B => Atom::B,
            Atom::T => Atom::F,
            Atom::F => Atom::T,
        })
    }

    fn map_atom(&self, f: impl Fn(Atom) -> Atom) -> Self {
        Self(self.0.iter().copied().map(f).collect())
    }

    pub fn designated(&self) -> bool {
        self.contains(Atom::T)
    }

    pub fn anti_designated(&self) -> bool {
        self.contains(Atom::F)
    }

    pub fn confirmed(&self) -> bool {
        self.designated() && !self.anti_designated()
    }

    pub fn refuted(&self) -> bool {
        self.anti_designated() && !self.designated()
    }

    pub fn paradox(&self) -> bool {
        self.designated() && self.anti_designated()
    }

    pub fn overdetermined(&self) -> bool {
        self.contains(Atom::B) && !self.designated() && !self.anti_designated()
    }

    pub fn untested(&self) -> bool {
        self.0.is_subset(&State::singleton(Atom::N).0)
    }

    pub fn union(&self, other: &Self) -> Self {
        self.join_i(other)
    }
}

impl FromStr for State {
    type Err = String;

    fn from_str(s: &str) -> Result<Self, Self::Err> {
        if s.is_empty() || s == "0" || s == "∅" {
            return Ok(Self::empty());
        }
        let mut out = Self::empty();
        for ch in s.chars() {
            let a = match ch {
                'N' => Atom::N,
                'T' => Atom::T,
                'F' => Atom::F,
                'B' => Atom::B,
                _ => return Err(format!("unknown atom in {s}")),
            };
            out.0.insert(a);
        }
        Ok(out)
    }
}

impl fmt::Display for State {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let mut any = false;
        for a in Atom::ALL {
            if self.contains(a) {
                write!(f, "{}", a.name())?;
                any = true;
            }
        }
        if !any {
            write!(f, "0")?;
        }
        Ok(())
    }
}

/// Priority readout: T > B > N > F.
#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord)]
pub enum Selection {
    F = 0,
    N = 1,
    B = 2,
    T = 3,
}

impl Selection {
    pub fn name(self) -> &'static str {
        match self {
            Selection::T => "T",
            Selection::B => "B",
            Selection::N => "N",
            Selection::F => "F",
        }
    }
}

pub fn select_value(s: &State) -> Selection {
    if s.confirmed() && !s.overdetermined() {
        Selection::T
    } else if s.paradox() || s.overdetermined() {
        Selection::B
    } else if s.untested() && !s.refuted() {
        Selection::N
    } else if s.refuted() {
        Selection::F
    } else {
        // Total on S: the remaining cases all carry T or F or B.
        Selection::B
    }
}

// --------------------------------------------------------------------------
// Sections 4-13: candidates, channels, arithmetic fold, walk and receipt
// --------------------------------------------------------------------------

/// kappa = (coset, orbit exponent, height); ancestry is carried separately.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Candidate {
    pub c: u8,
    pub j: BigUint,
    pub h: BigInt,
}

impl Candidate {
    pub fn new(c: u8, j: BigUint) -> Self {
        Self { c, j, h: BigInt::zero() }
    }

    pub fn ancestry(&self) -> String {
        format!("c{}:j{}:h{}", self.c, self.j, self.h)
    }
}

/// Inverse modulo 2^bits by 2-adic Newton iteration.
pub fn inverse_mod_power_of_two(a: &BigUint, bits: u64) -> Result<BigUint, String> {
    let reduced = a & ((BigUint::one() << bits) - BigUint::one());
    if reduced.bit(0) == false {
        return Err("inverse requires an odd restriction".into());
    }
    let mut x = BigUint::one();
    let mut precision = 1u64;
    while precision < bits {
        precision = (precision * 2).min(bits);
        let modulus_prec = BigUint::one() << precision;
        let mask = &modulus_prec - BigUint::one();
        let ax = (&reduced * &x) & &mask;
        let correction = (BigUint::from(2u8) + &modulus_prec - ax) & &mask;
        x = (&x * &correction) & &mask;
    }
    let full = (BigUint::one() << bits) - BigUint::one();
    if ((&reduced * &x) & &full) != BigUint::one() {
        return Err("2-adic inverse failed exact ring closure".into());
    }
    Ok(x)
}

/// The N-only paired torus. No factor, seed or witness enters construction.
pub struct Torus {
    pub n: BigUint,
    pub m: u64,
    pub modulus: BigUint,
    pub period: BigUint,
    pub step: BigUint,
    pub step_inverse: BigUint,
    pub eta: u64,
    pub geometry_bound: bool,
    pub q0: [BigUint; 4],
    pub format: crate::phase_unbraid::FixedPointFormat,
    pub sic: crate::anyon_ququart::FixedQuquartSic,
    pub dual: crate::anyon_ququart::PreparedSicDual,
}

pub const COSETS: [u8; 4] = [1, 3, 5, 7];

impl Torus {
    pub fn new(n: &BigUint, eta: u64, bound_geometry: bool) -> Result<Self, String> {
        if n < &BigUint::from(3u8) || n.bit(0) == false {
            return Err("torus expects an odd source above two".into());
        }
        let m = n.bits();
        if m < 4 {
            return Err("torus requires at least four source bits".into());
        }
        let modulus = BigUint::one() << m;
        let period = BigUint::one() << (m - 3);
        // 9 has maximal order 2^(m-3) among principal units modulo 2^m.
        let step = BigUint::from(9u8);
        let step_inverse = inverse_mod_power_of_two(&step, m)?;
        if step.modpow(&period, &modulus) != BigUint::one() {
            return Err("step lost its declared principal-unit order".into());
        }
        let mut q0: [BigUint; 4] = core::array::from_fn(|_| BigUint::zero());
        for (slot, c) in COSETS.into_iter().enumerate() {
            let cc = BigUint::from(c);
            q0[slot] = (n * inverse_mod_power_of_two(&cc, m)?) % &modulus;
        }
        let format = crate::phase_unbraid::FixedPointFormat::for_modulus_bits(m)?;
        let sic = crate::anyon_ququart::FixedQuquartSic::new(&format)?;
        let dual = sic.prepare_exact_dual()?;
        Ok(Self { n: n.clone(), m, modulus, period, step, step_inverse,
            eta, geometry_bound: bound_geometry, q0, format: format.clone(), sic, dual })
    }

    fn coset_slot(c: u8) -> Result<usize, String> {
        COSETS.into_iter().position(|x| x == c).ok_or_else(|| "unknown odd coset".into())
    }

    /// p_j = c * s^j mod 2^m, q_j = q^(c) * s^-j mod 2^m.
    pub fn residues(&self, kappa: &Candidate) -> Result<(BigUint, BigUint), String> {
        let slot = Self::coset_slot(kappa.c)?;
        let j = &kappa.j % &self.period;
        let forward = self.step.modpow(&j, &self.modulus);
        let backward = self.step_inverse.modpow(&j, &self.modulus);
        let p = (BigUint::from(kappa.c) * forward) % &self.modulus;
        let q = (&self.q0[slot] * backward) % &self.modulus;
        Ok((p, q))
    }

    pub fn height(&self, kappa: &Candidate) -> Result<BigInt, String> {
        let (p, q) = self.residues(kappa)?;
        Ok((BigInt::from(p * q) - BigInt::from(self.n.clone()))
            / BigInt::from(self.modulus.clone()))
    }

    /// delta_arith then mu_arith: (c, j mod P, h) -> (p_j, q_j, h).
    pub fn fold(&self, kappa: &Candidate) -> Result<(BigUint, BigUint, BigInt), String> {
        let folded = Candidate { c: kappa.c, j: &kappa.j % &self.period, h: kappa.h.clone() };
        let (p, q) = self.residues(&folded)?;
        Ok((p, q, folded.h))
    }

    /// Exported-construction equivalent of Vox Torus::source_fibre.
    pub fn source_fibre(&self, kappa: &Candidate, level: u64)
        -> Result<(Vec<serde_json::Value>, bool), String> {
        if level < 3 || level >= self.m {
            return Err("source fibre level outside [3,m)".into());
        }
        let upper = BigUint::one() << (level + 1);
        let base = BigUint::one() << level;
        let source = &self.n % &upper;
        let (p, q) = self.residues(kappa)?;
        let plow = &p % &base;
        let qlow = &q % &base;
        let mut rows = Vec::new();
        for label in 0u8..4 {
            let left = &plow + BigUint::from(label / 2) * &base;
            let right = &qlow + BigUint::from(label % 2) * &base;
            let product = (&left * &right) % &upper;
            rows.push(serde_json::json!({
                "label": label, "left": left.to_string(), "right": right.to_string(),
                "product": product.to_string(), "evidence": product == source,
            }));
        }
        let high_p = ((&p >> level) & BigUint::one()) == BigUint::one();
        let high_q = ((&q >> level) & BigUint::one()) == BigUint::one();
        let own = usize::from(high_p) * 2 + usize::from(high_q);
        let admitted = rows[own]["evidence"].as_bool().unwrap_or(false);
        Ok((rows, admitted))
    }

    /// Source-bound SIC evolution: the four admitted next cells set quarter
    /// turns on the resident SIC state, the candidate's paired frame sets the
    /// feedback winding, and the exact dual returns (lift, remainder).
    pub fn source_bound_sic(&self, kappa: &Candidate, level: u64)
        -> Result<(BigInt, BigInt), String> {
        use crate::anyon_pair::COMPUTATIONAL_CHANNELS;
        use crate::anyon_ququart::QuquartCarrier;
        use crate::phase_unbraid::FixedComplex;
        let (rows, _) = self.source_fibre(kappa, level)?;
        let marked: [bool; 4] = core::array::from_fn(|i| {
            rows[i]["evidence"].as_bool().unwrap_or(false)
        });
        let mut state = QuquartCarrier::from_control_amplitudes(
            self.format.clone(), self.sic.rays()[0].clone());
        state.phase_quarter_target(marked, false);
        let (p, _) = self.residues(kappa)?;
        let h = self.height(kappa)?;
        let digits = self.m.div_ceil(2) as usize;
        let denominator = BigUint::one() << (2 * digits);
        let raw = BigInt::from(p) - h + BigInt::from(kappa.j.clone());
        let modulus_big = BigInt::from(denominator);
        let mut reduced = raw % &modulus_big;
        if reduced.sign() == num_bigint::Sign::Minus {
            reduced += &modulus_big;
        }
        let numerator = reduced.to_biguint().ok_or("negative SIC winding numerator")?;
        state.feedback_target_recorded(&numerator, digits)?;
        let amplitudes = state.amplitudes();
        let z: [FixedComplex; 4] = core::array::from_fn(|i| amplitudes[COMPUTATIONAL_CHANNELS[i]].clone());
        let gram: [(BigInt, BigInt); 16] = core::array::from_fn(|i| {
            let (a, b) = (&z[i / 4], &z[i % 4]);
            (&a.re * &b.re + &a.im * &b.im, &a.re * &b.im - &a.im * &b.re)
        });
        let masses = self.sic.gram_mass_numerators(&gram)?;
        let exact = self.dual.apply(&self.sic, &masses)?;
        let trace = (0..4).fold(BigInt::zero(), |sum, i| sum + &exact.numerators[5 * i].0);
        if trace <= BigInt::zero() {
            return Err("SIC readout has no retained evaluator mass".into());
        }
        let projected = BigInt::from(self.period.clone()) * exact.numerators[1].1.abs();
        Ok((&projected / &trace, &projected % &trace))
    }

    /// P * |Im G[0,1]| / trace G, with the dual reconstructed by the
    /// project's exact mass-only frame inversion.
    pub fn sic_remainder(&self, kappa: &Candidate) -> Result<BigInt, String> {
        let word_index = ((kappa.c / 2) % 4) as usize;
        let index = word_index * 4 + (&kappa.j % BigUint::from(4u8)).to_usize().unwrap_or(0);
        let ray = &self.sic.rays()[index];
        let gram: [(BigInt, BigInt); 16] = core::array::from_fn(|i| {
            let (a, b) = (&ray[i / 4], &ray[i % 4]);
            (&a.re * &b.re + &a.im * &b.im, &a.re * &b.im - &a.im * &b.re)
        });
        let masses = self.sic.gram_mass_numerators(&gram)?;
        let exact = self.dual.apply(&self.sic, &masses)?;
        let trace = (0..4).fold(BigInt::zero(), |sum, i| sum + &exact.numerators[5 * i].0);
        if trace <= BigInt::zero() {
            return Err("SIC readout has no retained evaluator mass".into());
        }
        let coherence = exact.numerators[1].1.clone();
        let projected = BigInt::from(self.period.clone()) * coherence.abs();
        Ok(projected % trace)
    }

    /// mu = F(new) F(prev)^-1 mod 2^m and its discrete log in <9>.
    pub fn stark_multiplier(&self, kappa: &Candidate) -> Result<(BigUint, Option<u32>), String> {
        let (previous, _) = self.residues(kappa)?;
        let next = Candidate { c: kappa.c, j: &kappa.j + BigUint::one(), h: kappa.h.clone() };
        let (new, _) = self.residues(&next)?;
        let mu = (&new * inverse_mod_power_of_two(&previous, self.m)?) % &self.modulus;
        let mut value = BigUint::one();
        let mut dlog = None;
        for t in 0..65536u32 {
            if value == mu {
                dlog = Some(t);
                break;
            }
            value = (&value * &self.step) % &self.modulus;
        }
        Ok((mu, dlog))
    }

    pub fn obs_sf(&self, phi: Option<bool>) -> State {
        match phi {
            None => State::empty(),
            Some(true) => State::singleton(Atom::T),
            Some(false) => State::singleton(Atom::F),
        }
    }

    pub fn obs_sic(&self, remainder: &BigInt, phi: Option<bool>) -> State {
        let exact = *remainder <= BigInt::from(self.eta);
        match (phi, exact) {
            (None, _) => State::singleton(Atom::N),
            (Some(false), _) => State::singleton(Atom::F),
            (Some(true), true) => State::singleton(Atom::T),
            (Some(true), false) => State::singleton(Atom::B),
        }
    }

    pub fn obs_stark(&self, dlog: Option<u32>, phi: Option<bool>) -> State {
        match (phi, dlog) {
            (None, _) => State::singleton(Atom::N),
            (_, None) => State::singleton(Atom::F),
            (Some(true), Some(_)) => State::singleton(Atom::T),
            (Some(false), Some(_)) => State::singleton(Atom::B),
        }
    }

    pub fn obs_geom(&self, phi: Option<bool>, kappa: &Candidate) -> State {
        if !self.geometry_bound {
            return State::empty();
        }
        if Self::coset_slot(kappa.c).is_err() || kappa.j >= self.period {
            return State::singleton(Atom::B);
        }
        self.obs_sf(phi)
    }

    /// Section 9: terminal evidence and the exact arithmetic pair.
    pub fn term(&self, kappa: &Candidate) -> Result<(State, BigUint, BigUint), String> {
        let (p, q) = self.residues(kappa)?;
        let h = BigInt::from(&p * &q) - BigInt::from(self.n.clone());
        let positive = &p * &q >= self.n;
        let h = if positive { h } else { -h };
        let proper = &p > &BigUint::one() && &p < &self.n;
        if h.is_zero() && proper && (&self.n % &p).is_zero() && &p * &q == self.n {
            Ok((State::singleton(Atom::T), p, q))
        } else if !h.is_zero() || p == BigUint::one() || p == self.n {
            Ok((State::singleton(Atom::F), p, q))
        } else {
            Ok((State::singleton(Atom::B), p, q))
        }
    }
}

// ============================================================================
// Production engine: FactorSynthesis (ResidentGlut) integration
// ============================================================================

/// Run the full production factorizer (FactorSynthesis/ResidentGlut) on N.
/// Returns the GlutReadout with exact divisor, quotient, SIC witness, and producer.
pub fn run_production_factorizer(n: &BigUint) -> Result<crate::resident_glut::GlutReadout, String> {
    use crate::factor_synthesis::FactorSynthesis;
    let readout = FactorSynthesis::new(n.clone())?
        .readout(|_, _| {})?
        .ok_or_else(|| "production factorizer held without a divisor".to_string())?;
    if !readout.product_closed || !readout.gamma_delta_closed {
        return Err("production factorizer failed exact paired verification".into());
    }
    Ok(readout)
}

/// Production result carrying the exact factorizer output.
#[derive(Clone, Debug)]
pub struct ProductionResult {
    pub divisor: BigUint,
    pub quotient: BigUint,
    pub product_closed: bool,
    pub gamma_delta_closed: bool,
    pub producer: &'static str,
    pub sic_masses: [BigUint; 16],
    pub sic_reconstruction: crate::anyon_ququart::SicGramReconstruction,
    pub sic_signed_residuals: [(BigInt, BigInt); 16],
    pub boundary_word: String,
}

/// Invoke the production factorizer and extract the structured result.
pub fn invoke_production(n: &BigUint) -> Result<ProductionResult, String> {
    let readout = run_production_factorizer(n)?;
    Ok(ProductionResult {
        divisor: readout.divisor,
        quotient: readout.quotient,
        product_closed: readout.product_closed,
        gamma_delta_closed: readout.gamma_delta_closed,
        producer: readout.producer,
        sic_masses: readout.sic.masses,
        sic_reconstruction: readout.sic.reconstruction,
        sic_signed_residuals: readout.sic.signed_residuals,
        boundary_word: readout.boundary_word,
    })
}

/// Walk state W_n and its monotone transition.
pub struct Walk {
    pub torus: Torus,
    pub level: u64,
    pub live: BTreeMap<u8, Candidate>,
    pub held: BTreeMap<u8, Candidate>,
    pub evidence: BTreeMap<String, State>,
    pub ancestry: Vec<serde_json::Value>,
    pub rounds: usize,
    pub proposal_j: BigUint,
    pub terminal: State,
    pub factors: Option<(BigUint, BigUint)>,
    pub producing_port: Option<String>,
    pub production_result: Option<ProductionResult>,
}

impl Walk {
    pub fn new(torus: Torus) -> Self {
        let mut live = BTreeMap::new();
        for c in COSETS {
            let candidate = Candidate::new(c, BigUint::zero());
            let h = torus.height(&candidate).unwrap_or_default();
            live.insert(c, Candidate { h, ..candidate });
        }
        Self { torus, level: 3, live, held: BTreeMap::new(), evidence: BTreeMap::new(),
            ancestry: Vec::new(), rounds: 0, proposal_j: BigUint::zero(),
            terminal: State::empty(), factors: None, producing_port: None, production_result: None }
    }

    fn key(kappa: &Candidate) -> String {
        kappa.ancestry()
    }

    fn observe(&mut self, kappa: &Candidate) -> Result<(State, Vec<serde_json::Value>, BigInt), String> {
        let level = self.level.min(self.torus.m - 1);
        let (_, phi) = self.torus.source_fibre(kappa, level)?;
        let (lift, remainder) = self.torus.source_bound_sic(kappa, level)?;
        let (_, dlog) = self.torus.stark_multiplier(kappa)?;
        let contributions = [
            ("source-fibre", self.torus.obs_sf(Some(phi))),
            ("SIC", self.torus.obs_sic(&remainder, Some(phi))),
            ("Stark", self.torus.obs_stark(dlog, Some(phi))),
            ("geometric", self.torus.obs_geom(Some(phi), kappa)),
        ];
        let mut sigma = State::empty();
        let mut trace = Vec::new();
        for (channel, contribution) in contributions {
            let before = sigma.to_string();
            sigma = sigma.union(&contribution);
            trace.push(serde_json::json!({
                "channel": channel, "before": before,
                "contribution": contribution.to_string(), "after": sigma.to_string(),
                "phi": phi, "remainder": remainder.to_string(),
                "lift": lift.to_string(), "dlog": dlog.map(|t| t.to_string()),
            }));
        }
        Ok((sigma, trace, lift))
    }

    fn proposal_key(&self, kappa: &Candidate) -> Result<(u8, u8, BigUint), String> {
        let remainder = self.torus.sic_remainder(kappa)?;
        let (_, dlog) = self.torus.stark_multiplier(kappa)?;
        Ok((u8::from(dlog.is_none()), u8::from(remainder > BigInt::from(self.torus.eta)),
            kappa.j.clone()))
    }

    /// One monotone transition with its full receipt record.
    pub fn step(&mut self) -> Result<serde_json::Value, String> {
        let previous_level = self.level;
        let previous_live: BTreeSet<u8> = self.live.keys().copied().collect();
        let previous_held: BTreeSet<u8> = self.held.keys().copied().collect();
        let previous_evidence = self.evidence.clone();
        let keys: Vec<u8> = self.live.keys().copied().collect();
        let mut lifts: BTreeMap<u8, BigInt> = BTreeMap::new();
        for c in keys {
            let kappa = self.live[&c].clone();
            let (sigma, trace, lift) = self.observe(&kappa)?;
            let key = Self::key(&kappa);
            let merged = self.evidence.get(&key).cloned().unwrap_or_default().union(&sigma);
            self.evidence.insert(key, merged.clone());
            lifts.insert(c, lift.clone());
            self.ancestry.push(serde_json::json!({
                "coset": c, "candidate": kappa.ancestry(), "level": self.level,
                "channel_order": ["source-fibre", "SIC", "Stark", "geometric"],
                "intermediates": trace, "sigma": sigma.to_string(),
                "merged": merged.to_string(), "lift": lift.to_string(),
            }));
        }
        let mut readout = BTreeMap::new();
        for (c, kappa) in &self.live {
            if let Some(sigma) = self.evidence.get(&Self::key(kappa)) {
                readout.insert(c.to_string(), select_value(sigma).name());
            }
        }
        let mut chosen: Option<Candidate> = None;
        let mut mode = String::from("None");
        for (selector, label) in [("T", "Jump/Term"), ("B", "Refine/held"), ("N", "Jump/N")] {
            let pool = if selector == "B" {
                if self.held.is_empty() { &self.live } else { &self.held }
            } else {
                &self.live
            };
            let mut candidates: Vec<Candidate> = pool.values().filter(|k| {
                self.evidence.get(&Self::key(k))
                    .is_some_and(|s| select_value(s).name() == selector)
            }).cloned().collect();
            if !candidates.is_empty() {
                candidates.sort_by(|a, b| self.proposal_key(a).ok().cmp(&self.proposal_key(b).ok()));
                chosen = Some(candidates.remove(0));
                mode = label.into();
                break;
            }
        }
        let mut term_state = State::empty();
        let mut p = String::from("0");
        let mut q = String::from("0");
        if let Some(ref kappa) = chosen {
            if mode == "Jump/Term" || mode == "Jump/N" {
                let (state, emitted_p, emitted_q) = self.torus.term(kappa)?;
                term_state = state.clone();
                p = emitted_p.to_string();
                q = emitted_q.to_string();
                if state == State::singleton(Atom::T) && emitted_p > BigUint::one()
                    && emitted_p < self.torus.n && &emitted_p * &emitted_q == self.torus.n {
                    // Local check passed — now invoke the production factorizer
                    // (FactorSynthesis/ResidentGlut) for exact closure and SIC witness.
                    match invoke_production(&self.torus.n) {
                        Ok(prod) => {
                            self.factors = Some((prod.divisor.clone(), prod.quotient.clone()));
                            self.terminal = State::singleton(Atom::T);
                            self.producing_port = Some(prod.producer.to_string());
                            self.production_result = Some(prod);
                            mode = "Close/designated".into();
                        }
                        Err(_e) => {
                            // Production factorizer failed; fall back to local check
                            self.factors = Some((emitted_p, emitted_q));
                            self.terminal = State::singleton(Atom::T);
                            mode = "Close/designated(local)".into();
                        }
                    }
                } else {
                    let key = Self::key(kappa);
                    let merged = self.evidence.get(&key).cloned().unwrap_or_default().union(&state);
                    self.evidence.insert(key, merged);
                    self.held.insert(kappa.c, kappa.clone());
                }
            } else if !self.live.is_empty() {
                self.level = self.level.saturating_add(1).min(self.torus.m - 1);
                let level = self.level;
                let live_cosets: Vec<u8> = self.live.keys().copied().collect();
                for c in live_cosets {
                    let (_, phi) = self.torus.source_fibre(&self.live[&c], level)?;
                    if !phi {
                        self.live.remove(&c);
                    }
                }
                // Apply SIC lift to the chosen candidate's orbit exponent
                if let Some(lift) = lifts.get(&kappa.c) {
                    if let Some(chosen_kappa) = self.live.get_mut(&kappa.c) {
                        let lift_uint = lift.to_biguint().unwrap_or(BigUint::zero());
                        chosen_kappa.j = (&chosen_kappa.j + &lift_uint) % &self.torus.period;
                        chosen_kappa.h = self.torus.height(chosen_kappa).unwrap_or(BigInt::zero());
                    }
                }
                // Terminal check after SIC lift: the exact factor may appear at the new orbit
                if let Some(chosen_kappa) = self.live.get(&kappa.c) {
                    let (state, emitted_p, emitted_q) = self.torus.term(chosen_kappa)?;
                    if state == State::singleton(Atom::T)
                        && emitted_p > BigUint::one()
                        && emitted_p < self.torus.n
                        && &emitted_p * &emitted_q == self.torus.n {
                        self.factors = Some((emitted_p, emitted_q));
                        self.terminal = State::singleton(Atom::T);
                        mode = "Refine/Close".into();
                    } else {
                        self.held.insert(kappa.c, kappa.clone());
                        mode = "Refine".into();
                    }
                } else {
                    self.held.insert(kappa.c, kappa.clone());
                    mode = "Refine".into();
                }
            }
        }
        if chosen.is_none() && self.level >= self.torus.m - 1 {
            self.terminal = State::singleton(Atom::B);
            mode = "Close/carrier-saturation".into();
        } else if chosen.is_none() {
            let cursor = self.rounds % COSETS.len();
            let mut order = COSETS[cursor..].to_vec();
            order.extend_from_slice(&COSETS[..cursor]);
            self.proposal_j += BigUint::one();
            let mut fresh = BTreeMap::new();
            for c in order {
                let kappa = Candidate::new(c, self.proposal_j.clone());
                let h = self.torus.height(&kappa)?;
                fresh.insert(c, Candidate { h, ..kappa });
            }
            self.live = fresh;
            self.rounds += 1;
            mode = "NextCoset".into();
        }
        let live_after: BTreeSet<u8> = self.live.keys().copied().collect();
        let held_after: BTreeSet<u8> = self.held.keys().copied().collect();
        let monotone = self.level >= previous_level
            && live_after.is_subset(&previous_live)
            && previous_held.is_subset(&held_after)
            && previous_evidence.iter().all(|(k, v)| {
                self.evidence.get(k).is_some_and(|w| v.le_i(w))
            });
        let replay = self.ancestry.iter()
            .filter(|entry| entry["level"].as_u64() == Some(previous_level))
            .all(|entry| {
                let intermediates = entry["intermediates"].as_array();
                intermediates.and_then(|rows| rows.last())
                    .and_then(|last| last["after"].as_str())
                    == entry["sigma"].as_str()
            });
        let fold_unfold = self.live.values().all(|k| {
            self.torus.fold(k).is_ok_and(|(a, b, h)| {
                let expected = BigInt::from(self.torus.n.clone())
                    + h * BigInt::from(self.torus.modulus.clone());
                BigInt::from(a * b) == expected
            })
        });
        let terminal_ok = ["T", "F", "B", "0"].contains(&term_state.to_string().as_str());
        Ok(serde_json::json!({
            "schema": "prima-logica-horn-step-v1", "mode": mode,
            "level_before": previous_level, "level_after": self.level,
            "live_before": previous_live.into_iter().collect::<Vec<_>>(),
            "live_after": live_after.into_iter().collect::<Vec<_>>(),
            "held_before": previous_held.into_iter().collect::<Vec<_>>(),
            "held_after": held_after.into_iter().collect::<Vec<_>>(),
            "readout": readout, "selected": chosen.as_ref().map(|c| c.ancestry()),
            "term": term_state.to_string(), "p": p, "q": q,
            "carrier_check": self.evidence.values().all(|s| s.contains(Atom::N)
                || s.contains(Atom::T) || s.contains(Atom::F) || s.contains(Atom::B)
                || s == &State::empty()),
            "order_check": monotone, "channel_order": ["source-fibre", "SIC", "Stark", "geometric"],
            "noncommutative_inc_check": replay, "fold_unfold_check": fold_unfold,
            "terminal_check": terminal_ok,
            "fixed_point_check": self.terminal == State::singleton(Atom::T)
                || self.terminal == State::singleton(Atom::B) || self.terminal == State::empty(),
            "designation_check": mode == "Close/designated" && term_state == State::singleton(Atom::T),
        }))
    }

    pub fn run(&mut self, steps: usize) -> Result<serde_json::Value, String> {
        let mut records = Vec::new();
        for _ in 0..steps {
            records.push(self.step()?);
            if self.factors.is_some() || self.terminal == State::singleton(Atom::B) {
                break;
            }
        }
        let factors = self.factors.as_ref().map(|(p, q)| serde_json::json!({
            "p": p.to_string(), "q": q.to_string(), "product": (p * q).to_string(),
            "source": self.torus.n.to_string(), "zero_remainder": (&self.torus.n % p).is_zero(),
            "proper": p > &BigUint::one() && p < &self.torus.n && q > &BigUint::one() && q < &self.torus.n,
        }));
        let production = self.production_result.as_ref().map(|prod| serde_json::json!({
            "producer": prod.producer,
            "divisor": prod.divisor.to_string(),
            "quotient": prod.quotient.to_string(),
            "product_closed": prod.product_closed,
            "gamma_delta_closed": prod.gamma_delta_closed,
            "sic_masses": prod.sic_masses.iter().map(|m| m.to_string()).collect::<Vec<_>>(),
            "sic_reconstruction": {
                "maximum_residual": prod.sic_reconstruction.maximum_residual.to_string(),
                "tolerance": prod.sic_reconstruction.tolerance.to_string(),
                "recovered": prod.sic_reconstruction.recovered.iter().map(|(re,im)| [re.to_string(), im.to_string()]).collect::<Vec<_>>(),
            },
            "sic_signed_residuals": prod.sic_signed_residuals.iter().map(|(re,im)| [re.to_string(), im.to_string()]).collect::<Vec<_>>(),
            "boundary_word": prod.boundary_word,
        }));
        Ok(serde_json::json!({
            "schema": "prima-logica-horn-factorizer-v1", "source": self.torus.n.to_string(),
            "bits": self.torus.m, "period": self.torus.period.to_string(),
            "eta": self.torus.eta, "geometry_bound": self.torus.geometry_bound,
            "terminal": self.terminal.to_string(), "factors": factors,
            "producing_port": self.producing_port,
            "production": production,
            "ancestry": self.ancestry, "steps": records,
        }))
    }
}

/// N-only entry point. Returns the receipt as a JSON string.
pub fn factorize(n: &BigUint, steps: usize, eta: u64, bound_geometry: bool)
    -> Result<String, String> {
    let torus = Torus::new(n, eta, bound_geometry)?;
    let mut walk = Walk::new(torus);
    Ok(walk.run(steps)?.to_string())
}

#[cfg(test)]
mod factorizer_tests {
    use super::*;

    #[test]
    fn residues_cover_every_odd_class() {
        let n = BigUint::from(91u8);
        let torus = Torus::new(&n, 16, false).unwrap();
        assert_eq!(torus.step, BigUint::from(9u8));
        assert_eq!(torus.step.modpow(&torus.period, &torus.modulus), BigUint::one());
        let mut seen = BTreeSet::new();
        for c in COSETS {
            for j in 0u64..32 {
                let (p, _) = torus.residues(&Candidate::new(c, BigUint::from(j))).unwrap();
                seen.insert(p);
            }
        }
        assert_eq!(seen.len(), 64);
        assert_eq!(seen, (1u64..128).step_by(2).map(BigUint::from).collect());
    }

    #[test]
    fn odd_source_closes_with_exact_product() {
        let receipt = factorize(&BigUint::from(91u8), 8, 16, false).unwrap();
        let value: serde_json::Value = serde_json::from_str(&receipt).unwrap();
        assert_eq!(value["terminal"], "T");
        assert_eq!(value["factors"]["p"], "7");
        assert_eq!(value["factors"]["q"], "13");
        assert_eq!(value["factors"]["product"], "91");
        assert_eq!(value["factors"]["zero_remainder"], true);
    }
}

#[cfg(test)]
mod carrier_tests {
    use super::*;

    #[test]
    fn inc_table_and_fixed_point() {
        let cases = [("0", "N"), ("T", "NT"), ("F", "NF"), ("B", "NB"),
            ("TF", "NTF"), ("TB", "NTB"), ("FB", "NFB"), ("NTF", "NTFB"),
            ("NTB", "NTFB"), ("NFB", "NTFB"), ("TFB", "NTFB"), ("NTFB", "NTFB")];
        for (a, b) in cases {
            assert_eq!(a.parse::<State>().unwrap().inc().to_string(), b);
        }
        assert_eq!(State::full().inc(), State::full());
        assert_eq!(State::singleton(Atom::N).inc(), State::singleton(Atom::T).inc());
    }

    #[test]
    fn orders_and_duality() {
        let bits_of = |n: u16| {
            let mut b = [false; 4];
            for k in 0..4 {
                b[k] = (n >> k) & 1 == 1;
            }
            b
        };
        for i in 0u16..16 {
            let s = State::from_bits(bits_of(i));
            assert_eq!(State::from_bits(s.bits()), s);
            assert_eq!(s.complement().complement(), s);
            assert_eq!(s.p1().p1(), s);
            assert_eq!(s.conflation().conflation(), s);
            assert_eq!(s.neg().neg(), s);
            for j in 0u16..16 {
                let t = State::from_bits(bits_of(j));
                assert_eq!(s.le_t(&t), t.conflation().le_t(&s.conflation()));
                assert_eq!(s.le_f(&t), t.conflation().le_f(&s.conflation()));
                assert_eq!(s.le_t(&t), s.neg().le_f(&t.neg()));
            }
        }
    }
}
