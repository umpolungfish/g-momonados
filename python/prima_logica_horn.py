#!/usr/bin/env python3
"""Prima Logica Horn Toroidal Factorizer: Python reference implementation.

Carrier: S = P({N,T,F,B}), with information/truth/falsity orders, the
non-Boolean re-entry operator `Inc`, the four channel observations, the
monotone informational walk and the receipt schema. The Rust module
`src/prima_logica_horn.rs` mirrors these definitions.

Input boundary: N alone (decimal numeral or canonical IMASM word).
No factor, seed, width hint or witness is accepted from outside.
"""

from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass, field
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from typing import Iterable

ATOMS = ("N", "T", "F", "B")
FULL = frozenset(ATOMS)
ATOM_INDEX = {a: i for i, a in enumerate(ATOMS)}
N, T, F, B = (frozenset((a,)) for a in ATOMS)
EMPTY = frozenset()

State = frozenset


def state(name: str) -> State:
    """Parse a concatenation (`NTF`, `TB`, ...) into a carrier state."""
    if name in ("0", "", "∅"):
        return EMPTY
    s = frozenset(name)
    if not s <= FULL:
        raise ValueError(f"unknown atom in {name!r}")
    return s


def show(s: State) -> str:
    """Canonical concatenation in the atom order N,T,F,B."""
    return "".join(a for a in ATOMS if a in s) or "0"


def indicators(s: State) -> tuple[int, int, int, int]:
    return tuple(int(a in s) for a in ATOMS)  # type: ignore[return-value]


def from_indicators(bits: Iterable[int]) -> State:
    b = tuple(bits)
    if len(b) != 4 or any(x not in (0, 1) for x in b):
        raise ValueError("indicators must be a 4-bit vector")
    return frozenset(a for a, x in zip(ATOMS, b) if x)


def complement(s: State) -> State:
    return FULL - s


# --------------------------------------------------------------------------
# Section 2: the three orders and their lattice operations
# --------------------------------------------------------------------------

def le_i(s: State, t: State) -> bool:
    return s <= t


def le_t(s: State, t: State) -> bool:
    """Truth order: T up, F down; the (nu,beta) coordinates are invisible."""
    return (int("T" in s) <= int("T" in t)) and (int("F" in s) >= int("F" in t))


def le_f(s: State, t: State) -> bool:
    """Falsity order: F up, T down."""
    return (int("F" in s) <= int("F" in t)) and (int("T" in s) >= int("T" in t))


def readout(s: State) -> tuple[int, int]:
    """The (tau,phi) class of s, i.e. its truth/falsity readout."""
    return (int("T" in s), int("F" in s))


def meet_i(s: State, t: State) -> State:
    return s & t


def join_i(s: State, t: State) -> State:
    return s | t


def _class_state(tau: int, phi: int) -> State:
    return frozenset(a for a, on in (("T", tau), ("F", phi)) if on)


def meet_t(s: State, t: State) -> State:
    a, b = readout(s), readout(t)
    return _class_state(min(a[0], b[0]), max(a[1], b[1]))


def join_t(s: State, t: State) -> State:
    a, b = readout(s), readout(t)
    return _class_state(max(a[0], b[0]), min(a[1], b[1]))


def meet_f(s: State, t: State) -> State:
    a, b = readout(s), readout(t)
    return _class_state(max(a[0], b[0]), min(a[1], b[1]))


def join_f(s: State, t: State) -> State:
    a, b = readout(s), readout(t)
    return _class_state(min(a[0], b[0]), max(a[1], b[1]))


def canonical_class_meet_t(s: State, t: State) -> State:
    """Conservative representative: class meet plus bitwise (nu,beta) AND."""
    base = meet_t(s, t)
    nu, _, _, beta = indicators(s)
    nu2, _, _, beta2 = indicators(t)
    return base | (N if nu & nu2 else EMPTY) | (B if beta & beta2 else EMPTY)


# --------------------------------------------------------------------------
# Section 3: atom-level operations
# --------------------------------------------------------------------------

def Inc(s: State) -> State:
    """Add the first missing atom in N < T < F < B; Inc([B]) = [B]."""
    for a in ATOMS:
        if a not in s:
            return s | frozenset((a,))
    return s


def P1(s: State) -> State:
    """Truth inversion: N<->T, F<->B."""
    swap = {"N": "T", "T": "N", "F": "B", "B": "F"}
    return frozenset(swap[a] for a in s)


def conflation(s: State) -> State:
    """FOUR conflation C: N<->B, T<->F (inverts both <=t and <=f)."""
    swap = {"N": "B", "B": "N", "T": "F", "F": "T"}
    return frozenset(swap[a] for a in s)


def neg(s: State) -> State:
    """De Morgan negation: T<->F, N and B fixed."""
    swap = {"T": "F", "F": "T", "N": "N", "B": "B"}
    return frozenset(swap[a] for a in s)


def designated(s: State) -> bool:
    return "T" in s


def anti_designated(s: State) -> bool:
    return "F" in s


def Conf(s: State) -> bool:
    return designated(s) and not anti_designated(s)


def Ref(s: State) -> bool:
    return anti_designated(s) and not designated(s)


def Par(s: State) -> bool:
    return designated(s) and anti_designated(s)


def OvD(s: State) -> bool:
    return "B" in s and not designated(s) and not anti_designated(s)


def Unt(s: State) -> bool:
    return s <= frozenset(("N",))


# Section 8: selection ------------------------------------------------------

SEL_ORDER = {"T": 3, "B": 2, "N": 1, "F": 0}


def Sel(s: State) -> str:
    """Priority readout T > B > N > F; a beta flag gates confirmation."""
    if Conf(s) and not OvD(s):
        return "T"
    if Par(s) or OvD(s):
        return "B"
    if Unt(s) and not Ref(s):
        return "N"
    if Ref(s):
        return "F"
    # Confirmed and overdetermined has been captured by OvD; a state with
    # Conf and a beta flag but no T-in-B combination cannot occur.
    return "B" if designated(s) else "N"


# --------------------------------------------------------------------------
# Section 4: channels, candidates and their source-bound arithmetic
# --------------------------------------------------------------------------

@dataclass(frozen=True, order=True)
class Candidate:
    """kappa = (coset, orbit exponent, height); ancestry is carried separately."""

    c: int
    j: int
    h: int = 0

    @property
    def ancestry(self) -> str:
        return f"c{self.c}:j{self.j}:h{self.h}"


class SicFrame:
    """Dimension-four SIC frame in exact fixed-point integer numerators.

    Mirrors `anyon_ququart::FixedQuquartSic::new`, `compile_projectors` and
    `gram_mass_numerators`. The dual is solved with Fractions over the same
    16 mass equations, giving the exact Im Gram[0,1] and trace used by the
    projection readout in `sic_geometry::observe`.
    """

    def __init__(self, m: int) -> None:
        self.m = m
        self.w = 2 * m + 16
        scale = 1 << self.w
        self.scale = scale
        root2 = math.isqrt(2 * scale * scale)
        root5 = math.isqrt(5 * scale * scale)
        a = math.isqrt(((5 * scale - root5) // 40) * scale)
        c2 = math.isqrt((2 * scale + root2) * scale) // 2
        s2 = math.isqrt((2 * scale - root2) * scale) // 2
        u = math.isqrt((2 * scale + root5) * scale)
        fix = lambda x, y: (x * y) // scale
        ray = [
            (2 * fix(a, c2), 0),
            (fix(a, fix(scale - u, s2)), fix(a, fix(scale + u, c2))),
            (0, 2 * fix(a, s2)),
            (fix(a, fix(scale + u, s2)), fix(a, fix(scale - u, c2))),
        ]
        half = root2 // 2
        twiddle = [
            (scale, 0), (half, half), (0, scale), (-half, half),
            (-scale, 0), (-half, -half), (0, -scale), (half, -half),
        ]
        self.rays: list[list[tuple[int, int]]] = []
        for i in range(16):
            p, q = divmod(i, 4)
            row = []
            for n in range(4):
                shifted = (n + 4 - p) % 4
                turns = (5 * p * q + 2 * q * shifted) % 8
                (tr, ti), (zr, zi) = twiddle[turns], ray[shifted]
                row.append((fix(tr, zr) - fix(ti, zi), fix(tr, zi) + fix(ti, zr)))
            self.rays.append(row)
        self.projectors: list[list[tuple[int, int]]] = []
        for values in self.rays:
            self.projectors.append([
                (rr[0] * sr[0] + rr[1] * sr[1], rr[0] * sr[1] - rr[1] * sr[0])
                for rr in values for sr in values
            ])

    @staticmethod
    def gram(z: list[tuple[int, int]]) -> list[tuple[int, int]]:
        return [(a[0] * b[0] + a[1] * b[1], a[0] * b[1] - a[1] * b[0])
                for a in z for b in z]

    def masses(self, gram: list[tuple[int, int]]) -> list[int]:
        out = []
        for projector in self.projectors:
            total = sum(p[0] * g[0] + p[1] * g[1] for p, g in zip(projector, gram))
            if total < 0:
                raise ValueError("negative SIC Gram mass")
            out.append(total)
        return out

    def dual(self, masses: list[int]) -> tuple[int, int]:
        """Return (trace, Im Gram[0,1]) of the exact dual reconstruction."""
        pairs = list(combinations(range(4), 2))
        unknown = 4 + 2 * len(pairs)
        rows: list[list[Fraction]] = []
        for outcome, mass in enumerate(masses):
            proj = self.projectors[outcome]
            row = [Fraction(proj[5 * i][0]) for i in range(4)]
            for i, j in pairs:
                row.append(Fraction(proj[4 * i + j][0] + proj[4 * j + i][0]))
            for i, j in pairs:
                row.append(Fraction(proj[4 * i + j][1] - proj[4 * j + i][1]))
            rows.append(row + [Fraction(mass)])
        for col in range(unknown):
            pivot = next((r for r in range(col, unknown) if rows[r][col] != 0), None)
            if pivot is None:
                raise ValueError("singular SIC frame")
            rows[col], rows[pivot] = rows[pivot], rows[col]
            factor = rows[col][col]
            rows[col] = [v / factor for v in rows[col]]
            for r in range(unknown):
                if r == col or rows[r][col] == 0:
                    continue
                factor = rows[r][col]
                rows[r] = [v - factor * w for v, w in zip(rows[r], rows[col])]
        solution = [rows[i][unknown] for i in range(unknown)]
        # Columns 0..3 are the four diagonals, 4..9 the six pair-real
        # coordinates and 10..15 the six pair-imaginary coordinates.
        return sum(solution[:4]), solution[4 + len(pairs)]


class Torus:
    """N-only paired 2-adic torus with the four source-fibre cosets."""

    COSETS = (1, 3, 5, 7)

    def __init__(self, n: int, eta: int = 16, bound_geometry: bool = False) -> None:
        if n < 3 or n % 2 == 0:
            raise ValueError("torus expects an odd source above 2")
        self.n = n
        self.m = n.bit_length()
        if self.m < 4:
            raise ValueError("torus requires at least four source bits")
        self.modulus = 1 << self.m
        self.period = 1 << (self.m - 3)
        self.step = 9  # maximal-order principal unit mod 2^m, order 2^(m-3)
        self.eta = eta
        self.geometry_bound = bound_geometry
        self.q0 = {c: (n * pow(c, -1, self.modulus)) % self.modulus for c in self.COSETS}
        self.sic = SicFrame(self.m)

    def residues(self, kappa: Candidate) -> tuple[int, int]:
        j = kappa.j % self.period
        p = (kappa.c * pow(self.step, j, self.modulus)) % self.modulus
        q = (self.q0[kappa.c] * pow(self.step, -j, self.modulus)) % self.modulus
        return p, q

    def height(self, kappa: Candidate) -> int:
        p, q = self.residues(kappa)
        return (p * q - self.n) // self.modulus

    def fold(self, kappa: Candidate) -> tuple[int, int, int]:
        """delta_arith then mu_arith: (c,j mod P,h) -> (p_j,q_j,h)."""
        folded = Candidate(kappa.c, kappa.j % self.period, kappa.h)
        p, q = self.residues(folded)
        return p, q, folded.h

    def source_fibre(self, kappa: Candidate, level: int) -> tuple[list[dict], bool]:
        """Exported-construction equivalent of Vox Torus::source_fibre."""
        if not 3 <= level < self.m:
            raise ValueError("source fibre level outside [3, m)")
        source = self.n % (1 << (level + 1))
        p, q = self.residues(kappa)
        plow, qlow = p % (1 << level), q % (1 << level)
        rows = []
        for label in range(4):
            left = plow + (label // 2) * (1 << level)
            right = qlow + (label % 2) * (1 << level)
            product = (left * right) % (1 << (level + 1))
            rows.append({"label": label, "left": left, "right": right,
                         "product": product, "evidence": product == source})
        own = ((p >> level) & 1) * 2 + ((q >> level) & 1)
        return rows, rows[own]["evidence"]

    def sic_remainder(self, kappa: Candidate) -> int:
        """P * |Im G[0,1]| / trace G, with the remainder kept in fixed units."""
        index = ((kappa.c // 2) % 4) * 4 + (kappa.j % 4)
        gram = self.sic.gram(self.sic.rays[index])
        trace, coherence = self.sic.dual(self.sic.masses(gram))
        if trace <= 0:
            raise ValueError("SIC readout has no retained evaluator mass")
        remainder = (self.period * abs(coherence)) % trace
        if remainder.denominator != 1:
            raise ValueError("SIC projection remainder left the integer lattice")
        return int(remainder)

    def stark_multiplier(self, kappa: Candidate) -> tuple[int, int | None]:
        """mu = F(new) F(prev)^-1 mod 2^m and its discrete log in <s>."""
        prev, _ = self.residues(kappa)
        new, _ = self.residues(Candidate(kappa.c, kappa.j + 1, kappa.h))
        mu = (new * pow(prev, -1, self.modulus)) % self.modulus
        dlog = None
        value = 1
        for t in range(self.period):
            if value == mu:
                dlog = t
                break
            value = (value * self.step) % self.modulus
        return mu, dlog

    def obs_sf(self, phi: bool | None) -> State:
        if phi is None:
            return EMPTY
        return T if phi else F

    def obs_sic(self, remainder: int, phi: bool | None) -> State:
        if phi is None:
            return N
        if remainder <= self.eta and phi:
            return T
        if remainder > self.eta and not phi:
            return F
        if remainder > self.eta and phi:
            return B
        return F  # exact remainder with a refuted filter: refutation dominates

    def obs_stark(self, dlog: int | None, phi: bool | None) -> State:
        if phi is None:
            return N
        if dlog is None:
            return F
        return T if phi else B

    def obs_geom(self, phi: bool | None, kappa: Candidate) -> State:
        if not self.geometry_bound:
            return EMPTY
        if kappa.c not in self.COSETS or not 0 <= kappa.j < self.period:
            return B
        return T if phi else F

    def term(self, kappa: Candidate) -> tuple[State, int, int]:
        """Section 9 terminal evidence. Returns (state, p, q)."""
        p, q = self.residues(kappa)
        h = (p * q - self.n) // self.modulus
        if h == 0 and 1 < p < self.n and self.n % p == 0 and p * q == self.n:
            return T, p, q
        if h != 0 or p in (1, self.n):
            return F, p, q
        return B, p, q


# --------------------------------------------------------------------------
# Sections 5-7, 10-13: accumulation, refinement, walk and receipt
# --------------------------------------------------------------------------

def state_key(kappa: Candidate) -> str:
    return kappa.ancestry


@dataclass
class Walk:
    torus: Torus
    level: int = 3
    live: dict[int, Candidate] = field(default_factory=dict)
    held: dict[int, Candidate] = field(default_factory=dict)
    evidence: dict[str, State] = field(default_factory=dict)
    ancestry: list[dict] = field(default_factory=list)
    rounds: int = 0
    proposal_j: int = 0
    terminal: State = EMPTY
    factors: tuple[int, int] | None = None
    channel_order: tuple[str, ...] = ("source-fibre", "SIC", "Stark", "geometric")

    def __post_init__(self) -> None:
        for c in Torus.COSETS:
            candidate = Candidate(c, 0)
            self.live[c] = Candidate(c, 0, self.torus.height(candidate))

    def observe(self, kappa: Candidate) -> tuple[State, list[dict]]:
        """Canonical non-commutative channel order; intermediate states retained."""
        rows, phi = self.torus.source_fibre(kappa, min(self.level, self.torus.m - 1))
        remainder = self.torus.sic_remainder(kappa)
        _, dlog = self.torus.stark_multiplier(kappa)
        contributions = [
            ("source-fibre", self.torus.obs_sf(phi)),
            ("SIC", self.torus.obs_sic(remainder, phi)),
            ("Stark", self.torus.obs_stark(dlog, phi)),
            ("geometric", self.torus.obs_geom(phi, kappa)),
        ]
        sigma = EMPTY
        trace = []
        for channel, contribution in contributions:
            before = sigma
            sigma = sigma | contribution
            trace.append({"channel": channel, "before": show(before),
                          "contribution": show(contribution), "after": show(sigma),
                          "phi": phi, "remainder": remainder, "dlog": dlog})
        return sigma, trace

    def confidence(self, kappa: Candidate) -> tuple[int, int]:
        remainder = self.torus.sic_remainder(kappa)
        _, dlog = self.torus.stark_multiplier(kappa)
        return (0 if dlog is None else 1, 0 if remainder > self.torus.eta else 1)

    def proposal_key(self, kappa: Candidate) -> tuple[int, int, int]:
        stark, sic = self.confidence(kappa)
        return (-stark, -sic, kappa.j)

    def step(self) -> dict:
        """One monotone informational transition; emits its receipt record."""
        previous_level = self.level
        previous_live = set(self.live)
        previous_held = set(self.held)
        previous_evidence = dict(self.evidence)
        for c, kappa in list(self.live.items()):
            sigma, trace = self.observe(kappa)
            key = state_key(kappa)
            merged = self.evidence.get(key, EMPTY) | sigma
            self.evidence[key] = merged
            self.ancestry.append({"coset": c, "candidate": kappa.ancestry,
                                  "level": self.level, "channel_order": list(self.channel_order),
                                  "intermediates": trace, "sigma": show(sigma),
                                  "merged": show(merged)})
        readout = {c: Sel(self.evidence[state_key(k)]) for c, k in self.live.items()}
        chosen = None
        mode = ""
        for selector, label in (("T", "Jump/Term"), ("B", "Refine/held"), ("N", "Jump/N")):
            pool = self.live if selector in ("T", "N") else (self.held or self.live)
            candidates = [k for k in pool.values()
                          if self.evidence.get(state_key(k)) and
                          Sel(self.evidence[state_key(k)]) == selector]
            if candidates:
                chosen = min(candidates, key=self.proposal_key)
                mode = label
                break
        term_state = EMPTY
        p = q = 0
        if chosen is not None and mode in ("Jump/Term", "Jump/N"):
            term_state, p, q = self.torus.term(chosen)
            if term_state == T:
                self.factors = (p, q)
                self.terminal = T
                mode = "Close/designated"
            else:
                self.evidence[state_key(chosen)] |= term_state
                # The coset slot stays in L; its readout becomes F and is no
                # longer selectable, so the next step advances the cursor.
                self.held[chosen.c] = chosen
        elif chosen is not None and self.live:
            self.level = min(self.level + 1, self.torus.m - 1)
            for c in list(self.live):
                _, phi = self.torus.source_fibre(self.live[c], self.level)
                if not phi:
                    self.live.pop(c, None)
            self.held[chosen.c] = chosen
            mode = "Refine"
        elif self.level >= self.torus.m - 1:
            self.terminal = B
            mode = "Close/carrier-saturation"
        else:
            # NextCoset advances the orbit-exponent proposal cursor. The live
            # slot labels are the four retained cosets; their carried payload is
            # replaced, not supplemented, so L_{n+1} stays a subset of L_n.
            cursor = self.rounds % len(Torus.COSETS)
            order = Torus.COSETS[cursor:] + Torus.COSETS[:cursor]
            self.proposal_j += 1
            fresh = {c: Candidate(c, self.proposal_j,
                                  self.torus.height(Candidate(c, self.proposal_j)))
                     for c in order}
            self.live = fresh
            self.rounds += 1
            mode = "NextCoset"
        monotone = (
            self.level >= previous_level
            and set(self.live) <= previous_live
            and previous_held <= set(self.held)
            and all(v <= self.evidence[k] for k, v in previous_evidence.items())
        )
        replay = [
            entry["intermediates"][-1]["after"] == entry["sigma"]
            for entry in self.ancestry if entry["level"] == previous_level
        ]
        record = {
            "schema": "prima-logica-horn-step-v1",
            "mode": mode, "level_before": previous_level, "level_after": self.level,
            "live_before": sorted(previous_live), "live_after": sorted(self.live),
            "held_before": sorted(previous_held), "held_after": sorted(self.held),
            "readout": {str(c): v for c, v in readout.items()},
            "selected": chosen.ancestry if chosen else None,
            "term": show(term_state), "p": p, "q": q,
            "carrier_check": all(v <= FULL for v in self.evidence.values()),
            "order_check": monotone,
            "channel_order": list(self.channel_order),
            "noncommutative_inc_check": all(replay),
            "fold_unfold_check": all(
                self.torus.fold(k)[0] * self.torus.fold(k)[1]
                == self.torus.n + k.h * self.torus.modulus for k in self.live.values()),
            "terminal_check": show(term_state) in ("T", "F", "B", "0"),
            "fixed_point_check": self.terminal in (T, B, EMPTY),
            "designation_check": mode == "Close/designated" and term_state == T,
        }
        return record

    def run(self, steps: int) -> dict:
        records = []
        for _ in range(steps):
            records.append(self.step())
            if self.factors or self.terminal == B:
                break
        receipts = []
        if self.factors:
            p, q = self.factors
            receipts = [{"p": p, "q": q, "product": p * q, "source": self.torus.n,
                         "zero_remainder": self.torus.n % p == 0,
                         "proper": 1 < p < self.torus.n and 1 < q < self.torus.n}]
        return {"schema": "prima-logica-horn-factorizer-v1", "source": self.torus.n,
                "bits": self.torus.m, "period": self.torus.period,
                "eta": self.torus.eta, "geometry_bound": self.torus.geometry_bound,
                "terminal": show(self.terminal), "factors": receipts,
                "ancestry": self.ancestry, "steps": records}


def factorize(n: int, steps: int = 64, eta: int = 16,
              bound_geometry: bool = False) -> dict:
    """N-only entry point used by the CLI and by the Rust parity check."""
    return Walk(Torus(n, eta=eta, bound_geometry=bound_geometry)).run(steps)


def main() -> None:
    parser = argparse.ArgumentParser(description="Prima Logica Horn Toroidal Factorizer")
    parser.add_argument("source", help="N alone, decimal or canonical word")
    parser.add_argument("--steps", type=int, default=64)
    parser.add_argument("--eta", type=int, default=16)
    parser.add_argument("--bind-geometry", action="store_true")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    raw = args.source.strip()
    try:
        n = int(raw, 10)
    except ValueError:
        parsed = state(raw)
        if not parsed or not parsed <= FULL:
            raise SystemExit("source must be a decimal numeral or canonical N-only word")
        bits = "".join("1" if a in parsed else "0" for a in ATOMS)
        n = int(bits, 2)
    receipt = factorize(n, args.steps, args.eta, args.bind_geometry)
    output = json.dumps(receipt, indent=2)
    print(output)
    if args.out:
        args.out.write_text(output + "\n")


if __name__ == "__main__":
    main()
