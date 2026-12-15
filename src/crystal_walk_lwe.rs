//! crystal_walk_lwe.rs: guided crystal walk over LWE secret coordinates.
//!
//! The walk assigns secret coordinates one at a time in crystal tensor
//! order (coordinate 0 is the most significant axis, values -1, 0, +1 in
//! axis order 0, 1, 2). Partial row sums are maintained incrementally.
//! After each assignment, every row interval [partial - R, partial + R]
//! (R = sum of |A_ij| over unassigned columns) must still contain a
//! value congruent to b_i - e (mod q) for some error e in [-2, 2];
//! otherwise the subtree is pruned. This is the meetT accumulator in
//! interval form: a row whose interval misses every target residue is
//! the {F} state, all other rows remain candidates.
//!
//! Instances are generated deterministically in-module (splitmix64):
//! negacyclic ring blocks of size 256 when both dimensions are
//! multiples of 256, uniform entries otherwise. The generated secret
//! and error are used only for the final exact-match report; the walk
//! never reads them.

use alloc::format;
use alloc::string::String;
use alloc::vec::Vec;
use std::time::Instant;

const Q: i64 = 3329;

struct SplitMix64(u64);

impl SplitMix64 {
    fn next_u64(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9e37_79b9_7f4a_7c15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xbf58_476d_1ce4_e5b9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94d0_49bb_1331_11eb);
        z ^ (z >> 31)
    }
    fn below(&mut self, n: u64) -> u64 {
        self.next_u64() % n
    }
}

struct Instance {
    a: Vec<i64>,      // row-major m x d, entries in [0, q)
    b: Vec<i64>,      // length m, entries in [0, q)
    s_true: Vec<i64>,
    e_true: Vec<i64>,
}

fn gen_instance(seed: u64, m: usize, d: usize) -> Instance {
    let mut rng = SplitMix64(seed ^ 0x4c57_455f_5741_4c4b);
    let mut a = vec![0i64; m * d];
    if d % 256 == 0 && m % 256 == 0 {
        for br in 0..m / 256 {
            for bc in 0..d / 256 {
                let mut col: Vec<i64> = (0..256).map(|_| rng.below(Q as u64) as i64).collect();
                for j in 0..256 {
                    for i in 0..256 {
                        a[(br * 256 + i) * d + bc * 256 + j] = col[i];
                    }
                    let last = col[255];
                    for i in (1..256).rev() {
                        col[i] = col[i - 1];
                    }
                    col[0] = (Q - last) % Q;
                }
            }
        }
    } else {
        for x in a.iter_mut() {
            *x = rng.below(Q as u64) as i64;
        }
    }
    let s_true: Vec<i64> = (0..d).map(|_| rng.below(3) as i64 - 1).collect();
    let mut e_true: Vec<i64> = (0..m)
        .map(|_| match rng.below(4) {
            0 => -1,
            3 => 1,
            _ => 0,
        })
        .collect();
    if m > 3 {
        e_true[0] = -2;
    }
    if m > 24 {
        e_true[m / 2] = 2;
    }
    let mut b = vec![0i64; m];
    for i in 0..m {
        let mut acc: i64 = e_true[i];
        for j in 0..d {
            acc += a[i * d + j] * s_true[j];
        }
        b[i] = acc.rem_euclid(Q);
    }
    Instance { a, b, s_true, e_true }
}

struct Walk {
    a: Vec<i64>,
    b: Vec<i64>,
    targets: Vec<[i64; 5]>,   // per row: (b_i - e) mod q for e in -2..=2
    suffix_abs: Vec<i64>,     // row-major m x (d+1): R_i(k)
    partial: Vec<i64>,
    current: Vec<i64>,
    m: usize,
    d: usize,
    budget: u64,
    visited: u64,
    pruned_by_depth: Vec<u64>,
    max_depth: usize,
    exhausted: bool,
    found: Option<Vec<i64>>,
}

impl Walk {
    fn interval_ok(&self, depth: usize) -> bool {
        let width_needed = Q - 1;
        for i in 0..self.m {
            let r = self.suffix_abs[i * (self.d + 1) + depth];
            if 2 * r >= width_needed {
                continue; // interval covers every residue class
            }
            let lo = self.partial[i] - r;
            let hi = self.partial[i] + r;
            let span = hi - lo;
            let base = lo.rem_euclid(Q);
            let mut ok = false;
            for &t in &self.targets[i] {
                let dist = (t - base).rem_euclid(Q);
                if dist <= span {
                    ok = true;
                    break;
                }
            }
            if !ok {
                return false;
            }
        }
        true
    }

    fn dfs(&mut self, depth: usize) {
        if self.exhausted {
            return;
        }
        if depth == self.d {
            // Full assignment: exact centered residual check.
            for i in 0..self.m {
                let e = (self.b[i] - self.partial[i]).rem_euclid(Q);
                let ec = if e > Q / 2 { e - Q } else { e };
                if ec.abs() > 2 {
                    return;
                }
            }
            if self.found.is_none() {
                self.found = Some(self.current.clone());
            }
            return;
        }
        for v in [-1i64, 0, 1] {
            if self.visited >= self.budget {
                self.exhausted = true;
                return;
            }
            self.visited += 1;
            if depth + 1 > self.max_depth {
                self.max_depth = depth + 1;
            }
            self.current[depth] = v;
            for i in 0..self.m {
                self.partial[i] += self.a[i * self.d + depth] * v;
            }
            if depth + 1 == self.d || self.interval_ok(depth + 1) {
                self.dfs(depth + 1);
            } else {
                self.pruned_by_depth[depth + 1] += 1;
            }
            for i in 0..self.m {
                self.partial[i] -= self.a[i * self.d + depth] * v;
            }
            if self.exhausted {
                return;
            }
        }
    }
}

/// Run the guided crystal walk. `seed` selects the generated instance.
pub fn run(seed: u64, d: usize, m: usize, budget: u64) -> String {
    let started = Instant::now();
    let inst = gen_instance(seed, m, d);
    let mut targets = Vec::with_capacity(m);
    for i in 0..m {
        let bi = inst.b[i];
        targets.push([
            (bi + 2).rem_euclid(Q),
            (bi + 1).rem_euclid(Q),
            bi,
            (bi - 1).rem_euclid(Q),
            (bi - 2).rem_euclid(Q),
        ]);
    }
    let mut suffix_abs = vec![0i64; m * (d + 1)];
    for i in 0..m {
        let mut acc: i64 = 0;
        for k in (0..d).rev() {
            acc += inst.a[i * d + k].abs();
            suffix_abs[i * (d + 1) + k] = acc;
        }
    }
    let mut walk = Walk {
        a: inst.a.clone(),
        b: inst.b.clone(),
        targets,
        suffix_abs,
        partial: vec![0i64; m],
        current: vec![0i64; d],
        m,
        d,
        budget,
        visited: 0,
        pruned_by_depth: vec![0u64; d + 1],
        max_depth: 0,
        exhausted: false,
        found: None,
    };
    walk.dfs(0);
    let elapsed = started.elapsed().as_secs_f64();
    let pruned_total: u64 = walk.pruned_by_depth.iter().sum();
    let mut out = format!(
        "lwe_crystal_walk: d={d} m={m} seed={seed} budget={budget}\n\
         \x20 visited={} pruned={pruned_total} max_depth={} exhausted={} complete_found={} elapsed_secs={elapsed:.2}",
        walk.visited,
        walk.max_depth,
        walk.exhausted,
        walk.found.is_some(),
    );
    let prune_depths: Vec<String> = walk
        .pruned_by_depth
        .iter()
        .enumerate()
        .filter(|(_, &c)| c > 0)
        .map(|(depth, c)| format!("{depth}:{c}"))
        .collect();
    out.push_str(&format!("\n\x20 prune_depths(depth:count)={prune_depths:?}"));
    if let Some(found) = &walk.found {
        out.push_str(&format!(
            "\n\x20 found_exact_match_s={} found_exact_match_e={}",
            found == &inst.s_true,
            {
                let mut e_ok = true;
                for i in 0..m {
                    let mut acc = 0i64;
                    for j in 0..d {
                        acc += inst.a[i * d + j] * found[j];
                    }
                    let e = (inst.b[i] - acc).rem_euclid(Q);
                    let ec = if e > Q / 2 { e - Q } else { e };
                    e_ok &= ec == inst.e_true[i];
                }
                e_ok
            }
        ));
    }
    out
}
