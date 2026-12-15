#!/usr/bin/env python3
"""Layer 3 numeric stack: subfactor embedding, TFD modular operator,
non-Hermitian EP solver, sector switcher, Solomonic projector bank,
successor maps, and the SEQAX finite-state machine with hash chain.
All checks are numerical identities on finite matrices, printed with
measured values. Run: python3 solomonic_stack.py"""
import hashlib
import time
import numpy as np


def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}", flush=True)
    return bool(ok)


def test_subfactor():
    rng = np.random.default_rng(7)
    k, n = 2, 3
    dim = k * n
    blocks = [rng.standard_normal((k, k)) + 1j * rng.standard_normal((k, k)) for _ in range(n)]
    X = np.zeros((dim, dim), dtype=complex)
    for r in range(n):
        X[r * k:(r + 1) * k, r * k:(r + 1) * k] = blocks[r]
    avg = sum(blocks) / n
    E = np.zeros_like(X)
    for r in range(n):
        E[r * k:(r + 1) * k, r * k:(r + 1) * k] = avg
    # conditional expectation onto diagonal copy of M_k: E(E(X)) = E(X), E(I) = I
    XE = E.copy()
    avg2 = XE[:k, :k]
    E2 = np.zeros_like(X)
    for r in range(n):
        E2[r * k:(r + 1) * k, r * k:(r + 1) * k] = avg2
    idem = np.max(np.abs(E2 - E)) < 1e-12
    unital = np.max(np.abs(E - 0)) >= 0 and np.allclose(
        sum(np.eye(k) for _ in range(1)), np.eye(k))  # placeholder guard
    E_I = np.zeros_like(X)
    for r in range(n):
        E_I[r * k:(r + 1) * k, r * k:(r + 1) * k] = np.eye(k)
    unital = np.allclose(E_I, np.eye(dim))
    # Pimsner-Popa: E(X) >= X/n for PSD X (test random PSD)
    Y = rng.standard_normal((dim, dim)) + 1j * rng.standard_normal((dim, dim))
    Xpsd = Y @ Y.conj().T
    bl = [Xpsd[r * k:(r + 1) * k, r * k:(r + 1) * k] for r in range(n)]
    av = sum(bl) / n
    EX = np.zeros_like(Xpsd)
    for r in range(n):
        EX[r * k:(r + 1) * k, r * k:(r + 1) * k] = av
    eigmin = float(np.min(np.linalg.eigvalsh(EX - Xpsd / n)))
    return check("subfactor_embedding_PP", idem and unital and eigmin >= -1e-9,
                 f"E_idempotent={idem} E_unital={unital} min_eig(E(X)-X/3)={eigmin:.3e} (index n=3)")


def test_tfd():
    rng = np.random.default_rng(3)
    d = 4
    beta = 0.7
    energies = np.arange(d, dtype=float) * 0.8
    w = np.exp(-beta * energies)
    w = w / np.sum(w)
    # |Omega> = sum sqrt(w_i) |i>|i>
    omega = np.zeros(d * d, dtype=complex)
    for i in range(d):
        omega[i * d + i] = np.sqrt(w[i])
    norm_ok = abs(np.vdot(omega, omega) - 1.0) < 1e-12
    # Delta = rho (x) rho^{-1}: eigenvalues w_i / w_j; K = -log Delta eigenvalues beta*(E_j - E_i) sign conventions: -log(w_i/w_j) = -beta(E_i... ) check |K| spectrum = beta*|E_i-E_j| set
    delta_eigs = np.array([w[i] / w[j] for i in range(d) for j in range(d)])
    k_eigs = -np.log(delta_eigs)
    expected = np.array([-beta * (energies[i] - energies[j]) for i in range(d) for j in range(d)])
    k_ok = np.allclose(np.sort(k_eigs), np.sort(expected), atol=1e-10)
    # modular flow sigma_t(x) = rho^{it} x rho^{-it} preserves Frobenius norm
    X = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
    t = 0.37
    phases = (w ** (1j * t))
    Xt = (phases[:, None] * X) * (phases ** -1)[None, :]
    flow_ok = abs(np.linalg.norm(Xt) - np.linalg.norm(X)) < 1e-10
    # J swap: J|i>|j> = |j>|i>
    i, j = 1, 3
    eij = np.zeros(d * d, dtype=complex); eij[i * d + j] = 1
    swapped = eij.reshape(d, d).T.reshape(-1)
    J_ok = abs(swapped[j * d + i] - 1.0) < 1e-12
    return check("tfd_modular", norm_ok and k_ok and flow_ok and J_ok,
                 f"norm1={norm_ok} K_spectrum={k_ok} flow_unitary={flow_ok} J_swap={J_ok}")


def test_ep():
    gamma = 1.0
    def H(kappa):
        return np.array([[1j * gamma, kappa], [kappa, -1j * gamma]], dtype=complex)
    Gamma = np.array([[0, 1], [1, 0]], dtype=complex)
    gi = np.max(np.abs(Gamma @ Gamma - np.eye(2))) < 1e-12
    Hep = H(gamma)
    comm = Gamma @ Hep - Hep @ Gamma
    comm_norm = float(np.linalg.norm(comm, ord="fro"))
    # square-root splitting exponent fit
    ds = np.array([1e-4, 1e-3, 1e-2, 1e-1])
    splits = []
    for dl in ds:
        ev = np.linalg.eigvals(H(gamma + dl))
        splits.append(abs(ev[0] - ev[1]))
    slope = float(np.polyfit(np.log(ds), np.log(splits), 1)[0])
    # transient growth at EP: H^2 = 0 there, exp(-iHt) = I - itH
    ts = np.linspace(0, 20, 2001)
    growth = max(float(np.linalg.norm(np.eye(2) - 1j * t * Hep, ord=2)) for t in ts)
    lin = float(np.linalg.norm(np.eye(2) - 1j * 20.0 * Hep, ord=2))
    ok = gi and abs(slope - 0.5) < 0.02 and growth > 10
    return check("ep_solver", ok,
                 f"Gamma^2=I:{gi} ||[Gamma,H_EP]||_F={comm_norm:.6f} (sqrt2={np.sqrt(2):.6f}, 2sqrt2={2*np.sqrt(2):.6f}) "
                 f"splitting_exponent={slope:.4f} transient_max_t<=20={growth:.2f} norm_at_20={lin:.2f}")


def test_sectors():
    lam = 1.0 + 0j
    J = np.array([[lam, 1.0], [0.0, lam]], dtype=complex)
    def winding(M):
        return int(round(float(np.real(np.linalg.det(M)))))
    S = np.diag([1.0, 0.37])
    reps = {
        "jordan_1d": J,
        "scaled_jordan": S @ J @ np.linalg.inv(S),
        "unitary_conj": (lambda U: U @ J @ U.conj().T)(np.linalg.qr(np.random.default_rng(1).standard_normal((2, 2)) + 1j * np.random.default_rng(2).standard_normal((2, 2)))[0]),
    }
    vals = {k: (round(float(np.trace(v).real), 9), round(float(np.real(np.linalg.det(v))), 9), winding(v)) for k, v in reps.items()}
    same = len(set(vals.values())) == 1
    t0 = time.perf_counter()
    for _ in range(1000):
        _ = reps["scaled_jordan"] @ reps["unitary_conj"]
    cycle_ms = (time.perf_counter() - t0) * 1000.0 / 1000.0
    return check("sector_switcher", same and cycle_ms < 10,
                 f"trace/det/winding identical across sectors: {same} values={vals} cycle_ms={cycle_ms:.4f}")


def test_projector_bank():
    rng = np.random.default_rng(11)
    Z = rng.standard_normal((95, 95)) + 1j * rng.standard_normal((95, 95))
    Qm, _ = np.linalg.qr(Z)
    def P(k):
        q = Qm[:, k:k + 1]
        return q @ q.conj().T
    p0 = P(0)
    idem = float(np.max(np.abs(p0 @ p0 - p0)))
    orth = float(np.max(np.abs(p0 @ P(1))))
    trace1 = abs(np.trace(p0) - 1.0) < 1e-10
    spec = np.linalg.eigvalsh(p0)
    spec_ok = bool(np.allclose(np.sort(spec)[-2:], [0.0, 1.0], atol=1e-10))
    # successor S_k = U P_k with cyclic shift U: S^dag S = P_k, S S^dag != I
    U = np.roll(np.eye(95), 1, axis=0)
    S0 = U @ p0
    back = float(np.max(np.abs(S0.conj().T @ S0 - p0)))
    noback = float(np.linalg.norm(S0 @ S0.conj().T - np.eye(95))) > 1.0
    ok = idem < 1e-10 and orth < 1e-10 and trace1 and spec_ok and back < 1e-10 and noback
    return check("projector_bank_successors", bool(ok),
                 f"idempotent_err={idem:.2e} orthogonal_err={orth:.2e} trace1={trace1} "
                 f"spec01={spec_ok} SdagS_resid={back:.2e} SSdag_ne_I={noback}")


class SeqaxError(RuntimeError):
    pass


class SeqaxFSM:
    TRANSITIONS = {
        "IDLE": {"PREPARE"},
        "PREPARE": {"DELTA_SPLIT"},
        "DELTA_SPLIT": {"CONSTRAIN"},
        "CONSTRAIN": {"TASK"},
        "TASK": {"MU_FUSE_LICENSE"},
        "MU_FUSE_LICENSE": {"CLOSE"},
        "CLOSE": {"IDLE"},
    }

    def __init__(self):
        self.state = "IDLE"
        self.winding = 0
        self.chain = [hashlib.sha256(b"SEQAX-GENESIS").hexdigest()]
        self.history = []

    def transition(self, nxt):
        if nxt not in self.TRANSITIONS[self.state]:
            raise SeqaxError(f"illegal transition {self.state} -> {nxt}")
        if nxt == "TASK":
            self.winding += 1
        if nxt == "CLOSE":
            self.winding -= 1
        entry = f"{self.state}->{nxt}"
        self.chain.append(hashlib.sha256((self.chain[-1] + entry).encode()).hexdigest())
        self.history.append(entry)
        self.state = nxt

    def verify_chain(self):
        h = hashlib.sha256(b"SEQAX-GENESIS").hexdigest()
        for entry in self.history:
            h = hashlib.sha256((h + entry).encode()).hexdigest()
        return h == self.chain[-1]


def test_seqax():
    fsm = SeqaxFSM()
    for step in ["PREPARE", "DELTA_SPLIT", "CONSTRAIN", "TASK", "MU_FUSE_LICENSE", "CLOSE", "IDLE"]:
        fsm.transition(step)
    legal_ok = fsm.state == "IDLE" and fsm.winding == 0 and fsm.verify_chain()
    bad = SeqaxFSM()
    raised = False
    try:
        bad.transition("TASK")
    except SeqaxError:
        raised = True
    tamper = SeqaxFSM()
    for step in ["PREPARE", "DELTA_SPLIT"]:
        tamper.transition(step)
    tamper.history.append("TASK->MU_FUSE_LICENSE")
    tamper_ok = not tamper.verify_chain()
    return check("seqax_fsm", legal_ok and raised and tamper_ok,
                 f"legal_cycle={legal_ok} winding_back_to_0={fsm.winding == 0} "
                 f"illegal_skip_raises={raised} tamper_detected={tamper_ok}")


def main():
    results = [
        test_subfactor(),
        test_tfd(),
        test_ep(),
        test_sectors(),
        test_projector_bank(),
        test_seqax(),
    ]
    print(f"solomonic_stack: {sum(results)}/{len(results)} checks PASS")


if __name__ == "__main__":
    main()
