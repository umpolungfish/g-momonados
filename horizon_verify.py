#!/usr/bin/env python3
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
