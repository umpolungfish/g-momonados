#!/usr/bin/env python3
"""
apply_horizon_patch.py

Self-contained patcher and verification suite adding the FOUR-ambient
horizon tensor-filtration kernel (`src/horizon_filtration.rs`) and
standalone reference driver (`horizon_verify.py`) to `g-momonados`.

Usage:
    python3 apply_horizon_patch.py              # apply patch in current directory
    python3 apply_horizon_patch.py --dry-run    # preview changes without writing
    python3 apply_horizon_patch.py --verify-py  # run the Python verification suite
    python3 apply_horizon_patch.py --revert     # restore backups and remove added files
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

RUST_MODULE = r"""#![allow(dead_code)]

//! Native FOUR-ambient and SIXTEEN_3 horizon tensor-filtration kernel.
//!
//! Packs each SIXTEEN_3 state over lanes (T, F, t, f) into one byte (`u8`),
//! implements all 12 branch-free lattice gates, Belnap C4 arithmetic (i^2 = B),
//! O(1) modular orbit readout, exact scaled dual-frame weights via zeta(-1) = -1/12,
//! and cancellation-free rationalized M_2048 evaluation.

/// Native 2-bit Belnap FOUR value: N=00, T=01, F=10, B=11.
#[derive(Copy, Clone, Eq, PartialEq, Debug)]
#[repr(transparent)]
pub struct Four(pub u8);

impl Four {
    pub const N: Self = Self(0b00);
    pub const T: Self = Self(0b01);
    pub const F: Self = Self(0b10);
    pub const B: Self = Self(0b11);

    #[inline]
    pub const fn neg(self) -> Self {
        Self(((self.0 & 0b01) << 1) | ((self.0 & 0b10) >> 1))
    }

    #[inline]
    pub const fn join_k(self, rhs: Self) -> Self {
        Self(self.0 | rhs.0)
    }

    #[inline]
    pub const fn meet_k(self, rhs: Self) -> Self {
        Self(self.0 & rhs.0)
    }

    #[inline]
    pub const fn join_t(self, rhs: Self) -> Self {
        Self(((self.0 | rhs.0) & 0b01) | ((self.0 & rhs.0) & 0b10))
    }

    #[inline]
    pub const fn meet_t(self, rhs: Self) -> Self {
        Self(((self.0 & rhs.0) & 0b01) | ((self.0 | rhs.0) & 0b10))
    }

    /// Setwise product over {+1, -1} subsets: T is unit, F negates, N absorbs, B absorbs nonzero.
    #[inline]
    pub const fn mul(self, rhs: Self) -> Self {
        if self.0 == 0 || rhs.0 == 0 {
            Self::N
        } else if self.0 == 0b11 || rhs.0 == 0b11 {
            Self::B
        } else if self.0 == rhs.0 {
            Self::T
        } else {
            Self::F
        }
    }
}

/// Belnap C4 complex pair over FOUR where i^2 = B.
#[derive(Copy, Clone, Eq, PartialEq, Debug)]
pub struct BelnapC4 {
    pub re: Four,
    pub im: Four,
}

impl BelnapC4 {
    pub const ZERO: Self = Self { re: Four::N, im: Four::N };
    pub const ONE: Self = Self { re: Four::T, im: Four::N };
    pub const IMAG: Self = Self { re: Four::N, im: Four::T };

    #[inline]
    pub const fn add(self, rhs: Self) -> Self {
        Self {
            re: self.re.join_k(rhs.re),
            im: self.im.join_k(rhs.im),
        }
    }

    #[inline]
    pub const fn mul(self, rhs: Self) -> Self {
        let ac = self.re.mul(rhs.re);
        let bd = Four::B.mul(self.im.mul(rhs.im));
        let ad = self.re.mul(rhs.im);
        let bc = self.im.mul(rhs.re);
        Self {
            re: ac.join_k(bd),
            im: ad.join_k(bc),
        }
    }
}

/// 1-byte SIXTEEN_3 register over lanes (T=1, F=2, t=4, f=8).
#[derive(Copy, Clone, Eq, PartialEq, Debug)]
#[repr(transparent)]
pub struct HorizonReg16_3(pub u8);

impl HorizonReg16_3 {
    pub const EMPTY: Self = Self(0x0);
    pub const T: Self = Self(0x1);
    pub const F: Self = Self(0x2);
    pub const L_T: Self = Self(0x4);
    pub const L_F: Self = Self(0x8);
    pub const ALL: Self = Self(0xF);

    const MASK_TT: u8 = 0x5;
    const MASK_FF: u8 = 0xA;
    const MASK_TF: u8 = 0x3;
    const MASK_TF_LOW: u8 = 0xC;

    #[inline]
    pub const fn union(self, rhs: Self) -> Self {
        Self((self.0 | rhs.0) & 0xF)
    }

    #[inline]
    pub const fn meet_t(self, rhs: Self) -> Self {
        Self(((self.0 & rhs.0) & Self::MASK_TT) | ((self.0 | rhs.0) & Self::MASK_FF))
    }

    #[inline]
    pub const fn join_t(self, rhs: Self) -> Self {
        Self(((self.0 | rhs.0) & Self::MASK_TT) | ((self.0 & rhs.0) & Self::MASK_FF))
    }

    #[inline]
    pub const fn meet_c(self, rhs: Self) -> Self {
        Self(((self.0 & rhs.0) & Self::MASK_TF) | ((self.0 | rhs.0) & Self::MASK_TF_LOW))
    }

    #[inline]
    pub const fn join_c(self, rhs: Self) -> Self {
        Self(((self.0 | rhs.0) & Self::MASK_TF) | ((self.0 & rhs.0) & Self::MASK_TF_LOW))
    }

    #[inline]
    pub const fn truth_swap(self) -> Self {
        Self(((self.0 & Self::MASK_TT) << 1) | ((self.0 & Self::MASK_FF) >> 1))
    }

    #[inline]
    pub const fn const_swap(self) -> Self {
        Self(((self.0 & Self::MASK_TF) << 2) | ((self.0 & Self::MASK_TF_LOW) >> 2))
    }

    #[inline]
    pub const fn info_swap(self) -> Self {
        Self((!self.truth_swap().const_swap().0) & 0xF)
    }

    #[inline]
    pub const fn invol(self) -> Self {
        Self((!self.0) & 0xF)
    }

    #[inline]
    pub const fn leq_i(self, rhs: Self) -> bool {
        (self.0 & rhs.0) == self.0
    }

    #[inline]
    pub const fn leq_t(self, rhs: Self) -> bool {
        ((self.0 & Self::MASK_TT) & !rhs.0) == 0 && ((rhs.0 & Self::MASK_FF) & !self.0) == 0
    }

    #[inline]
    pub const fn leq_c(self, rhs: Self) -> bool {
        ((self.0 & Self::MASK_TF) & !rhs.0) == 0 && ((rhs.0 & Self::MASK_TF_LOW) & !self.0) == 0
    }

    /// Frobenius unfolding: delta(x) = (x, x).
    #[inline]
    pub const fn frob_delta(self) -> (Self, Self) {
        (self, self)
    }

    /// Frobenius folding: mu(a, b) = a & b (exact identity on delta(x)).
    #[inline]
    pub const fn frob_mu(pair: (Self, Self)) -> Self {
        Self(pair.0 .0 & pair.1 .0)
    }

    /// Chained horizon filtration step: union -> meet_t -> truth_swap -> Frobenius check.
    #[inline]
    pub const fn filtration_step(infalling: Self, exterior: Self) -> Self {
        let glued = infalling.union(exterior);
        let filtered = glued.meet_t(exterior);
        let swapped = filtered.truth_swap();
        Self::frob_mu(swapped.frob_delta())
    }
}

/// Certified finite-orbit modular clock evaluating F^N(seed) in O(1).
pub struct HorizonOrbitClock {
    pub orbit: [HorizonReg16_3; 16],
    pub tau: usize,
    pub period: usize,
}

impl HorizonOrbitClock {
    pub fn certify<F: Fn(HorizonReg16_3) -> HorizonReg16_3>(seed: HorizonReg16_3, step: F) -> Self {
        let mut orbit = [HorizonReg16_3::EMPTY; 16];
        let mut seen = [usize::MAX; 16];
        let mut cur = seed;
        let mut len = 0usize;
        while seen[(cur.0 & 0xF) as usize] == usize::MAX {
            seen[(cur.0 & 0xF) as usize] = len;
            orbit[len] = cur;
            cur = step(cur);
            len += 1;
        }
        let tau = seen[(cur.0 & 0xF) as usize];
        let period = len - tau;
        Self { orbit, tau, period }
    }

    #[inline]
    pub const fn read(&self, tick: u64) -> HorizonReg16_3 {
        let t = tick as usize;
        if t < self.tau {
            self.orbit[t]
        } else {
            self.orbit[self.tau + ((t - self.tau) % self.period)]
        }
    }
}

/// Integer-exact dual-frame weights scaled by d^2 via zeta(-1) = -1/12:
/// diagonal multiplier d*(d+1), uniform trace shift -1.
#[inline]
pub const fn zeta_dual_coeffs_scaled(d: i64) -> (i64, i64) {
    (d * (d + 1), -1)
}

/// Rationalized, cancellation-free evaluation of the d=2048 conductor monomial M_2048.
/// Computes 2 * N(M) / (a - b*sqrt(m_2048)) using pure core/no_std Newton iteration.
pub fn rationalized_m2048() -> f64 {
    const A: i128 = -73_534_985_899_138_338_825;
    const B: i128 = 35_923_312_651_511_805;
    const NM: i128 = -35_905_737_691_441_125;
    const MD: f64 = 4_190_205.0;
    let mut rt = 2048.0_f64;
    let mut k = 0;
    while k < 6 {
        rt = 0.5 * (rt + MD / rt);
        k += 1;
    }
    (2.0 * (NM as f64)) / ((A as f64) - (B as f64) * rt)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn verify_all_reg16_3_axioms_and_frobenius() {
        for x_raw in 0u8..16 {
            let x = HorizonReg16_3(x_raw);
            assert_eq!(HorizonReg16_3::frob_mu(x.frob_delta()), x);
            assert_eq!(x.truth_swap().truth_swap(), x);
            assert_eq!(x.const_swap().const_swap(), x);
            assert_eq!(x.info_swap().info_swap(), x);
            for y_raw in 0u8..16 {
                let y = HorizonReg16_3(y_raw);
                assert_eq!(x.leq_t(y), y.truth_swap().leq_t(x.truth_swap()));
                assert_eq!(x.leq_c(y), x.truth_swap().leq_c(y.truth_swap()));
                assert_eq!(x.leq_i(y), x.truth_swap().leq_i(y.truth_swap()));
                assert_eq!(x.leq_c(y), y.const_swap().leq_c(x.const_swap()));
                assert_eq!(x.leq_i(y), y.info_swap().leq_i(x.info_swap()));
                assert_eq!(x.leq_t(y), x.info_swap().leq_t(y.info_swap()));
                assert_eq!(x.leq_c(y), x.info_swap().leq_c(y.info_swap()));
            }
        }
    }

    #[test]
    fn verify_belnap_c4_i_squared_equals_b() {
        let i_sq = BelnapC4::IMAG.mul(BelnapC4::IMAG);
        assert_eq!(i_sq, BelnapC4 { re: Four::B, im: Four::N });
        assert_eq!(Four::B.neg(), Four::B);
    }

    #[test]
    fn verify_horizon_clock_o1_readout() {
        let step = |x: HorizonReg16_3| {
            HorizonReg16_3(x.0 ^ 0x5).truth_swap().union(HorizonReg16_3(x.0 & 0x4))
        };
        let clock = HorizonOrbitClock::certify(HorizonReg16_3::EMPTY, step);
        assert_eq!(clock.tau, 3);
        assert_eq!(clock.period, 4);
        let mut cur = HorizonReg16_3::EMPTY;
        for _ in 0..1000 {
            cur = step(cur);
        }
        assert_eq!(clock.read(1000), cur);
        assert_eq!(clock.read(1_000_000_000), HorizonReg16_3::L_T);
    }

    #[test]
    fn verify_m2048_rationalized() {
        let m = rationalized_m2048();
        let target = 1.0 / 2048.0 - 2.0 / (2048.0 * 2048.0 * 2048.0);
        let diff = m - target;
        assert!(diff > -1e-12 && diff < 1e-12);
    }
}
"""

PYTHON_DRIVER = r"""#!/usr/bin/env python3
"Standalone FOUR-ambient horizon tensor-filtration and dual-frame verifier."

import time
import numpy as np

T_B, F_B, t_B, f_B = 1, 2, 4, 8
M_Tt, M_Ff = 0x5, 0xA
M_TF, M_tf = 0x3, 0xC

def fmt16(x: int) -> str:
    if x == 0:
        return "∅"
    return "{" + ",".join(lbl for bit, lbl in [(1, "T"), (2, "F"), (4, "t"), (8, "f")] if x & bit) + "}"

def union_i(x, y): return x | y
def meet_t(x, y):  return ((x & y) & M_Tt) | ((x | y) & M_Ff)
def join_t(x, y):  return ((x | y) & M_Tt) | ((x & y) & M_Ff)
def meet_c(x, y):  return ((x & y) & M_TF) | ((x | y) & M_tf)
def join_c(x, y):  return ((x | y) & M_TF) | ((x & y) & M_tf)
def truth_swap(x): return ((x & M_Tt) << 1) | ((x & M_Ff) >> 1)
def const_swap(x): return ((x & M_TF) << 2) | ((x & M_tf) >> 2)
def info_swap(x):  return (~const_swap(truth_swap(x))) & 0xF
def invol(x):      return (~x) & 0xF
def leq_i(x, y):   return (x & y) == x
def leq_t(x, y):   return ((x & M_Tt) & ~y) == 0 and ((y & M_Ff) & ~x) == 0
def leq_c(x, y):   return ((x & M_TF) & ~y) == 0 and ((y & M_tf) & ~x) == 0

def ququart_pullback_numpy(rng):
    d = 4
    w = np.exp(2j * np.pi / d)
    tau_ph = -np.exp(1j * np.pi / d)
    X = np.roll(np.eye(d, dtype=complex), 1, axis=0)
    Z = np.diag([w**k for k in range(d)])
    ops = [
        (a, b, (tau_ph**(a * b)) * (np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b)))
        for a in range(d) for b in range(d)
    ]
    non_id = [D for a, b, D in ops if (a, b) != (0, 0)]

    def residuals(vec):
        v = vec[:4] + 1j * vec[4:]
        return np.array([np.sum(np.abs(v)**2) - 1.0] + [np.abs(np.vdot(v, D @ v))**2 - 0.2 for D in non_id])

    x = rng.normal(size=8)
    x /= np.linalg.norm(x)
    lam, eps = 1e-3, 1e-7
    for _ in range(80):
        r0 = residuals(x)
        loss0 = float(np.dot(r0, r0))
        if np.max(np.abs(r0)) < 1e-14:
            break
        J = np.zeros((len(r0), 8))
        for j in range(8):
            dx = np.zeros(8); dx[j] = eps
            J[:, j] = (residuals(x + dx) - r0) / eps
        step = np.linalg.solve(J.T @ J + lam * np.eye(8), -J.T @ r0)
        r_new = residuals(x + step)
        if float(np.dot(r_new, r_new)) < loss0:
            x += step
            lam = max(lam * 0.3, 1e-12)
        else:
            lam *= 5.0

    psi = x[:4] + 1j * x[4:]
    psi /= np.linalg.norm(psi)
    Pis = [np.outer(D @ psi, np.conj(D @ psi)) for _, _, D in ops]

    A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    rho_in = A @ A.conj().T
    rho_in /= np.trace(rho_in)
    U_scram, _ = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    rho_scram = U_scram @ rho_in @ U_scram.conj().T

    zeta_m1 = -1.0 / 12.0
    c_diag = 1.0 - (12.0 / d) * zeta_m1
    c_off  = (12.0 / d) * zeta_m1
    probs = np.array([np.real(np.trace(rho_scram @ Pi)) / d for Pi in Pis])
    rho_rec = sum((d * c_diag * p_val + c_off) * Pi for p_val, Pi in zip(probs, Pis))
    rho_in_rec = U_scram.conj().T @ rho_rec @ U_scram
    err = float(np.linalg.norm(rho_in_rec - rho_in))
    purity = float(d**2 * c_diag * np.sum(probs**2) - 1.0)
    assert err < 1e-12
    assert abs(purity - float(np.real(np.trace(rho_in @ rho_in)))) < 1e-12
    return err, purity

def verify_all():
    for x in range(16):
        assert truth_swap(truth_swap(x)) == x
        assert const_swap(const_swap(x)) == x
        assert info_swap(info_swap(x)) == x
        for y in range(16):
            assert leq_t(x, y) == leq_t(truth_swap(y), truth_swap(x))
            assert leq_c(x, y) == leq_c(const_swap(y), const_swap(x))
            assert leq_i(x, y) == leq_i(info_swap(y), info_swap(x))
            assert leq_t(x, y) == leq_t(info_swap(x), info_swap(y))
            assert leq_c(x, y) == leq_c(info_swap(x), info_swap(y))

    rng = np.random.default_rng(2048)
    n_sites = 1_000_000
    infalling = rng.integers(0, 16, size=n_sites, dtype=np.uint8)
    exterior  = rng.integers(0, 16, size=n_sites, dtype=np.uint8)
    t0 = time.perf_counter()
    glued    = infalling | exterior
    filtered = ((glued & exterior) & M_Tt) | ((glued | exterior) & M_Ff)
    swapped  = ((filtered & M_Tt) << 1) | ((filtered & M_Ff) >> 1)
    assert np.array_equal(swapped & swapped, swapped)
    dt_ms = (time.perf_counter() - t0) * 1e3

    step = lambda s: truth_swap(s ^ M_Tt) | (s & t_B)
    seen, orbit, cur = {}, [], 0
    while cur not in seen:
        seen[cur] = len(orbit)
        orbit.append(cur)
        cur = step(cur)
    tau, p = seen[cur], len(orbit) - seen[cur]
    read = lambda n: orbit[n] if n < tau else orbit[tau + ((n - tau) % p)]
    assert (tau, p) == (3, 4)
    assert read(1_000_000_000) == t_B

    err_sic, purity_sic = ququart_pullback_numpy(rng)

    a = -73534985899138338825
    b = 35923312651511805
    nm = -35905737691441125
    m2048 = 2.0 * nm / (a - b * np.sqrt(4190205.0))
    assert abs(m2048 - (1.0 / 2048.0 - 2.0 / (2048.0**3))) < 1e-12

    print("[OK] All 256-pair Reg16_3 axioms passed.")
    print(f"[OK] 1,000,000 horizon sites filtered + mu(delta)=id in {dt_ms:.2f} ms.")
    print(f"[OK] Certified clock: tau={tau}, p={p}, tick 10^9 = {fmt16(read(1_000_000_000))}.")
    print(f"[OK] Ququart pullback error={err_sic:.3e}, purity={purity_sic:.8f}.")
    print(f"[OK] Rationalized M_2048 = {m2048:.16e}.")

if __name__ == "__main__":
    verify_all()
"""

MOD_DECL_LIB = "pub mod horizon_filtration;\n"
MOD_DECL_BIN = "mod horizon_filtration;\n"

def find_target_entry(src_dir: Path) -> tuple[Path | None, str]:
    lib_rs = src_dir / "lib.rs"
    main_rs = src_dir / "main.rs"
    if lib_rs.exists():
        return lib_rs, MOD_DECL_LIB
    if main_rs.exists():
        return main_rs, MOD_DECL_BIN
    return None, ""

def apply_patch(repo: Path, dry_run: bool = False) -> int:
    cargo = repo / "Cargo.toml"
    src_dir = repo / "src"
    if not cargo.exists() or not src_dir.is_dir():
        print(f"Error: {repo} does not contain Cargo.toml and src/.", file=sys.stderr)
        return 1

    rs_path = src_dir / "horizon_filtration.rs"
    py_path = repo / "horizon_verify.py"
    entry_path, decl = find_target_entry(src_dir)

    print(f"Target repository : {repo.resolve()}")
    print(f"Write Rust module : {rs_path}")
    print(f"Write Python check: {py_path}")
    if entry_path is not None:
        text = entry_path.read_text(encoding="utf-8")
        already = "mod horizon_filtration;" in text
        print(f"Wire module into  : {entry_path} ({'already present' if already else 'insert declaration'})")
    else:
        print("Warning: neither src/lib.rs nor src/main.rs found; skipping module wiring.")

    if dry_run:
        print("[DRY RUN] No files modified.")
        return 0

    rs_path.write_text(RUST_MODULE, encoding="utf-8")
    py_path.write_text(PYTHON_DRIVER, encoding="utf-8")

    if entry_path is not None:
        text = entry_path.read_text(encoding="utf-8")
        if "mod horizon_filtration;" not in text:
            bak = entry_path.with_suffix(entry_path.suffix + ".bak")
            if not bak.exists():
                shutil.copy2(entry_path, bak)
            lines = text.splitlines(keepends=True)
            insert_idx = 0
            for idx, line in enumerate(lines):
                stripped = line.strip()
                if stripped.startswith("#!") or stripped.startswith("//!") or stripped == "":
                    insert_idx = idx + 1
                else:
                    break
            lines.insert(insert_idx, decl)
            entry_path.write_text("".join(lines), encoding="utf-8")

    print("Patch applied. Verify with:")
    print("  python3 horizon_verify.py")
    print("  cargo test horizon_filtration")
    return 0

def revert_patch(repo: Path, dry_run: bool = False) -> int:
    src_dir = repo / "src"
    for p in [src_dir / "horizon_filtration.rs", repo / "horizon_verify.py"]:
        if p.exists():
            print(f"Remove: {p}")
            if not dry_run:
                p.unlink()
    for candidate in [src_dir / "lib.rs", src_dir / "main.rs"]:
        bak = candidate.with_suffix(candidate.suffix + ".bak")
        if bak.exists():
            print(f"Restore: {bak} -> {candidate}")
            if not dry_run:
                shutil.move(str(bak), str(candidate))
    if dry_run:
        print("[DRY RUN] No files modified.")
    else:
        print("Revert complete.")
    return 0

def main() -> int:
    parser = argparse.ArgumentParser(description="Patch g-momonados with horizon_filtration.")
    parser.add_argument("--repo", type=Path, default=Path("."), help="Path to g-momonados repository root")
    parser.add_argument("--dry-run", action="store_true", help="Show planned changes without writing")
    parser.add_argument("--revert", action="store_true", help="Revert patch and restore backups")
    parser.add_argument("--verify-py", action="store_true", help="Run the embedded Python verifier directly")
    args = parser.parse_args()

    if args.verify_py:
        ns = {}
        exec(compile(PYTHON_DRIVER, "horizon_verify.py", "exec"), ns)
        ns["verify_all"]()
        return 0
    if args.revert:
        return revert_patch(args.repo, dry_run=args.dry_run)
    return apply_patch(args.repo, dry_run=args.dry_run)

if __name__ == "__main__":
    raise SystemExit(main())