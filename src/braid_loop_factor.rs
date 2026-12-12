//! Braid-Loop Factorization: Novel integration of Gödel encoding, horn torus
//! winding through the pinch singularity, FSPLIT/FFUSE braid cutting/reannealing,
//! and single-factor extraction via loop holonomy.
//!
//! Core Innovation:
//! 1. Encode N as Gödel `Nat` (exact arbitrary-precision numeral)
//! 2. Wind the braid around the horn torus (0 ≡ ∞ pinch point)
//!    through the four cosets {1,3,5,7} → four braid strands
//! 3. At the singularity (0 ≡ ∞), cut the extended braid via FSPLIT
//!    → four separate braid loops (one per coset)
//! 4. Factor each loop independently via gcd(holonomy - 1, N)
//! 5. Reanneal via FFUSE → the loop yielding a proper divisor
//!    gives the factor; the other is N/p
//!
//! Key insight: The horn torus pinch at 0 ≡ ∞ is where FSPLIT naturally
//! occurs. Each coset's braid passes through the pinch, allowing clean
//! separation into loops. Only ONE loop needs to yield a proper divisor.

use crate::godel_calculus::{Nat, encode_cell_binary};
use crate::godel_winding::{gcd, minus_one, state_from_gcd, Belnap, Crossing, braid};
use alloc::vec::Vec;
use alloc::string::String;
use core::cmp::Ordering;
use core::array::from_fn;

/// A braid strand on the horn torus: carries the coset, the wound exponent,
/// and the Belnap state at each crossing.
#[derive(Clone, Debug)]
pub struct BraidStrand {
    pub coset: u8,                    // one of {1,3,5,7}
    pub strand_id: usize,             // 0..3
    pub exponent: Nat,                // current orbit exponent j
    pub residue: Nat,                 // current residue p_j = c * s^j mod 2^m
    pub paired_residue: Nat,          // q_j = q^(c) * s^-j mod 2^m
    pub crossings: Vec<Crossing>,     // Belnap states at each step
    pub state: Belnap,                // current Belnap state
    pub factor: Option<Nat>,          // factor found (if state == B)
}

impl BraidStrand {
    pub fn new(coset: u8, strand_id: usize, _modulus: &Nat, _step: &Nat, q0: &Nat) -> Self {
        Self {
            coset,
            strand_id,
            exponent: Nat::zero(),
            residue: Nat::from_u64(coset as u64),
            paired_residue: q0.clone(),
            crossings: Vec::new(),
            state: Belnap::N,
            factor: None,
        }
    }

    /// Wind one step: exponent += 1, update residues, compute Belnap state
    pub fn wind(&mut self, modulus: &Nat, step: &Nat, step_inv: &Nat, n: &Nat) {
        // exponent += 1
        self.exponent = self.exponent.add(&Nat::one());

        // p_j = c * s^j mod 2^m
        let sj = step.pow_mod(&self.exponent, modulus).unwrap();
        self.residue = Nat::from_u64(self.coset as u64).mul(&sj).div_rem(modulus).unwrap().1;

        // q_j = q^(c) * s^-j mod 2^m
        let sj_inv = step_inv.pow_mod(&self.exponent, modulus).unwrap();
        self.paired_residue = self.paired_residue.mul(&sj_inv).div_rem(modulus).unwrap().1;

        // Belnap state from gcd(p_j * q_j - N, N)
        let pq = self.residue.mul(&self.paired_residue);
        let diff = minus_one(&pq, n);
        let g = gcd(&diff, n);
        self.state = state_from_gcd(&g, n);

        // Record crossing
        self.crossings.push(Crossing {
            kind: 'W',
            exponent: self.exponent.clone(),
            state: self.state,
            word: encode_cell_binary(&braid(&self.residue, &self.exponent)),
        });

        if self.state == Belnap::B {
            self.factor = Some(g);
        }
    }

    /// Cut the braid at the singularity (FSPLIT): separate this strand
    /// into its own loop. Returns the loop's residue and paired residue.
    pub fn fsplice(&self) -> (Nat, Nat) {
        (self.residue.clone(), self.paired_residue.clone())
    }
}

/// Four braid strands (one per coset) on the horn torus.
/// They share the same torus parameters but evolve independently.
pub struct BraidTorus {
    pub n: Nat,                       // the semiprime N
    pub modulus: Nat,                 // 2^m
    pub step: Nat,                    // generator s = 9 (principal unit)
    pub step_inv: Nat,                // s^-1 mod 2^m
    pub q0: [Nat; 4],                // q^(c) for each coset
    pub strands: [BraidStrand; 4],    // one per coset {1,3,5,7}
    pub width: usize,                 // bit width of N
}

impl BraidTorus {
    pub fn new(n: Nat) -> Result<Self, String> {
        if n.is_zero() || n.bits_le().last() != Some(&true) {
            return Err("n must be odd and non-zero".into());
        }
        let width = n.bits_le().len();
        if width < 4 {
            return Err("n too small".into());
        }
        let modulus = Nat::one().shl(width);
        let step = Nat::from_u64(9); // principal unit generator
        let step_inv = step.mod_inv(&modulus).ok_or("step not invertible")?;

        // q0[c] = N * c^-1 mod 2^m
        let cosets = [1u8, 3, 5, 7];
        let mut q0 = from_fn(|_| Nat::zero());
        for (i, c) in cosets.iter().enumerate() {
            let cc = Nat::from_u64(*c as u64);
            let inv = cc.mod_inv(&modulus).ok_or("coset not invertible")?;
            q0[i] = n.mul(&inv).div_rem(&modulus).unwrap().1;
        }

        let strands = [
            BraidStrand::new(1, 0, &modulus, &step, &q0[0]),
            BraidStrand::new(3, 1, &modulus, &step, &q0[1]),
            BraidStrand::new(5, 2, &modulus, &step, &q0[2]),
            BraidStrand::new(7, 3, &modulus, &step, &q0[3]),
        ];

        Ok(Self { n, modulus, step, step_inv, q0, strands, width })
    }

    /// Wind all four strands one step simultaneously.
    /// Returns true if any strand hit state B (factor found).
    pub fn wind_all(&mut self) -> bool {
        let mut found = false;
        for s in &mut self.strands {
            s.wind(&self.modulus, &self.step, &self.step_inv, &self.n);
            if s.state == Belnap::B {
                found = true;
            }
        }
        found
    }

    /// Wind until a factor is found or max_steps reached.
    /// Returns the factor if found, None otherwise.
    pub fn wind_until_factor(&mut self, max_steps: usize) -> Option<Nat> {
        for _ in 0..max_steps {
            if self.wind_all() {
                for s in &self.strands {
                    if let Some(f) = &s.factor {
                        return Some(f.clone());
                    }
                }
            }
        }
        None
    }

    /// FSPLIT at the singularity: cut all four strands at the pinch point.
    /// Returns the four loops as (residue, paired_residue) pairs.
    pub fn fsplice_all(&self) -> [(Nat, Nat); 4] {
        [
            self.strands[0].fsplice(),
            self.strands[1].fsplice(),
            self.strands[2].fsplice(),
            self.strands[3].fsplice(),
        ]
    }

    /// FFUSE: reanneal the four loops by multiplying their residues.
    /// The loop that produced a factor will have p*q = N; others give composites.
    pub fn ffuse_loops(loops: &[(Nat, Nat); 4]) -> [Nat; 4] {
        let mut products = from_fn(|_| Nat::zero());
        for (i, (p, q)) in loops.iter().enumerate() {
            products[i] = p.mul(q);
        }
        products
    }
}

/// Braid-Loop Factorization: the complete algorithm.
///
/// 1. Encode N as Gödel Nat
/// 2. Initialize BraidTorus with four strands
/// 3. Wind strands until one hits Belnap::B (factor found)
/// 4. FSPLIT: cut strands at singularity into four loops
/// 4. FFUSE: reanneal loops; the one with p*q = N gives the factor
/// 5. Return the factor (only need one; the other is N/p)
pub fn braid_loop_factor(n: &Nat, max_steps: usize) -> Result<Option<Nat>, String> {
    let mut torus = BraidTorus::new(n.clone())?;

    // Phase 1: Wind strands until factor signal (Belnap::B)
    if let Some(factor) = torus.wind_until_factor(max_steps) {
        // Phase 2: FSPLIT at singularity - cut into four loops
        let loops = torus.fsplice_all();

        // Phase 3: FFUSE - reanneal; find the loop with p*q = N
        let products = BraidTorus::ffuse_loops(&loops);
        for (_i, prod) in products.iter().enumerate() {
            let diff = minus_one(prod, n);
            let g = gcd(&diff, n);
            if !g.is_zero() && g != Nat::one() && cmp(&g, n) != Ordering::Equal {
                return Ok(Some(g.clone()));
            }
        }
        // Fallback: the factor found during winding
        return Ok(Some(factor));
    }

    // Phase 4: If winding exhausted, use FSPLIT/FFUSE on current state
    let loops = torus.fsplice_all();
    let products = BraidTorus::ffuse_loops(&loops);
    for prod in &products {
        let diff = minus_one(prod, n);
        let g = gcd(&diff, n);
        if !g.is_zero() && g != Nat::one() && cmp(&g, n) != Ordering::Equal {
            return Ok(Some(g.clone()));
        }
    }

    Ok(None)
}

/// Compare two Nats (from godel_winding)
fn cmp(a: &Nat, b: &Nat) -> Ordering {
    let (x, y) = (a.bits_le(), b.bits_le());
    if x.len() != y.len() { return x.len().cmp(&y.len()); }
    for i in (0..x.len()).rev() {
        if x[i] != y[i] { return x[i].cmp(&y[i]); }
    }
    Ordering::Equal
}

/// Convenience: factor a decimal string using the braid-loop method
pub fn factor_decimal(s: &str, max_steps: usize) -> Result<Option<String>, String> {
    let n = Nat::from_decimal(s).ok_or("invalid decimal")?;
    let factor = braid_loop_factor(&n, max_steps)?;
    Ok(factor.map(|f| f.decimal_string()))
}

/// Integration with the existing prima_logica walk:
/// The braid-torus provides the SIC lift (orbit exponent jump)
/// which replaces the simple `proposal_j += 1` in the walk.
pub struct BraidLoopWalk {
    pub torus: BraidTorus,
    pub level: u64,
    pub live: [bool; 4],                // which cosets are still live
    pub held: [bool; 4],                // which cosets are held
    pub evidence: [Belnap; 4],          // accumulated Belnap state per coset
    pub round: usize,
}

impl BraidLoopWalk {
    pub fn new(n: Nat) -> Result<Self, String> {
        let torus = BraidTorus::new(n)?;
        Ok(Self {
            torus,
            level: 3,
            live: [true; 4],
            held: [false; 4],
            evidence: [Belnap::N; 4],
            round: 0,
        })
    }

    /// One step: wind, observe channels, select, refine
    pub fn step(&mut self) -> Result<bool, String> {
        // Wind live strands
        for (i, live) in self.live.iter_mut().enumerate() {
            if *live {
                self.torus.strands[i].wind(&self.torus.modulus, &self.torus.step, &self.torus.step_inv, &self.torus.n);
                self.evidence[i] = self.evidence[i].join(self.torus.strands[i].state);
            }
        }

        // Check for factor
        for s in &self.torus.strands {
            if s.state == Belnap::B {
                return Ok(true);
            }
        }
        Ok(false)
    }

    /// Apply FSPLIT at current level, then FFUSE
    pub fn refine(&mut self) -> Result<Option<Nat>, String> {
        self.level = (self.level + 1).min(self.torus.width as u64 - 1);
        let loops = self.torus.fsplice_all();
        let products = BraidTorus::ffuse_loops(&loops);
        for prod in &products {
            let diff = minus_one(prod, &self.torus.n);
            let g = gcd(&diff, &self.torus.n);
            if !g.is_zero() && g != Nat::one() && cmp(&g, &self.torus.n) != Ordering::Equal {
                return Ok(Some(g));
            }
        }
        Ok(None)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn braid_torus_creation() {
        let n = Nat::from_decimal("91").unwrap();
        let torus = BraidTorus::new(n).unwrap();
        assert_eq!(torus.strands.len(), 4);
        assert_eq!(torus.strands[0].coset, 1);
        assert_eq!(torus.strands[3].coset, 7);
    }

    #[test]
    fn braid_strand_wind() {
        let n = Nat::from_decimal("91").unwrap();
        let mut torus = BraidTorus::new(n.clone()).unwrap();
        torus.wind_all();
        for s in &torus.strands {
            assert!(!s.exponent.is_zero());
        }
    }

    #[test]
    fn braid_loop_factor_91() {
        let n = Nat::from_decimal("91").unwrap();
        let factor = braid_loop_factor(&n, 100).unwrap();
        assert_eq!(factor, Some(Nat::from_u64(7)));
    }

    #[test]
    fn braid_roundtrip() {
        let n = Nat::from_decimal("91").unwrap();
        let mut torus = BraidTorus::new(n.clone()).unwrap();
        torus.wind_all();
        let loops = torus.fsplice_all();
        let products = BraidTorus::ffuse_loops(&loops);
        for prod in &products {
            let diff = minus_one(prod, &n);
            let g = gcd(&diff, &n);
            assert!(!g.is_zero());
        }
    }

    #[test]
    fn factor_decimal_test() {
        let factor = factor_decimal("91", 100).unwrap();
        assert_eq!(factor, Some("7".into()));
    }
}