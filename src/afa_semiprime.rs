//! AFA semiprime fixed-point engine: Aczel hyperset coalgebras over Z/NZ.
//!
//! Rust execution side of `Imscribing.Millennium.AczelAFASemiprime.lean`
//! (p4rakernel/p4ramill), which carries the proofs. This module carries the
//! computation: the greatest-fixed-point bisimulation quotient (coinductive
//! half, Aczel's V_AFA), the factor-extraction fixed points (idempotents and
//! square roots of unity), the lossless Peirce split/join, the
//! inverse-squaring coalgebra on (Z/NZ)^x whose bisimulation classes track
//! the 2-adic Sylow depths v2(p-1) and v2(q-1), and the rho-cycle walk on
//! discriminant D = 4N whose ambiguous forms (class-inversion fixed points)
//! hand over a factor directly.
//!
//! The pairing with the Lean module:
//!   - `FlatSystem::bisim_quotient`  <- `Hyperset` / `solveFlat` (GFP)
//!   - `factor_of_nontrivial_idempotent`  <- same-named theorem
//!   - `factor_of_nontrivial_sqrt_one`  <- same-named theorem
//!   - `peirce_mu_delta_id`  <- `peirce_mu_comp_delta`
//!   - `SylowDepthReport`  <- `factor_of_separated_sqrt_one` hypotheses made
//!     observable: the separation `class(u) != class(1)`, `class(u) !=
//!     class(-1)` is exactly what the Lean proof needs, computed here.
//!   - `rho_cycle_factor`  <- the SQUFOF / ambiguous-form interface: a
//!     nontrivial factor read off the half-period fixed point of the
//!     principal rho-cycle, with exact product closure checked on return.
//!
//! IMASM pairing: the bisimulation quotient is the GFP (top-down partition
//! refinement from the total relation) that complements the LFP Kleene
//! `eval16` iteration in `imasm_core::imasm16_3`; a bisimulation collapse
//! between the mod-p and mod-q projections is the informational walk
//! `bot <= {p} <= {p,q}` latched at IFIX.
//!
//! Pure std except the Belnap layer, which speaks the machine's native
//! currency: `imasm_core::imasm16_3::Reg16_3` Belnap bits over the lanes
//! T, F, t, f. All arithmetic is exact: mulmod via u128, every returned
//! factor is verified by exact product closure against the input N.

use imasm_core::imasm16_3::Reg16_3;

/// A finite flat system: `n` states, edge `x -> y` means `X_x = { ..., X_y, ... }`.
///
/// This is the data of a (unlabelled, set-valued) coalgebra. Under Aczel's
/// Solution Lemma the system has a unique solution in V_AFA; two states solve
/// to the same hyperset exactly when they are bisimilar, which is the
/// coarsest bisimulation (greatest fixed point) computed by
/// [`FlatSystem::bisim_quotient`].
///
/// Successor sets are stored in CSR form (one flat target array plus row
/// offsets) so that systems with millions of states carry no per-state
/// allocation overhead.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct FlatSystem {
    pub n: usize,
    /// Row offsets into `tgt`: state `x`'s successors are
    /// `tgt[offs[x]..offs[x+1]]` (deduplicated, sorted).
    offs: Vec<usize>,
    tgt: Vec<usize>,
}

impl FlatSystem {
    pub fn new(n: usize) -> Self {
        FlatSystem { n, offs: vec![0; n + 1], tgt: Vec::new() }
    }

    /// Trusted constructor from a sorted, deduplicated CSR layout
    /// (`offs.len() == n + 1`, targets in range, each row sorted).
    pub fn from_sorted_csr(n: usize, offs: Vec<usize>, tgt: Vec<usize>) -> Self {
        debug_assert_eq!(offs.len(), n + 1);
        debug_assert_eq!(*offs.last().unwrap_or(&0), tgt.len());
        let sys = FlatSystem { n, offs, tgt };
        #[cfg(debug_assertions)]
        for x in 0..n {
            let row = sys.succ(x);
            debug_assert!(row.windows(2).all(|w| w[0] < w[1]), "row {x} not sorted/deduped");
            debug_assert!(row.iter().all(|&y| y < n), "target out of range in row {x}");
        }
        sys
    }

    /// Adds edge `x -> y`. Duplicate edges are set-collapsed. The row stays
    /// sorted; insertion cost is O(row length).
    pub fn add_edge(&mut self, x: usize, y: usize) {
        assert!(x < self.n && y < self.n, "edge out of range");
        let (lo, hi) = (self.offs[x], self.offs[x + 1]);
        let row = &self.tgt[lo..hi];
        match row.binary_search(&y) {
            Ok(_) => return,
            Err(pos) => {
                self.tgt.insert(lo + pos, y);
                for o in &mut self.offs[x + 1..] {
                    *o += 1;
                }
            }
        }
    }

    pub fn succ(&self, x: usize) -> &[usize] {
        &self.tgt[self.offs[x]..self.offs[x + 1]]
    }

    /// The coarsest bisimulation: greatest-fixed-point partition refinement.
    ///
    /// Starts from the total relation (one block, the top of the congruence
    /// lattice) and refines on the signature "sorted set of successor
    /// classes". Each round is O(E log d) with d the maximum successor-set
    /// size, over a flat buffer with no per-state allocations; the number of
    /// rounds is bounded by the quotient's depth (for the inverse-squaring
    /// coalgebra, the root-tree depth, tiny). The limit assigns the same
    /// class to exactly those states whose hyperset solutions coincide.
    ///
    /// Returns the class id of each state, canonically relabelled in order
    /// of first occurrence.
    pub fn bisim_quotient(&self) -> Vec<usize> {
        let n = self.n;
        let mut class: Vec<usize> = vec![0; n];
        if n == 0 {
            return class;
        }
        // Compacted, sorted, deduplicated signature buffers (set semantics:
        // repeated members are the same member).
        let mut sig: Vec<usize> = Vec::with_capacity(self.tgt.len());
        let mut sig_offs: Vec<usize> = vec![0; n + 1];
        let mut scratch: Vec<usize> = Vec::new();
        let mut order: Vec<u32> = (0..n as u32).collect();
        let mut next: Vec<usize> = vec![0; n];
        loop {
            // Sorted deduplicated class-list per state into `sig`.
            sig.clear();
            for x in 0..n {
                sig_offs[x] = sig.len();
                scratch.clear();
                for &y in self.succ(x) {
                    scratch.push(class[y]);
                }
                scratch.sort_unstable();
                scratch.dedup();
                sig.extend_from_slice(&scratch);
            }
            sig_offs[n] = sig.len();
            // Exact grouping: order states by signature slice comparison.
            order.sort_unstable_by(|&a, &b| {
                let (ra, rb) = (
                    &sig[sig_offs[a as usize]..sig_offs[a as usize + 1]],
                    &sig[sig_offs[b as usize]..sig_offs[b as usize + 1]],
                );
                ra.cmp(rb)
            });
            // Relabel in first-occurrence order over the sorted states.
            let mut k = 0usize;
            let mut prev: Option<(usize, usize)> = None;
            for &i in &order {
                let range = (sig_offs[i as usize], sig_offs[i as usize + 1]);
                let same_as_prev = match prev {
                    Some((plo, phi)) => sig[plo..phi] == sig[range.0..range.1],
                    None => false,
                };
                if !same_as_prev {
                    k += 1;
                }
                next[i as usize] = k - 1;
                prev = Some(range);
            }
            if next == class {
                return class;
            }
            std::mem::swap(&mut class, &mut next);
        }
    }

    /// Number of bisimulation classes.
    pub fn class_count(&self) -> usize {
        let q = self.bisim_quotient();
        q.iter().copied().max().map_or(0, |m| m + 1)
    }
}

/// The Quine atom's flat system: one state with `X_() = { X_() }`.
pub fn quine_atom_system() -> FlatSystem {
    let mut sys = FlatSystem::new(1);
    sys.add_edge(0, 0);
    sys
}

/// Checks `mem a Omega <-> a = Omega` on the canonical solution: the single
/// class contains exactly itself.
pub fn quine_atom_fixed() -> bool {
    let sys = quine_atom_system();
    let q = sys.bisim_quotient();
    q[0] == 0 && sys.succ(0) == [0]
}

// ---------------------------------------------------------------------------
// Exact modular arithmetic (u64 in, u128 widening internally).
// ---------------------------------------------------------------------------

pub fn mulmod(a: u64, b: u64, m: u64) -> u64 {
    (((a as u128) * (b as u128)) % (m as u128)) as u64
}

pub fn powmod(mut base: u64, mut exp: u64, m: u64) -> u64 {
    assert!(m > 0);
    if m == 1 {
        return 0;
    }
    let mut acc: u64 = 1;
    base %= m;
    while exp > 0 {
        if exp & 1 == 1 {
            acc = mulmod(acc, base, m);
        }
        base = mulmod(base, base, m);
        exp >>= 1;
    }
    acc
}

pub fn gcd(mut a: u64, mut b: u64) -> u64 {
    while b != 0 {
        let t = a % b;
        a = b;
        b = t;
    }
    a
}

/// The units of Z/NZ, ascending.
pub fn units(n: u64) -> Vec<u64> {
    (1..n).filter(|&u| gcd(u, n) == 1).collect()
}

// ---------------------------------------------------------------------------
// Fixed-point factor extraction (mirror of the Lean theorems).
// ---------------------------------------------------------------------------

/// A nontrivial idempotent fixed point `e^2 = e (mod n)` with `0 < e < n`,
/// `e != 1` splits `n`: `g = gcd(e, n)` satisfies `1 < g < n`.
///
/// Returns `Some(g)` exactly when all hypotheses hold and the split is
/// strict (it always is, given the hypotheses: this is
/// `factor_of_nontrivial_idempotent` in the Lean module, computed and
/// re-verified here).
pub fn factor_of_nontrivial_idempotent(n: u64, e: u64) -> Option<u64> {
    if n <= 1 || e == 0 || e >= n || e == 1 {
        return None;
    }
    if mulmod(e, e, n) != e {
        return None;
    }
    let g = gcd(e, n);
    if 1 < g && g < n {
        Some(g)
    } else {
        None
    }
}

/// A nontrivial involution fixed point `u^2 = 1 (mod n)` with `1 < u < n-1`
/// splits `n`: `g = gcd(u - 1, n)` satisfies `1 < g < n`.
///
/// Mirror of `factor_of_nontrivial_sqrt_one`.
pub fn factor_of_nontrivial_sqrt_one(n: u64, u: u64) -> Option<u64> {
    if n <= 2 || u <= 1 || u >= n - 1 {
        return None;
    }
    if mulmod(u, u, n) != 1 {
        return None;
    }
    let g = gcd(u - 1, n);
    if 1 < g && g < n {
        Some(g)
    } else {
        None
    }
}

/// Lossless Peirce split induced by a complementary idempotent pair
/// `e1 + e2 = 1 (mod n)`: `delta(x) = (e1*x, e2*x)`, `mu(a, b) = a + b`.
pub fn peirce_split(n: u64, e1: u64, e2: u64, x: u64) -> (u64, u64) {
    (mulmod(e1, x, n), mulmod(e2, x, n))
}

pub fn peirce_fold(n: u64, pair: (u64, u64)) -> u64 {
    ((pair.0 as u128 + pair.1 as u128) % n as u128) as u64
}

/// Verifies `mu . delta = id` for all residues: the CRT recombination is
/// lossless.
///
/// The identity is linear in x: `mu(delta(x)) = (e1*x + e2*x) mod n =
/// ((e1 + e2) mod n) * x mod n`, which equals `x mod n` for every x exactly
/// when `(e1 + e2) mod n == 1 mod n`. Holding at x = 1 is therefore proof at
/// every x, and the check is O(1) for any input, no sweep over 0..n.
pub fn peirce_mu_delta_id(n: u64, e1: u64, e2: u64) -> bool {
    n > 0 && ((e1 as u128 + e2 as u128) % n as u128) as u64 == 1 % n
}

/// The four idempotents of Z/NZ for a known split `n = p * q`, as
/// `(0, e_p, e_q, 1)` in CRT order: `e_p = (1, 0)`, `e_q = (0, 1)`.
pub fn crt_idempotents(p: u64, q: u64) -> [u64; 4] {
    let n = p * q;
    // e_p: 1 mod p, 0 mod q. e_p = q * (q^{-1} mod p).
    let qp = q % p;
    let inv = powmod(qp, p - 2, p); // p prime
    let e_p = mulmod(q % n, inv, n);
    // e_q: 0 mod p, 1 mod q. e_q = p * (p^{-1} mod q).
    let pq = p % q;
    let inv_q = powmod(pq, q - 2, q); // q prime
    let e_q = mulmod(p % n, inv_q, n);
    [0, e_p, e_q, 1]
}

// ---------------------------------------------------------------------------
// Belnap-native factor states: the machine's currency is Belnap bits.
// ---------------------------------------------------------------------------
//
// The four idempotents {0, e_p, e_q, 1} of Z/nZ sit inside SIXTEEN_3 as the
// classical Belnap_4 slice {N, T, F, B}: 0 -> N (no information), 1 -> B =
// {T,F} (total, paradox held), e_p -> T, e_q -> F. Under u = 2e - 1 the
// same states are the square roots of unity, and AREV (Reg16_3::invol,
// T <-> F, t <-> f) is exactly factor conjugation u <-> -u: it fixes N and
// B losslessly and swaps T with F, which is the split moving off the
// Fix(AREV) diagonal. A nontrivial root of unity is the paradox-held state
// in the informational sense: it carries BOTH lane certificates at once,
// gcd(e, n) and gcd(1 - e, n), whose product is exactly n.

pub fn belnap_void() -> Reg16_3 {
    Reg16_3 { big_t: false, big_f: false, small_t: false, small_f: false }
}

pub fn belnap_t() -> Reg16_3 {
    Reg16_3 { big_t: true, big_f: false, small_t: false, small_f: false }
}

pub fn belnap_f() -> Reg16_3 {
    Reg16_3 { big_t: false, big_f: true, small_t: false, small_f: false }
}

pub fn belnap_total() -> Reg16_3 {
    Reg16_3 { big_t: true, big_f: true, small_t: false, small_f: false }
}

/// The idempotent fixed point `e` (e^2 = e mod n, 0 <= e < n) as a Belnap
/// state carrying its two lane certificates `(gcd(e, n), gcd(1 - e, n))`.
///
/// Chiral labeling: the T lane goes to the side where e is 1 (the side
/// revealed by `gcd(1 - e, n)`), with ties broken toward T; AREV conjugation
/// `u <-> -u` flips the labeling, so which side is called T is a convention,
/// not a fact, until a factor is latched.
pub fn belnap_idempotent_state(n: u64, e: u64) -> Option<(Reg16_3, u64, u64)> {
    if n == 0 || e >= n || mulmod(e, e, n) != e {
        return None;
    }
    let cert_low = gcd(e, n);
    let cert_high = gcd((n + 1 - e) % n, n);
    let state = if e == 0 {
        belnap_void()
    } else if e == 1 {
        belnap_total()
    } else if cert_high <= cert_low {
        belnap_t()
    } else {
        belnap_f()
    };
    Some((state, cert_low, cert_high))
}

/// The involution fixed point `u` (u^2 = 1 mod n) as a Belnap state, via
/// its idempotent `e = (u + 1)/2 mod n` (2 is invertible for odd n).
pub fn belnap_root_state(n: u64, u: u64) -> Option<(Reg16_3, u64, u64)> {
    if n == 0 || n % 2 == 0 || mulmod(u, u, n) != 1 {
        return None;
    }
    let u = u % n;
    let inv2 = (n + 1) / 2; // 2 * (n+1)/2 = n + 1 = 1 (mod n)
    let e = mulmod((u + 1) % n, inv2, n);
    belnap_idempotent_state(n, e)
}

/// The canonical divisor-evidence register, byte-compatible with
/// `Imscribing.Paraconsistent.CombinatoryReentry.divisorEvidence`
/// (`Lean.Sixteen3 = ⟨n, hasT, hasF, hasB⟩`):
///   - `Some(k)` with `k ∣ n`: hasT := true, the divisor constructively
///     certified; hasB additionally true when the contradictory pole is
///     retained (a second, distinct certified divisor held at once).
///   - `Some(k)` with `k ∤ n`: hasF := true, the candidate refuted.
///   - `None`: hasN := true, no candidate on trial.
///
/// A failed fixed-point candidate is NOT hasF: e = 5 for n = 55 fails
/// e^2 = e while 5 ∣ 55, so without a divisibility trial the register stays
/// at N. hasF is asserted only for an actual divisibility refutation.
pub fn divisor_evidence(n: u64, k: Option<u64>, contradictory: bool) -> String {
    match k {
        Some(k) if k > 0 && n % k == 0 => format!(
            "evidence={{ hasN := false, hasT := true, hasF := false, hasB := {contradictory} }}",
        ),
        Some(_) => {
            "evidence={ hasN := false, hasT := false, hasF := true, hasB := false }".to_string()
        }
        None => {
            "evidence={ hasN := true, hasT := false, hasF := false, hasB := false }".to_string()
        }
    }
}

// ---------------------------------------------------------------------------
// Inverse-squaring coalgebra on (Z/NZ)^x and Sylow-depth separation.
// ---------------------------------------------------------------------------

/// Builds the pure unlabelled inverse-squaring coalgebra on the units of
/// Z/NZ: state `y` has successors `{ x | x^2 = y (mod n) }` (all units).
/// States are indexed by position in [`units`].
///
/// Construction is O(phi(n)): every unit x contributes exactly one edge
/// `x^2 -> x`, so successors are collected directly rather than by the
/// naive quadratic scan.
pub fn inv_sq_system(n: u64) -> (FlatSystem, Vec<u64>) {
    let us = units(n);
    // Counting sort into CSR: one edge per unit, O(phi(n) log phi(n)) for
    // the binary-searched positions, no per-state allocations.
    let pos = |v: u64| us.partition_point(|&u| u < v);
    let mut counts = vec![0usize; us.len()];
    for &x in &us {
        let y = mulmod(x, x, n);
        counts[pos(y)] += 1;
    }
    let mut offs = Vec::with_capacity(us.len() + 1);
    let mut acc = 0usize;
    for c in &counts {
        offs.push(acc);
        acc += c;
    }
    offs.push(acc);
    let mut tgt = vec![0usize; acc];
    let mut cursor = offs.clone();
    for (xi, &x) in us.iter().enumerate() {
        let y = mulmod(x, x, n);
        let yi = pos(y);
        tgt[cursor[yi]] = xi;
        cursor[yi] += 1;
    }
    // Within each row the x's were inserted in ascending unit order, so the
    // rows are sorted and deduplicated (x -> x^2 is a function).
    (FlatSystem::from_sorted_csr(us.len(), offs, tgt), us)
}

/// Index of unit `u` in the ascending unit list.
fn unit_index(us: &[u64], u: u64) -> usize {
    let i = us.partition_point(|&v| v < u);
    debug_assert!(i < us.len() && us[i] == u, "unit {u} not found");
    i
}

/// Full report of the inverse-squaring coalgebra's bisimulation quotient on
/// the square roots of unity: the observable form of the Lean hypothesis
/// `class(u) != class(1) /\ class(u) != class(-1)`.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct SylowDepthReport {
    pub n: u64,
    /// Square roots of unity (including the trivial 1 and -1).
    pub roots_of_unity: Vec<u64>,
    /// `(root, class)` pairs for every root of unity.
    pub root_classes: Vec<(u64, usize)>,
    /// Class of 1, class of -1.
    pub class_one: usize,
    pub class_minus_one: usize,
    /// A root of unity separated from both 1 and -1, if any exists.
    pub separated_roots: Vec<u64>,
}

/// Computes the Sylow-depth separation report for `n`.
///
/// Whenever `v2(p-1) != v2(q-1)` for the factorization `n = p*q`, the pure
/// unlabelled bisimulation quotient separates at least one nontrivial
/// involution fixed point from both 1 and -1, and every separated root
/// yields a proper factor via `gcd(root - 1, n)`.
pub fn sylow_depth_report(n: u64) -> SylowDepthReport {
    let (sys, us) = inv_sq_system(n);
    let q = sys.bisim_quotient();
    let roots: Vec<u64> = us.iter().copied().filter(|&u| mulmod(u, u, n) == 1).collect();
    let class_one = q[unit_index(&us, 1)];
    let class_minus_one = q[unit_index(&us, n - 1)];
    let root_classes: Vec<(u64, usize)> =
        roots.iter().map(|&r| (r, q[unit_index(&us, r)])).collect();
    let separated: Vec<u64> = roots
        .iter()
        .copied()
        .filter(|&r| r != 1 && r != n - 1)
        .filter(|&r| {
            let c = q[unit_index(&us, r)];
            c != class_one && c != class_minus_one
        })
        .collect();
    SylowDepthReport {
        n,
        roots_of_unity: roots,
        root_classes,
        class_one,
        class_minus_one,
        separated_roots: separated,
    }
}

/// Factor extraction through bisimulation separation: finds a root of unity
/// whose hyperset class differs from both `class(1)` and `class(-1)`, then
/// applies the involution fixed-point split. Returns `(factor, root)`.
pub fn factor_by_bisim_separation(n: u64) -> Option<(u64, u64)> {
    let report = sylow_depth_report(n);
    for &r in &report.separated_roots {
        if let Some(g) = factor_of_nontrivial_sqrt_one(n, r) {
            return Some((g, r));
        }
    }
    None
}

// ---------------------------------------------------------------------------
// Rho-cycle / SQUFOF: ambiguous forms of discriminant D = 4N.
// ---------------------------------------------------------------------------

/// One step of the continued-fraction walk of sqrt(D), D = 4n: the principal
/// rho-cycle of reduced forms of discriminant D in (P, Q) coordinates.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct RhoStep {
    /// Step index k (1-based within the period).
    pub k: usize,
    /// P_k from the CF of sqrt(D).
    pub p: u64,
    /// Q_k from the CF of sqrt(D).
    pub q: u64,
    /// Complete quotient a_k = floor((a0 + P_k) / Q_k).
    pub a: u64,
    /// The reduced form (a, b, c) = (Q_{k-1}, 2 P_k, (P_k^2 - n)/Q_{k-1})
    /// of discriminant D = 4n at this step, exact for every k.
    pub form: (u64, u64, i64),
}

/// Walks one full period of the principal rho-cycle of discriminant D = 4n.
///
/// This is the continued fraction of sqrt(n) itself: with the standard
/// recurrence `P_{k+1} = a_k Q_k - P_k`, `Q_{k+1} = (n - P_{k+1}^2) / Q_k`,
/// `a_{k+1} = floor((a0 + P_{k+1}) / Q_{k+1})` starting from `P_0 = 0`,
/// `Q_0 = 1`, the k-th reduced form of discriminant 4n on the principal
/// cycle is `(Q_{k-1}, 2 P_k, (P_k^2 - n)/Q_{k-1})`; exactness holds since
/// `Q_{k-1} Q_k = n - P_k^2`. The period closes when `Q_k = 1`
/// (equivalently `a_k = 2*a0`).
///
/// Returns `None` if n is a perfect square (no infinite CF).
pub fn rho_cycle(n: u64) -> Option<Vec<RhoStep>> {
    if n < 2 || isqrt(n as u128) * isqrt(n as u128) == n as u128 {
        return None;
    }
    let a0 = isqrt(n as u128) as u64;
    let mut steps: Vec<RhoStep> = Vec::new();
    let (mut p_prev, mut q_prev, mut a_prev) = (0u64, 1u64, a0);
    let mut k = 0usize;
    loop {
        k += 1;
        // P_k = a_{k-1} Q_{k-1} - P_{k-1}, all in u128: the product can
        // exceed u64.
        let p = ((a_prev as u128) * (q_prev as u128) - (p_prev as u128)) as u64;
        let q = (((n as u128) - (p as u128) * (p as u128)) / (q_prev as u128)) as u64;
        let a = (((a0 as u128) + (p as u128)) / (q as u128)) as u64;
        // Reduced form of discriminant 4n at this step: c = -Q_k exactly,
        // since Q_{k-1} * Q_k = n - P_k^2.
        let form = (q_prev, 2 * p, -(q as i64));
        steps.push(RhoStep { k, p, q, a, form });
        if q == 1 {
            return Some(steps);
        }
        p_prev = p;
        q_prev = q;
        a_prev = a;
    }
}

fn isqrt(x: u128) -> u128 {
    if x < 2 {
        return x;
    }
    let mut r = (x as f64).sqrt() as u128;
    while r * r > x {
        r -= 1;
    }
    while (r + 1) * (r + 1) <= x {
        r += 1;
    }
    r
}

/// Factor extraction from ambiguous forms: walks the principal rho-cycle of
/// discriminant D = 4n and at every step checks whether the form's
/// a-coefficient `A = Q_{k-1}` shares a proper divisor with n. At a
/// half-period step the form is ambiguous, `(a, b, c) ~ (-a, b, -c)` with
/// `a | b` (the class-inversion fixed point), and its a-coefficient then
/// reads off a factor directly: for n = 2021027 = 1009 * 2003 the form
/// (1009, 2018, -994) at step 100 gives gcd(1009, n) = 1009.
///
/// Not every semiprime carries an ambiguous form with a sharing a factor in
/// its first principal cycle (n = 65 = 5 * 13 has CF period 1 and none);
/// that is why full SQUFOF runs small multipliers k and a square-form second
/// phase on discriminant D = 4kn. This function is the one-cycle
/// ambiguous-form read-off, product-closure verified on every hit.
///
/// Returns `(factor, step, form)` for the first hit.
pub fn rho_cycle_factor(n: u64) -> Option<(u64, usize, (u64, u64, i64))> {
    let steps = rho_cycle(n)?;
    for s in &steps {
        let g = gcd(s.form.0, n);
        if 1 < g && g < n {
            debug_assert_eq!(g * (n / g), n, "product closure");
            return Some((g, s.k, s.form));
        }
    }
    None
}

// ---------------------------------------------------------------------------
// Memory policy: no arbitrary input limits, only physics.
// ---------------------------------------------------------------------------

/// Conservative per-state memory estimate for the materialized coalgebra:
/// CSR offsets + targets, the unit array, signature scratch, two class
/// vectors, and the order vector, in bytes.
const BYTES_PER_STATE: u64 = 64;

/// Memory the process may reasonably claim: MemAvailable from the kernel
/// when running on Linux, a 2 GiB assumption otherwise.
pub fn memory_budget_bytes() -> u64 {
    #[cfg(target_os = "linux")]
    {
        if let Ok(info) = std::fs::read_to_string("/proc/meminfo") {
            for line in info.lines() {
                if let Some(rest) = line.strip_prefix("MemAvailable:") {
                    if let Some(kb) = rest.split_whitespace().next() {
                        if let Ok(kb) = kb.parse::<u64>() {
                            return kb * 1024;
                        }
                    }
                }
            }
        }
    }
    2 * 1024 * 1024 * 1024
}

/// True when the unit coalgebra of Z/nZ fits in the memory budget. There is
/// no input that is refused: inputs beyond this bound take the symbolic
/// rho-cycle path, which is exact for any u64.
pub fn can_materialize(n: u64) -> bool {
    n <= memory_budget_bytes() / BYTES_PER_STATE
}

// ---------------------------------------------------------------------------
// Arbitrary-precision layer: BigUint symbolic paths for every subcommand.
//
// The dojo bar is arbitrary input acceptance: no numeric argument is refused
// for its size. Decimal inputs are parsed as BigUint; values within u64 take
// the exact fast paths above, larger values run the symbolic layer here.
// Enumeration commands (system, belnap) state the materialization physics
// instead of refusing; the fixed-point checks and the rho-cycle walk are
// exact at any width.
// ---------------------------------------------------------------------------

use num_bigint::BigUint;
use num_traits::{One, ToPrimitive, Zero};

fn big_gcd(mut a: BigUint, mut b: BigUint) -> BigUint {
    while !b.is_zero() {
        let r = &a % &b;
        a = b;
        b = r;
    }
    a
}

fn big_isqrt(x: &BigUint) -> BigUint {
    if *x <= BigUint::from(1u32) {
        return x.clone();
    }
    let two = BigUint::from(2u32);
    // Newton from above: r_0 = 2^ceil(bits/2) >= sqrt(x), decreasing sequence.
    let mut r: BigUint = BigUint::one() << (((x.bits() + 1) / 2) as usize);
    loop {
        let nr = (&r + x / &r) / &two;
        if nr >= r {
            break;
        }
        r = nr;
    }
    while &r * &r > *x {
        r -= 1u32;
    }
    while (&r + 1u32) * (&r + 1u32) <= *x {
        r += 1u32;
    }
    r
}

/// One step of the rho-cycle over BigUint, mirroring `RhoStep`: the CF triple
/// `(P_k, Q_k, a_k)` of sqrt(n) and the reduced form
/// `(Q_{k-1}, 2 P_k, Q_k)` of discriminant 4n, whose c-coefficient is
/// `-Q_k` exactly.
pub struct BigRhoStep {
    pub k: u64,
    pub p: BigUint,
    pub q: BigUint,
    pub a: BigUint,
    pub form: (BigUint, BigUint, BigUint),
}

/// Iterator over the principal rho-cycle of discriminant 4n at arbitrary
/// width. Yields each step once; the period closes when `Q_k = 1`
/// (equivalently `a_k = 2 a0`).
pub struct RhoIterBig {
    n: BigUint,
    a0: BigUint,
    p_prev: BigUint,
    q_prev: BigUint,
    a_prev: BigUint,
    k: u64,
    done: bool,
}

impl Iterator for RhoIterBig {
    type Item = BigRhoStep;
    fn next(&mut self) -> Option<BigRhoStep> {
        if self.done {
            return None;
        }
        self.k += 1;
        // P_k = a_{k-1} Q_{k-1} - P_{k-1}; exactness of the divisions below is
        // the CF identity Q_{k-1} Q_k = n - P_k^2 with Q_{k-1} | n - P_k^2.
        let p = &self.a_prev * &self.q_prev - &self.p_prev;
        let q = (&self.n - &p * &p) / &self.q_prev;
        let a = (&self.a0 + &p) / &q;
        let form = (self.q_prev.clone(), &p * 2u32, q.clone());
        if q == BigUint::one() {
            self.done = true;
        }
        self.p_prev = p.clone();
        self.q_prev = q.clone();
        self.a_prev = a.clone();
        Some(BigRhoStep {
            k: self.k,
            p,
            q,
            a,
            form,
        })
    }
}

/// The rho-cycle iterator at arbitrary width, or `None` when n < 2 or n is a
/// perfect square (no infinite CF).
pub fn rho_cycle_big(n: &BigUint) -> Option<RhoIterBig> {
    if *n < BigUint::from(2u32) {
        return None;
    }
    let a0 = big_isqrt(n);
    if &a0 * &a0 == *n {
        return None;
    }
    Some(RhoIterBig {
        n: n.clone(),
        a0: a0.clone(),
        p_prev: BigUint::zero(),
        q_prev: BigUint::one(),
        a_prev: a0,
        k: 0,
        done: false,
    })
}

/// Factor extraction from ambiguous forms at arbitrary width: walks the
/// principal rho-cycle of discriminant D = 4n and returns at the first step
/// whose a-coefficient `A = Q_{k-1}` shares a proper divisor with n,
/// product closure checked on return. Same semantics as `rho_cycle_factor`.
pub fn rho_factor_big(n: &BigUint) -> Option<(BigUint, u64, (BigUint, BigUint, BigUint))> {
    let steps = rho_cycle_big(n)?;
    let one = BigUint::one();
    for s in steps {
        let g = big_gcd(s.form.0.clone(), n.clone());
        if g > one && &g < n {
            debug_assert_eq!(&g * (n / &g), *n, "product closure");
            return Some((g, s.k, s.form));
        }
    }
    None
}

/// `factor_of_nontrivial_idempotent` at arbitrary width.
pub fn factor_of_nontrivial_idempotent_big(n: &BigUint, e: &BigUint) -> Option<BigUint> {
    let one = BigUint::one();
    if e.is_zero() || e >= n || e == &one {
        return None;
    }
    if e * e % n != *e {
        return None;
    }
    let g = big_gcd(e.clone(), n.clone());
    if g > one && &g < n {
        Some(g)
    } else {
        None
    }
}

/// `factor_of_nontrivial_sqrt_one` at arbitrary width.
pub fn factor_of_nontrivial_sqrt_one_big(n: &BigUint, u: &BigUint) -> Option<BigUint> {
    let one = BigUint::one();
    if *u <= one || u + &one >= *n {
        return None;
    }
    if u * u % n != one {
        return None;
    }
    let g = big_gcd(u - &one, n.clone());
    if g > one && &g < n {
        Some(g)
    } else {
        None
    }
}

/// `peirce_mu_delta_id` at arbitrary width.
pub fn peirce_mu_delta_id_big(n: &BigUint, e1: &BigUint, e2: &BigUint) -> bool {
    if n.is_zero() {
        return false;
    }
    (e1 + e2) % n == BigUint::one() % n
}

/// `divisor_evidence` at arbitrary width: the register is byte-identical,
/// only the width of the divisibility trial changes.
pub fn divisor_evidence_big(n: &BigUint, k: Option<&BigUint>, contradictory: bool) -> String {
    match k {
        Some(k) if !k.is_zero() && (n % k).is_zero() => format!(
            "evidence={{ hasN := false, hasT := true, hasF := false, hasB := {contradictory} }}",
        ),
        Some(_) => {
            "evidence={ hasN := false, hasT := false, hasF := true, hasB := false }".to_string()
        }
        None => "evidence={ hasN := true, hasT := false, hasF := false, hasB := false }".to_string(),
    }
}

fn materialization_physics(n: &BigUint) -> String {
    let bytes = n * 64u32;
    let gib = &bytes / BigUint::from(1024u32 * 1024 * 1024);
    format!(
        "~{n} states (~{gib} GiB at 64 B/state); {} MiB available",
        memory_budget_bytes() / (1024 * 1024)
    )
}

fn system_big(n: &BigUint) -> String {
    format!(
        "afa system: the exact GFP quotient over (Z/{n}Z)^x needs up to\n  {}.\n  The input exceeds u64 and the quotient cannot be materialized on this\n  machine; 'afa factor {n}' still answers through the arbitrary-precision\n  symbolic rho-cycle walk.\nevidence={{ hasN := true, hasT := false, hasF := false, hasB := false }}\n",
        materialization_physics(n)
    )
}

fn factor_big(n: &BigUint) -> String {
    let mut out = String::new();
    if *n < BigUint::from(5u32) {
        return format!("afa factor: {n} is below the smallest odd semiprime\n");
    }
    out.push_str(&format!(
        "bisim separation: the exact GFP quotient over (Z/{n}Z)^x needs up to\n  {}.\n  The input exceeds u64, so the symbolic layer carries it: the rho-cycle\n  walk below is exact at arbitrary width and stops at the first\n  ambiguous form or the period close.\n",
        materialization_physics(n)
    ));
    let r = big_isqrt(n);
    if &r * &r == *n {
        out.push_str(&format!(
            "rho-cycle: {n} = {r}^2 is a perfect square; no continued fraction, no cycle\n{}\n",
            divisor_evidence_big(n, None, false)
        ));
        return out;
    }
    match rho_factor_big(n) {
        Some((g, k, form)) => {
            let cof = n / &g;
            out.push_str(&format!(
                "rho-cycle (D = 4n): ambiguous form at step {k}: ({}, {}, -{}),\n  gcd(a, {n}) = {g}, {g} × {cof} = {n}\n{}\n",
                form.0,
                form.1,
                form.2,
                divisor_evidence_big(n, Some(&g), false)
            ));
        }
        None => out.push_str(&format!(
            "rho-cycle: no ambiguous-form factor within one period\n{}\n",
            divisor_evidence_big(n, None, false)
        )),
    }
    out
}

fn rho_big(n: &BigUint) -> String {
    match rho_cycle_big(n) {
        None => format!("afa rho: 4 * {n} is a square, no cycle\n"),
        Some(steps) => {
            let mut out = format!(
                "principal rho-cycle of discriminant D = 4 * {n}: walking the full period\n"
            );
            let mut total = 0u64;
            let mut hits = 0usize;
            let one = BigUint::one();
            for s in steps {
                total += 1;
                if hits < 8 {
                    let g = big_gcd(s.form.0.clone(), n.clone());
                    if g > one && &g < n {
                        hits += 1;
                        out.push_str(&format!(
                            "  step {:>4}: a = {}, form ({}, {}, -{}), gcd(a, n) = {}\n",
                            s.k, s.form.0, s.form.0, s.form.1, s.form.2, g
                        ));
                    }
                }
            }
            out.push_str(&format!(
                "  {total} steps total; {hits} ambiguous-form factor hit(s) shown\n"
            ));
            out
        }
    }
}

fn idem_big(n: &BigUint, e: &BigUint) -> String {
    match factor_of_nontrivial_idempotent_big(n, e) {
        Some(g) => {
            let cof = n / &g;
            format!(
                "e = {e} is a nontrivial idempotent fixed point: e² ≡ e (mod {n}),\n  gcd(e, {n}) = {g}, {g} × {cof} = {n}\n{}\n",
                divisor_evidence_big(n, Some(&g), false)
            )
        }
        None => format!(
            "e = {e} does not split {n}: needs 0 < e < {n}, e != 1, e² ≡ e (mod {n})\n{}\n",
            divisor_evidence_big(n, None, false)
        ),
    }
}

fn inv_big(n: &BigUint, u: &BigUint) -> String {
    match factor_of_nontrivial_sqrt_one_big(n, u) {
        Some(g) => {
            let cof = n / &g;
            format!(
                "u = {u} is a nontrivial involution fixed point: u² ≡ 1 (mod {n}),\n  gcd(u - 1, {n}) = {g}, {g} × {cof} = {n}\n{}\n",
                divisor_evidence_big(n, Some(&g), false)
            )
        }
        None => format!(
            "u = {u} does not split {n}: needs 1 < u < {} and u² ≡ 1 (mod {n})\n{}\n",
            n - BigUint::one(),
            divisor_evidence_big(n, None, false)
        ),
    }
}

fn peirce_big(n: &BigUint, e1: &BigUint, e2: &BigUint) -> String {
    let ok = peirce_mu_delta_id_big(n, e1, e2);
    let mut out = format!("peirce split (e1, e2) = ({e1}, {e2}) mod {n}: μ ∘ δ = id: {ok}\n");
    if ok {
        let sample = n / BigUint::from(2u32);
        let d0 = e1 * &sample % n;
        let d1 = e2 * &sample % n;
        let f = (&d0 + &d1) % n;
        out.push_str(&format!("  δ({sample}) = ({d0}, {d1}), μ({d0}, {d1}) = {f}\n"));
    }
    out
}

fn belnap_big(n: &BigUint) -> String {
    if *n < BigUint::from(5u32) || (n % 2u32).is_zero() {
        return "afa belnap: n must be an odd integer >= 5\n".to_string();
    }
    format!(
        "afa belnap: enumerating the fixed points of Z/{n}Z as Belnap_4 states\n  (Reg16_3 lanes T, F, t, f) needs up to {}.\n  The input exceeds u64 and the walk cannot complete on this machine.\nevidence={{ hasN := true, hasT := false, hasF := false, hasB := false }}\n",
        materialization_physics(n)
    )
}

// ---------------------------------------------------------------------------
// Entry point shared by the standalone binary and the main-menu repl arm.
// ---------------------------------------------------------------------------

/// `afa <subcommand> [args...]`
///
/// - `afa factor <N>`: factor N by bisimulation separation, then by the
///   rho-cycle ambiguous form; product closure verified.
/// - `afa system <N>`: the inverse-squaring coalgebra's Sylow-depth report.
/// - `afa rho <N>`: the principal rho-cycle of discriminant 4N with
///   ambiguous-form extraction.
/// - `afa quine`: the Quine atom fixed point.
/// - `afa idem <N> <E>`: idempotent fixed-point split.
/// - `afa inv <N> <U>`: involution fixed-point split.
/// - `afa peirce <N> <E1> <E2>`: lossless split/join closure check.
pub fn run(args: &[&str]) -> String {
    let mut out = String::new();
    let sub = args.first().copied().unwrap_or("");
    match sub {
        "" | "help" => {
            out.push_str("afa — Aczel AFA hyperset coalgebras and semiprime fixed points\n");
            out.push_str("  afa factor <N>          factor via GFP bisimulation separation / rho-cycle\n");
            out.push_str("  afa system <N>          inverse-squaring coalgebra, Sylow-depth classes\n");
            out.push_str("  afa rho <N>             principal rho-cycle of discriminant 4N\n");
            out.push_str("  afa quine               the Quine atom Ω = {Ω}\n");
            out.push_str("  afa idem <N> <E>        split N by idempotent fixed point e² = e\n");
            out.push_str("  afa inv <N> <U>         split N by involution fixed point u² = 1\n");
            out.push_str("  afa peirce <N> <E1> <E2>  check μ ∘ δ = id for the Peirce split\n");
            out.push_str("  afa belnap <N>        the fixed points as Belnap_4 states in SIXTEEN_3\n");
            out.push_str(
                "  every numeric input is arbitrary-precision decimal: values within u64\n  take the exact fast paths; larger values run the symbolic BigUint layer\n  (rho-cycle walk, fixed-point checks) with no input ceiling, and the\n  enumeration subcommands (system, belnap) report the materialization\n  physics instead of refusing input\n",
            );
        }
        "quine" => {
            out.push_str(&format!(
                "Ω = {{Ω}}: one-state flat system, one bisimulation class, self-membered: {}\n",
                quine_atom_fixed()
            ));
        }
        "factor" => match args.get(1).and_then(|s| s.parse::<BigUint>().ok()) {
            None => out.push_str("afa factor: usage: afa factor <n>\n"),
            Some(n) => match n.to_u64() {
                Some(n) if n < 5 => {
                    out.push_str(&format!(
                        "afa factor: {n} is below the smallest odd semiprime\n"
                    ));
                }
                Some(n) => {
                // The bisimulation quotient is computed on the materialized
                // coalgebra: exact but O(phi(n)) space. Demo scale only; for
                // large N the leverage is the symbolic rho-cycle, not V.
                if can_materialize(n) {
                    match factor_by_bisim_separation(n) {
                        Some((g, r)) => {
                            out.push_str(&format!(
                                "bisim separation: root of unity {r} separated from 1 and -1 in V_AFA,\n  gcd({r} - 1, {n}) = {g}, {} × {} = {}\n{}\n",
                                g,
                                n / g,
                                n,
                                divisor_evidence(n, Some(g), false)
                            ));
                        }
                        None => out.push_str(&format!(
                            "bisim separation: no root of unity separated from both 1 and -1\n  (requires v2(p-1) != v2(q-1)); falling through to the rho-cycle\n{}\n",
                            divisor_evidence(n, None, false)
                        )),
                    }
                } else {
                    out.push_str(&format!(
                        "bisim separation: the exact GFP quotient over (Z/{n}Z)^x needs up to\n  {n} states (~{} GiB at 64 B/state); {} MiB available. Materializing it\n  is beyond this machine's memory, so the symbolic rho-cycle runs instead.\n{}\n",
                        (n as u128 * BYTES_PER_STATE as u128) / (1024 * 1024 * 1024),
                        memory_budget_bytes() / (1024 * 1024),
                        divisor_evidence(n, None, false)
                    ));
                }
                match rho_cycle_factor(n) {
                    Some((g, k, form)) => {
                        out.push_str(&format!(
                            "rho-cycle (D = 4n): ambiguous form at step {k}: ({}, {}, {}),\n  gcd(a, {n}) = {g}, {} × {} = {}\n{}\n",
                            form.0, form.1, form.2, g, n / g, n,
                            divisor_evidence(n, Some(g), false)
                        ));
                    }
                    None => out.push_str(&format!(
                        "rho-cycle: no ambiguous-form factor within one period\n{}\n",
                        divisor_evidence(n, None, false)
                    )),
                }
                }
                None => out.push_str(&factor_big(&n)),
            },
        },
        "system" => match args.get(1).and_then(|s| s.parse::<BigUint>().ok()) {
            None => out.push_str("afa system: usage: afa system <n>\n"),
            Some(n) => match n.to_u64() {
                Some(n) if n < 5 => out.push_str("afa system: n too small\n"),
                Some(n) if !can_materialize(n) => {
                let gib = (n as u128 * BYTES_PER_STATE as u128) / (1024 * 1024 * 1024);
                out.push_str(&format!(
                    "afa system: n = {n} needs up to {n} states (~{gib} GiB at 64 B/state);\n  {} MiB available, so the exact GFP quotient over (Z/{n}Z)^x cannot be\n  materialized here. 'afa factor {n}' still answers through the symbolic\n  rho-cycle, which is exact for any u64.\n",
                    memory_budget_bytes() / (1024 * 1024)
                ));
            }
            Some(n) => {
                let (sys, us) = inv_sq_system(n);
                let report = sylow_depth_report(n);
                out.push_str(&format!(
                    "inverse-squaring coalgebra on (Z/{n}Z)^x: {} states, {} bisimulation classes\n",
                    us.len(),
                    sys.class_count()
                ));
                out.push_str(&format!(
                    "class(1) = {}, class(-1) = {}\n",
                    report.class_one, report.class_minus_one
                ));
                for (r, c) in &report.root_classes {
                    let tag = if *r == 1 {
                        "  (= 1)"
                    } else if *r == n - 1 {
                        "  (= -1)"
                    } else if report.separated_roots.contains(r) {
                        "  separated from both 1 and -1"
                    } else {
                        ""
                    };
                    out.push_str(&format!("  u = {r:>6}: {r:>6}² ≡ 1, class {c}{tag}\n"));
                }
                if report.separated_roots.is_empty() {
                    out.push_str("no separated root: v2(p-1) = v2(q-1) or n is not a semiprime\n");
                } else {
                    for &r in &report.separated_roots {
                        if let Some(g) = factor_of_nontrivial_sqrt_one(n, r) {
                            out.push_str(&format!(
                                "  gcd({r} - 1, {n}) = {g}, {} × {} = {}\n",
                                g,
                                n / g,
                                n
                            ));
                        }
                    }
                }
                }
                None => out.push_str(&system_big(&n)),
            },
        },
        "rho" => match args.get(1).and_then(|s| s.parse::<BigUint>().ok()) {
            None => out.push_str("afa rho: usage: afa rho <n>\n"),
            Some(n) => match n.to_u64() {
                Some(n) => match rho_cycle(n) {
                None => out.push_str(&format!("afa rho: 4 * {n} is a square, no cycle\n")),
                Some(steps) => {
                    out.push_str(&format!(
                        "principal rho-cycle of discriminant D = 4 * {n}: {} steps\n",
                        steps.len()
                    ));
                    let mut hits = 0;
                    for s in &steps {
                        let g = gcd(s.form.0, n);
                        if 1 < g && g < n && hits < 8 {
                            hits += 1;
                            out.push_str(&format!(
                                "  step {:>4}: a = {:>8}, form ({}, {}, {}), gcd(a, n) = {}\n",
                                s.k, s.form.0, s.form.0, s.form.1, s.form.2, g
                            ));
                        }
                    }
                    if hits == 0 {
                        out.push_str("  no proper divisor of n appears among the cycle's Q values\n");
                    }
                }
                },
                None => out.push_str(&rho_big(&n)),
            },
        },
        "belnap" => match args.get(1).and_then(|s| s.parse::<BigUint>().ok()) {
            None => out.push_str("afa belnap: usage: afa belnap <n>\n"),
            Some(n) => match n.to_u64() {
                Some(n) if n < 5 || n % 2 == 0 => {
                out.push_str("afa belnap: n must be an odd integer >= 5\n")
            }
            Some(n) if !can_materialize(n) => {
                let gib = (n as u128 * BYTES_PER_STATE as u128) / (1024 * 1024 * 1024);
                out.push_str(&format!(
                    "afa belnap: n = {n} needs up to {n} states (~{gib} GiB at 64 B/state);\n  {} MiB available, so the fixed points of Z/{n}Z cannot be enumerated here.\n",
                    memory_budget_bytes() / (1024 * 1024)
                ));
            }
            Some(n) => {
                out.push_str(&format!(
                    "fixed points of Z/{n}Z as Belnap_4 states inside SIXTEEN_3\n(Reg16_3 lanes T, F, t, f; AREV = invol: T<->F, t<->f):\n"
                ));
                let inv2 = (n + 1) / 2;
                let mut arev_pairs_ok = true;
                let mut nontrivial = 0usize;
                let mut first_split: Option<u64> = None;
                for u in 1..n {
                    if gcd(u, n) != 1 || mulmod(u, u, n) != 1 {
                        continue;
                    }
                    let (state, cert_low, cert_high) =
                        belnap_root_state(n, u).expect("root of unity");
                    let e = mulmod((u % n + 1) % n, inv2, n);
                    out.push_str(&format!(
                        "  u = {:>10}: e = {:>10}, state {:>3} ({}), certs (gcd(e,n), gcd(1-e,n)) = ({}, {})",
                        u,
                        e,
                        state.four_name(),
                        state.glyph(),
                        cert_low,
                        cert_high
                    ));
                    if u != 1 && u != n - 1 {
                        nontrivial += 1;
                        if first_split.is_none() {
                            first_split = Some(cert_low);
                        }
                        let closure = cert_low as u128 * cert_high as u128 == n as u128;
                        out.push_str(if closure {
                            ", lane certificates close: product = n"
                        } else {
                            ", LANE CLOSURE FAILED"
                        });
                    }
                    // AREV: the state of -u must be the invol of the state of u.
                    let (state_neg, _, _) =
                        belnap_root_state(n, n - u).expect("root of unity");
                    if state_neg != state.invol() {
                        arev_pairs_ok = false;
                    }
                    out.push('\n');
                }
                out.push_str(&format!(
                    "  {nontrivial} nontrivial fixed point(s), each holding both lane\n  certificates at once (the paradox-held B flow); AREV conjugation\n  u <-> -u pairs every state with its invol: {}\n  {}\n",
                    arev_pairs_ok,
                    if nontrivial > 0 {
                        divisor_evidence(n, first_split, true)
                    } else {
                        divisor_evidence(n, None, false)
                    }
                ));
                }
                None => out.push_str(&belnap_big(&n)),
            },
        },
        "idem" => {
            let bn = args.get(1).and_then(|s| s.parse::<BigUint>().ok());
            let be = args.get(2).and_then(|s| s.parse::<BigUint>().ok());
            match (bn, be) {
                (Some(n), Some(e)) => match (n.to_u64(), e.to_u64()) {
                    (Some(n), Some(e)) => match factor_of_nontrivial_idempotent(n, e) {
                    Some(g) => out.push_str(&format!(
                        "e = {e} is a nontrivial idempotent fixed point: e² ≡ e (mod {n}),\n  gcd(e, {n}) = {g}, {} × {} = {}\n{}\n",
                        g,
                        n / g,
                        n,
                        divisor_evidence(n, Some(g), false)
                    )),
                    None => out.push_str(&format!(
                        "e = {e} does not split {n}: needs 0 < e < {n}, e != 1, e² ≡ e (mod {n})\n{}\n",
                        divisor_evidence(n, None, false)
                    )),
                    },
                    _ => out.push_str(&idem_big(&n, &e)),
                },
                _ => out.push_str("afa idem: usage: afa idem <n> <e>\n"),
            }
        }
        "inv" => {
            let bn = args.get(1).and_then(|s| s.parse::<BigUint>().ok());
            let bu = args.get(2).and_then(|s| s.parse::<BigUint>().ok());
            match (bn, bu) {
                (Some(n), Some(u)) => match (n.to_u64(), u.to_u64()) {
                    (Some(n), Some(u)) => match factor_of_nontrivial_sqrt_one(n, u) {
                    Some(g) => out.push_str(&format!(
                        "u = {u} is a nontrivial involution fixed point: u² ≡ 1 (mod {n}),\n  gcd(u - 1, {n}) = {g}, {} × {} = {}\n{}\n",
                        g,
                        n / g,
                        n,
                        divisor_evidence(n, Some(g), false)
                    )),
                    None => out.push_str(&format!(
                        "u = {u} does not split {n}: needs 1 < u < {} and u² ≡ 1 (mod {n})\n{}\n",
                        n - 1,
                        divisor_evidence(n, None, false)
                    )),
                    },
                    _ => out.push_str(&inv_big(&n, &u)),
                },
                _ => out.push_str("afa inv: usage: afa inv <n> <u>\n"),
            }
        }
        "peirce" => {
            let vals: Vec<Option<BigUint>> =
                (1..4).map(|i| args.get(i).and_then(|s| s.parse().ok())).collect();
            match (vals[0].as_ref(), vals[1].as_ref(), vals[2].as_ref()) {
                (Some(n), Some(e1), Some(e2)) => match (n.to_u64(), e1.to_u64(), e2.to_u64()) {
                    (Some(n), Some(e1), Some(e2)) => {
                    let ok = peirce_mu_delta_id(n, e1, e2);
                    out.push_str(&format!(
                        "peirce split (e1, e2) = ({e1}, {e2}) mod {n}: μ ∘ δ = id: {ok}\n"
                    ));
                    if ok {
                        let sample = n / 2;
                        let d = peirce_split(n, e1, e2, sample);
                        let f = peirce_fold(n, d);
                        out.push_str(&format!(
                            "  δ({sample}) = ({}, {}), μ({}, {}) = {f}\n",
                            d.0, d.1, d.0, d.1
                        ));
                    }
                }
                    _ => out.push_str(&peirce_big(n, e1, e2)),
                },
                _ => out.push_str("afa peirce: usage: afa peirce <n> <e1> <e2>\n"),
            }
        }
        other => out.push_str(&format!(
            "afa: unknown subcommand '{other}'; try: afa help\n"
        )),
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    /// Deterministic Miller-Rabin for u64 (the 12-base set is exact below
    /// 3.3 * 10^24, far above u64::MAX).
    fn is_prime_u64(n: u64) -> bool {
        if n < 2 {
            return false;
        }
        for p in [2u64, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37] {
            if n % p == 0 {
                return n == p;
            }
        }
        let mut d = n - 1;
        let mut s = 0u32;
        while d % 2 == 0 {
            d /= 2;
            s += 1;
        }
        'outer: for a in [2u64, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37] {
            let mut x = powmod(a, d, n);
            if x == 1 || x == n - 1 {
                continue;
            }
            for _ in 0..s - 1 {
                x = mulmod(x, x, n);
                if x == n - 1 {
                    continue 'outer;
                }
            }
            return false;
        }
        true
    }

    /// First twin-prime pair (m, m+2) with m > 2^32, so that n = m(m+2)
    /// exceeds u64::MAX. For such n the CF of sqrt(n) has period exactly 2
    /// (n = (m+1)^2 - 1 gives sqrt(n) = [m; overline(1, 2m)]) and the
    /// step-2 form is (2m, 2m, -1) with gcd(2m, n) = m: a guaranteed hit.
    fn twin_prime_above_u32() -> (u64, u64) {
        let mut m = (1u64 << 32) + 1;
        loop {
            if is_prime_u64(m) && is_prime_u64(m + 2) {
                return (m, m + 2);
            }
            m += 2;
        }
    }

    #[test]
    fn quine_atom_is_self_membered() {
        assert!(quine_atom_fixed());
        let sys = quine_atom_system();
        assert_eq!(sys.class_count(), 1);
    }

    #[test]
    fn bisim_collapses_deterministic_fan_to_quine_atom() {
        // X_0 = {X_1, X_2}, X_1 = {X_3}, X_2 = {X_3}, X_3 = {X_3}.
        // Under set semantics the GFP starts from the total relation and
        // every state sees only the single universal class, so nothing ever
        // splits: the whole deterministic fan collapses to one class, the
        // AFA collapse of an unlabelled deterministic graph to the Quine
        // atom. Separation requires genuinely different membership
        // structure, as in the next test.
        let mut sys = FlatSystem::new(4);
        sys.add_edge(0, 1);
        sys.add_edge(0, 2);
        sys.add_edge(1, 3);
        sys.add_edge(2, 3);
        sys.add_edge(3, 3);
        assert_eq!(sys.class_count(), 1);
    }

    #[test]
    fn bisim_separates_leaf_from_self_loop() {
        // X_0 = {}, X_1 = {X_1}: empty vs Quine atom, not bisimilar.
        let mut sys = FlatSystem::new(2);
        sys.add_edge(1, 1);
        assert_eq!(sys.class_count(), 2);
    }

    #[test]
    fn bisim_two_node_alternation_is_quine_like() {
        // X_0 = {X_1}, X_1 = {X_0}: a 2-cycle; every state's class contains
        // exactly the other's. Under set semantics with one class this
        // collapses: both are bisimilar to each other and form one class
        // whose membership is itself (a second Quine atom presentation).
        let mut sys = FlatSystem::new(2);
        sys.add_edge(0, 1);
        sys.add_edge(1, 0);
        assert_eq!(sys.class_count(), 1);
    }

    #[test]
    fn idempotent_split_55() {
        // 55 = 5 * 11. e_p = (1 mod 5, 0 mod 11): e_p = 11 * (11^-1 mod 5).
        let [zero, e_p, e_q, one] = crt_idempotents(5, 11);
        assert_eq!(zero, 0);
        assert_eq!(one, 1);
        for &e in &[e_p, e_q] {
            assert!(mulmod(e, e, 55) == e, "idempotent fixed point");
            let g = factor_of_nontrivial_idempotent(55, e).expect("strict split");
            assert!(g == 5 || g == 11);
            assert_eq!(g * (55 / g), 55);
        }
        // Trivial idempotents are rejected.
        assert_eq!(factor_of_nontrivial_idempotent(55, 0), None);
        assert_eq!(factor_of_nontrivial_idempotent(55, 1), None);
    }

    #[test]
    fn peirce_lossless_55() {
        let [_, e_p, e_q, _] = crt_idempotents(5, 11);
        assert!(peirce_mu_delta_id(55, e_p, e_q));
        // A non-complementary pair must fail the check.
        assert!(!peirce_mu_delta_id(55, e_p, e_p));
    }

    #[test]
    fn sqrt_one_split_55_and_221() {
        // 55 = 5 * 11: nontrivial roots of unity 21 and 34.
        assert_eq!(mulmod(21, 21, 55), 1);
        assert_eq!(mulmod(34, 34, 55), 1);
        assert_eq!(factor_of_nontrivial_sqrt_one(55, 34), Some(11));
        assert_eq!(factor_of_nontrivial_sqrt_one(55, 21), Some(5));
        // 221 = 13 * 17: root 118, gcd(117, 221) = 13.
        assert_eq!(mulmod(118, 118, 221), 1);
        assert_eq!(factor_of_nontrivial_sqrt_one(221, 118), Some(13));
        // Trivial roots are rejected.
        assert_eq!(factor_of_nontrivial_sqrt_one(55, 1), None);
        assert_eq!(factor_of_nontrivial_sqrt_one(55, 54), None);
    }

    #[test]
    fn sylow_depth_separation_factors_55() {
        let report = sylow_depth_report(55);
        // 1 and -1 are the trivial roots; at least one nontrivial root is
        // separated from both classes.
        assert!(!report.separated_roots.is_empty(), "55 = 5*11 has v2(4)=2 vs v2(10)=1");
        for &r in &report.separated_roots {
            let g = factor_of_nontrivial_sqrt_one(55, r).expect("separated root splits");
            assert!(g == 5 || g == 11);
        }
        let (g, r) = factor_by_bisim_separation(55).expect("factor via GFP separation");
        assert!(g == 5 || g == 11);
        assert_eq!(mulmod(r, r, 55), 1);
    }

    #[test]
    fn sylow_depth_separation_factors_221() {
        let report = sylow_depth_report(221);
        assert!(!report.separated_roots.is_empty(), "221 = 13*17 has v2(12)=2 vs v2(16)=4");
        let (g, _) = factor_by_bisim_separation(221).expect("factor via GFP separation");
        assert!(g == 13 || g == 17);
    }

    #[test]
    fn rho_cycle_ambiguous_form_2021027() {
        // N = 1009 * 2003 = 2021027, D = 4N: principal cycle length 200,
        // ambiguous form (1009, 2018, -994) at the half-period, a = 1009 = p.
        let n: u64 = 2021027;
        let steps = rho_cycle(n).expect("n not a square");
        assert_eq!(steps.len(), 200, "principal rho-cycle length");
        let (g, k, form) = rho_cycle_factor(n).expect("ambiguous form hands over p");
        assert_eq!(g, 1009);
        // Form k carries a = Q_{k-1}; the hit is the form whose
        // a-coefficient is Q_100, the half-period Q value (step 100 in the
        // Q-indexing of the Stark_Resolution verification).
        assert_eq!(k - 1, 100);
        assert_eq!(form, (1009, 2018, -994));
        assert_eq!(g * (n / g), n);
    }

    #[test]
    fn rho_cycle_ambiguous_form_55() {
        // n = 55, D = 220: CF of sqrt(55) has period 4; the form at k = 3 is
        // the ambiguous (5, 10, -6) with a = 5 dividing n.
        let steps = rho_cycle(55).expect("n not a square");
        assert_eq!(steps.len(), 4);
        assert!(steps.iter().all(|s| {
            let (a, b, c) = s.form;
            (b as i128) * (b as i128) - 4 * (a as i128) * (c as i128) == 220
        }), "every form has discriminant exactly 4n");
        let (g, k, form) = rho_cycle_factor(55).expect("ambiguous form");
        assert_eq!(g, 5);
        assert_eq!(k, 3);
        assert_eq!(form, (5, 10, -6));
        assert_eq!(g * (55 / g), 55);
    }

    #[test]
    fn rho_cycle_hits_on_architecture_examples() {
        // Semiprimes whose first principal cycle carries an ambiguous form
        // with a sharing a proper divisor; each hit product-closure verified.
        for n in [15u64, 21, 33, 35, 39, 55, 91, 221] {
            let (g, _, form) =
                rho_cycle_factor(n).unwrap_or_else(|| panic!("rho failed for {n}"));
            assert!(n % g == 0 && 1 < g && g < n, "n={n} g={g}");
            assert_eq!(g * (n / g), n);
            let (a, b, _) = form;
            assert_eq!((b as i128) % (a as i128), 0, "ambiguous form has a | b");
        }
        // n = 65 = 5 * 13 has CF period 1 and no ambiguous-form factor in
        // its first cycle: the case that motivates full SQUFOF's multipliers
        // and square-form second phase on D = 4kn.
        assert_eq!(rho_cycle_factor(65), None);
    }

    fn is_prime(n: u64) -> bool {
        n > 1 && (2..n).all(|d| n % d != 0)
    }

    #[test]
    fn exhaustive_small_semiprimes_rho_verified_hits() {
        // Over every odd semiprime 9..999 with distinct prime factors:
        // whenever the one-cycle ambiguous-form read-off returns a factor,
        // it is a verified proper split. (Universality across all n is a
        // property of full SQUFOF with multipliers, not of one cycle.)
        for n in 9u64..1000 {
            if n % 2 == 0 || is_prime(n) {
                continue;
            }
            let p = (3..n).find(|&d| n % d == 0).unwrap();
            let q = n / p;
            if p == q || !is_prime(q) {
                continue;
            }
            if let Some((g, _, _)) = rho_cycle_factor(n) {
                assert!(n % g == 0 && 1 < g && g < n, "n={n} g={g}");
                assert_eq!(g * (n / g), n);
            }
        }
    }

    #[test]
    fn rho_cycle_rejects_square() {
        assert!(rho_cycle(36).is_none());
    }

    #[test]
    fn belnap_states_are_the_machine_dialect() {
        // The idempotents {0, e_p, e_q, 1} of Z/55Z are Belnap_4 = {N, T, F, B}
        // inside SIXTEEN_3, AREV (invol) is conjugation u <-> -u.
        let [zero, e_p, e_q, one] = crt_idempotents(5, 11);
        let (s0, l0, h0) = belnap_idempotent_state(55, zero).unwrap();
        assert_eq!((s0.four_name().as_str(), l0, h0), ("N", 55, 1));
        let (s1, l1, h1) = belnap_idempotent_state(55, one).unwrap();
        assert_eq!((s1.four_name().as_str(), l1, h1), ("B", 1, 55));
        let (sp, lp, hp) = belnap_idempotent_state(55, e_p).unwrap();
        let (sq, lq, hq) = belnap_idempotent_state(55, e_q).unwrap();
        // Chiral T/F pair, AREV-related: invol swaps exactly these.
        assert_eq!(sp.invol().name(), sq.name());
        assert_ne!(sp.name(), sq.name());
        assert!(sp == belnap_t() || sp == belnap_f());
        // Each nontrivial state holds BOTH lane certificates; they close on n.
        assert_eq!(lp as u128 * hp as u128, 55);
        assert_eq!(lq as u128 * hq as u128, 55);
        // AREV fixes N and B losslessly (the Fix diagonal).
        // (Reg16_3 carries no Debug impl, so compare via its names.)
        assert_eq!(belnap_void().invol().name(), belnap_void().name());
        assert_eq!(belnap_total().invol().name(), belnap_total().name());
        assert_eq!(belnap_t().invol().name(), belnap_f().name());
    }

    #[test]
    fn belnap_roots_of_unity_55_and_221() {
        // u = 2e - 1 transports the states: 1 -> B, -1 -> N, and the
        // nontrivial roots carry complementary certificate pairs.
        for (n, roots) in [(55u64, [21u64, 34u64]), (221, [118u64, 103])] {
            for &u in &roots {
                let (state, lo, hi) = belnap_root_state(n, u).expect("root of unity");
                assert!(state == belnap_t() || state == belnap_f(), "n={n} u={u}");
                assert_eq!(lo as u128 * hi as u128, n as u128, "lane closure n={n} u={u}");
                // AREV: -u carries the invol state with swapped certificates.
                let (neg_state, nlo, nhi) = belnap_root_state(n, n - u).unwrap();
                assert_eq!(neg_state.name(), state.invol().name());
                assert_eq!((nlo, nhi), (hi, lo));
            }
        }
        // Trivial fixed points: 1 -> B, -1 -> N.
        assert_eq!(belnap_root_state(55, 1).unwrap().0.four_name(), "B");
        assert_eq!(belnap_root_state(55, 54).unwrap().0.four_name(), "N");
    }

    #[test]
    fn run_entry_point_reports() {
        // The shared entry point used by both the standalone binary and the
        // main-menu `afa` command.
        let factor = run(&["factor", "2021027"]);
        assert!(factor.contains("1009 × 2003 = 2021027"), "factor report: {factor}");
        assert!(factor.contains("(1009, 2018, -994)"), "ambiguous form: {factor}");
        // The divisor-evidence register in the machine's dialect, matching
        // CombinatoryReentry.divisorEvidence through the Lean bridge.
        let certified = "evidence={ hasN := false, hasT := true, hasF := false, hasB := false }";
        assert!(factor.contains(certified), "evidence register: {factor}");
        let idem_ok = run(&["idem", "55", "11"]);
        assert!(idem_ok.contains(certified), "{idem_ok}");
        // A failed fixed-point candidate stays at N: e = 5 divides 55 but is
        // not idempotent, so hasF would be a false claim.
        let idem_bad = run(&["idem", "55", "5"]);
        assert!(
            idem_bad.contains("evidence={ hasN := true, hasT := false, hasF := false, hasB := false }"),
            "{idem_bad}"
        );
        // The nontrivial roots of unity hold both lane certificates at once:
        // the paradox pole is retained, hasB := true.
        let belnap = run(&["belnap", "55"]);
        assert!(belnap.contains("hasB := true"), "{belnap}");
        assert!(belnap.contains("hasT := true"), "{belnap}");
        let sys = run(&["system", "55"]);
        assert!(sys.contains("class(1)"), "system report: {sys}");
        assert!(sys.contains("separated"), "separation: {sys}");
        let quine = run(&["quine"]);
        assert!(quine.contains("self-membered: true"), "{quine}");
        let rho = run(&["rho", "2021027"]);
        assert!(rho.contains("200 steps"), "{rho}");
        let idem = run(&["idem", "55", "11"]);
        assert!(idem.contains("gcd(e, 55) = 11"), "{idem}");
        let inv = run(&["inv", "221", "118"]);
        assert!(inv.contains("gcd(u - 1, 221) = 13"), "{inv}");
        let peirce = run(&["peirce", "55", "11", "45"]);
        assert!(peirce.contains("μ ∘ δ = id: true"), "{peirce}");
        let help = run(&[]);
        assert!(help.contains("afa factor"), "{help}");
        let bad = run(&["nonsense"]);
        assert!(bad.contains("unknown subcommand"), "{bad}");
    }

    #[test]
    fn sylow_depth_scales_to_million_states() {
        // n = 997 * 1009 = 1005973: phi(n) = 1003968 states materialized
        // exactly; v2(996) = 2 vs v2(1008) = 4 forces separation.
        let n: u64 = 997 * 1009;
        let (sys, us) = inv_sq_system(n);
        assert_eq!(us.len(), 996 * 1008);
        assert_eq!(sys.n, us.len());
        let report = sylow_depth_report(n);
        assert!(!report.separated_roots.is_empty(), "v2 differs, separation forced");
        let (g, _) = factor_by_bisim_separation(n).expect("factor via GFP separation");
        assert!(g == 997 || g == 1009);
        assert_eq!(g * (n / g), n);
    }

    #[test]
    fn arbitrary_input_accepted_huge_n() {
        // No input is refused anywhere. n = 10^12 + 1 = (10^6)^2 + 1 has CF
        // period 1, so the symbolic path answers instantly; the coalgebra
        // path defers with a memory explanation, not a fixed bound.
        let out = run(&["factor", "1000000000001"]);
        assert!(out.contains("symbolic"), "{out}");
        assert!(out.contains("no ambiguous-form factor"), "{out}");
        let sys = run(&["system", "1000000000001"]);
        assert!(sys.contains("materialized"), "{sys}");
    }

    #[test]
    fn arbitrary_precision_factors_above_u64() {
        // A semiprime strictly above u64::MAX, factored by the symbolic
        // rho-cycle: n = m(m+2) with (m, m+2) the first twin-prime pair above
        // 2^32. sqrt(n) = [m; overline(1, 2m)], period 2, and the step-2
        // form (2m, 2m, -1) carries gcd(a, n) = m.
        let (m, q) = twin_prime_above_u32();
        let n = BigUint::from(m) * BigUint::from(q);
        assert!(n.to_u64().is_none(), "n = {n} must exceed u64::MAX");
        let (g, k, form) = rho_factor_big(&n).expect("twin-prime n = m(m+2) hits at step 2");
        assert_eq!(k, 2, "ambiguous form at the period-2 step");
        assert_eq!(g, BigUint::from(m), "gcd(2m, m(m+2)) = m");
        assert_eq!(&g * (&n / &g), n, "product closure");
        assert_eq!(form.0, BigUint::from(2 * m), "a-coefficient is 2m");
        // Through the CLI: the same factorization with evidence register.
        let out = run(&["factor", &n.to_string()]);
        assert!(
            out.contains(&format!("{m} × {q} = {n}")),
            "factor report: {out}"
        );
        assert!(
            out.contains("evidence={ hasN := false, hasT := true, hasF := false, hasB := false }"),
            "evidence register: {out}"
        );
    }

    #[test]
    fn arbitrary_precision_fixed_point_checks() {
        // The idempotent and involution fixed-point splits work at full
        // width: e = p * (p^(q-2) mod q) is 0 mod p and 1 mod q, so
        // gcd(e, n) = p and u = 2e - 1 has gcd(u - 1, n) = q.
        let (p, q) = twin_prime_above_u32();
        let (bp, bq) = (BigUint::from(p), BigUint::from(q));
        let n = &bp * &bq;
        let inv = bp.modpow(&(&bq - 2u32), &bq);
        let e = &bp * inv;
        let g = factor_of_nontrivial_idempotent_big(&n, &e).expect("e is a CRT idempotent");
        assert_eq!(g, bp);
        let u = (&e * 2u32 - 1u32) % &n;
        let h = factor_of_nontrivial_sqrt_one_big(&n, &u).expect("2e - 1 is a root of unity");
        assert_eq!(h, bq);
        // Peirce closure at full width: e2 = 1 - e mod n makes e1 + e2 = 1.
        let e2 = (&n + 1u32 - &e) % &n;
        assert!(peirce_mu_delta_id_big(&n, &e, &e2));
        // Through the CLI: idem at 128-bit width answers in O(1).
        let huge = "340282366920938463463374607431768211457"; // 2^128 + 1
        let idem = run(&["idem", huge, "123456789012345678901234567890123456789"]);
        assert!(idem.contains("does not split"), "{idem}");
        assert!(idem.contains("evidence={ hasN := true"), "{idem}");
    }

    #[test]
    fn arbitrary_input_beyond_u64_accepted_everywhere() {
        // Enumeration subcommands accept any input and state the physics.
        let huge = "340282366920938463463374607431768211457"; // 2^128 + 1
        let sys = run(&["system", huge]);
        assert!(sys.contains("cannot be"), "{sys}");
        assert!(!sys.contains("usage"), "{sys}");
        let bel = run(&["belnap", huge]);
        assert!(bel.contains("cannot"), "{bel}");
        assert!(!bel.contains("usage"), "{bel}");
        // The rho display walks the cycle at full width; 2^128 + 1 is odd
        // and non-square, so the walk starts (period length is the physics
        // of sqrt(2^128 + 1), not a policy).
        let rho = run(&["rho", huge]);
        assert!(rho.contains("rho-cycle of discriminant") || rho.contains("no cycle"), "{rho}");
    }

    #[test]
    fn memory_policy_tracks_physics() {
        assert!(can_materialize(55));
        assert!(can_materialize(2021027));
        assert!(!can_materialize(u64::MAX / 1000));
    }

    #[test]
    fn powmod_sanity() {
        // 7^2 = 49, 7^4 = 36, 7^8 = 31 (mod 55); ord(7) | 20 so 7^128 = 7^8.
        assert_eq!(powmod(7, 8, 55), 31);
        assert_eq!(powmod(7, 128, 55), 31);
        assert_eq!(powmod(2, 10, 1000), 1024 % 1000);
        assert_eq!(powmod(3, 0, 7), 1);
    }
}
