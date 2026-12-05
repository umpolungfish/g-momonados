//! Exact integer cyclotomic compositum Z[zeta_40] (Phi_40(x) = x^16 - x^12 + x^8 - x^4 + 1).
//! Degree phi(40) = 16 = |SIXTEEN_3|. Unifies:
//!   - m137 Chern-Simons 1/8-turn (zeta_8 = z^5), Q(i) (i = z^10), and Ising sqrt(2) = z^5 - z^15
//!   - Fibonacci 1/5-turn (zeta_5 = z^8) and golden ratio (phi = 1 + z^8 - z^12).

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Cyc40(pub [i128; 16]);

impl Cyc40 {
    pub const ZERO: Self = Self([0; 16]);
    pub const ONE: Self = Self([1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
    pub const ZETA8: Self = Self([0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
    pub const ZETA5: Self = Self([0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0]);
    pub const I: Self = Self([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0]);
    pub const SQRT2: Self = Self([0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1]);
    pub const PHI: Self = Self([1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, -1, 0, 0, 0]);

    pub const fn add(self, rhs: Self) -> Self {
        let mut out = [0i128; 16];
        let mut k = 0;
        while k < 16 {
            out[k] = self.0[k] + rhs.0[k];
            k += 1;
        }
        Self(out)
    }

    pub const fn sub(self, rhs: Self) -> Self {
        let mut out = [0i128; 16];
        let mut k = 0;
        while k < 16 {
            out[k] = self.0[k] - rhs.0[k];
            k += 1;
        }
        Self(out)
    }

    pub const fn scale(self, s: i128) -> Self {
        let mut out = [0i128; 16];
        let mut k = 0;
        while k < 16 {
            out[k] = self.0[k] * s;
            k += 1;
        }
        Self(out)
    }

    pub const fn mul(self, rhs: Self) -> Self {
        let mut raw = [0i128; 31];
        let mut i = 0;
        while i < 16 {
            let mut j = 0;
            while j < 16 {
                raw[i + j] += self.0[i] * rhs.0[j];
                j += 1;
            }
            i += 1;
        }
        let mut deg = 30usize;
        while deg >= 16 {
            let c = raw[deg];
            if c != 0 {
                let d = deg - 16;
                raw[d + 12] += c;
                raw[d + 8] -= c;
                raw[d + 4] += c;
                raw[d] -= c;
            }
            deg -= 1;
        }
        Self([
            raw[0], raw[1], raw[2], raw[3], raw[4], raw[5], raw[6], raw[7],
            raw[8], raw[9], raw[10], raw[11], raw[12], raw[13], raw[14], raw[15],
        ])
    }

    /// Exact complex conjugation zeta_40^k -> zeta_40^(40-k).
    pub const fn conj(self) -> Self {
        let c = self.0;
        Self([
            c[0] + c[4],
            c[3],
            c[2],
            c[1],
            -c[4],
            -c[3] - c[15],
            -c[2] - c[14],
            -c[1] - c[13],
            c[4] - c[12],
            c[3] - c[11],
            c[2] - c[10],
            c[1] - c[9],
            -c[4] - c[8],
            -c[3] - c[7],
            -c[2] - c[6],
            -c[1] - c[5],
        ])
    }

    pub const fn norm_sq(self) -> Self {
        self.mul(self.conj())
    }
}

/// Scaled Clifford + eighth-turn (Ising / m137 CS=1/8) 2x2 verification over Z[zeta_40].
pub const fn mat2_mul(a: [[Cyc40; 2]; 2], b: [[Cyc40; 2]; 2]) -> [[Cyc40; 2]; 2] {
    [
        [
            a[0][0].mul(b[0][0]).add(a[0][1].mul(b[1][0])),
            a[0][0].mul(b[0][1]).add(a[0][1].mul(b[1][1])),
        ],
        [
            a[1][0].mul(b[0][0]).add(a[1][1].mul(b[1][0])),
            a[1][0].mul(b[0][1]).add(a[1][1].mul(b[1][1])),
        ],
    ]
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn eighth_turn_ising_and_fifth_turn_fibonacci_coexist_in_cyc40() {
        // 1. CS = 1/8 root, sqrt(2), and m137 Q(i) identities
        assert_eq!(Cyc40::I.mul(Cyc40::I), Cyc40::ZERO.sub(Cyc40::ONE));
        assert_eq!(Cyc40::ZETA8.mul(Cyc40::ZETA8), Cyc40::I);
        assert_eq!(Cyc40::SQRT2.mul(Cyc40::SQRT2), Cyc40::ONE.scale(2));
        assert_eq!(Cyc40::ZETA8.norm_sq(), Cyc40::ONE);
        assert_eq!(Cyc40::SQRT2.conj(), Cyc40::SQRT2);

        // 2. Fibonacci golden eigenform & 1/5-turn root
        assert_eq!(Cyc40::PHI.mul(Cyc40::PHI), Cyc40::PHI.add(Cyc40::ONE));
        assert_eq!(Cyc40::PHI.conj(), Cyc40::PHI);
        let z5 = Cyc40::ZETA5;
        assert_eq!(z5.mul(z5).mul(z5).mul(z5).mul(z5), Cyc40::ONE);

        // 3. m137's four scaled ideal tetrahedra [2+2i, 1+i, 2+2i, 2i] multiply to 16 * (-1 - i)
        let z0 = Cyc40::ONE.add(Cyc40::I).scale(2);
        let z1 = Cyc40::ONE.add(Cyc40::I);
        let z3 = Cyc40::I.scale(2);
        let prod = z0.mul(z1).mul(z0).mul(z3);
        let expected = Cyc40::ZERO.sub(Cyc40::ONE).sub(Cyc40::I).scale(16);
        assert_eq!(prod, expected);

        // 4. Clifford (H_scaled * S)^3 == 8 * zeta_8 * I_2 (eighth-turn phase)
        let neg_sqrt2 = Cyc40::ZERO.sub(Cyc40::SQRT2);
        let h_scaled = [
            [Cyc40::SQRT2, Cyc40::SQRT2],
            [Cyc40::SQRT2, neg_sqrt2],
        ];
        let s_gate = [
            [Cyc40::ONE, Cyc40::ZERO],
            [Cyc40::ZERO, Cyc40::I],
        ];
        let hs = mat2_mul(h_scaled, s_gate);
        let hs3 = mat2_mul(mat2_mul(hs, hs), hs);
        let target = Cyc40::ZETA8.scale(8);
        assert_eq!(hs3, [[target, Cyc40::ZERO], [Cyc40::ZERO, target]]);
    }
}
