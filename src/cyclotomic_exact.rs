//! Exact integer cyclotomic ring Z[zeta_20] (Phi_20(x) = x^8 - x^6 + x^4 - x^2 + 1) for `fibqc` & `hadamard_retraction`.

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Cyc20(pub [i128; 8]);

impl Cyc20 {
    pub const ZERO: Self = Self([0; 8]);
    pub const ONE: Self = Self([1, 0, 0, 0, 0, 0, 0, 0]);
    pub const I: Self = Self([0, 0, 0, 0, 0, 1, 0, 0]);
    pub const ZETA5: Self = Self([0, 0, 0, 0, 1, 0, 0, 0]);
    pub const PHI: Self = Self([1, 0, 0, 0, 1, 0, -1, 0]);

    pub const fn add(self, rhs: Self) -> Self {
        let mut out = [0i128; 8];
        let mut k = 0;
        while k < 8 {
            out[k] = self.0[k] + rhs.0[k];
            k += 1;
        }
        Self(out)
    }

    pub const fn sub(self, rhs: Self) -> Self {
        let mut out = [0i128; 8];
        let mut k = 0;
        while k < 8 {
            out[k] = self.0[k] - rhs.0[k];
            k += 1;
        }
        Self(out)
    }

    pub const fn mul(self, rhs: Self) -> Self {
        let mut raw = [0i128; 15];
        let mut i = 0;
        while i < 8 {
            let mut j = 0;
            while j < 8 {
                raw[i + j] += self.0[i] * rhs.0[j];
                j += 1;
            }
            i += 1;
        }
        let mut deg = 14usize;
        while deg >= 8 {
            let c = raw[deg];
            if c != 0 {
                let d = deg - 8;
                raw[d + 6] += c;
                raw[d + 4] -= c;
                raw[d + 2] += c;
                raw[d] -= c;
            }
            deg -= 1;
        }
        Self([raw[0], raw[1], raw[2], raw[3], raw[4], raw[5], raw[6], raw[7]])
    }

    pub const fn conj(self) -> Self {
        let c = self.0;
        Self([
            c[0] + c[2],
            c[1],
            -c[2],
            -c[1] - c[7],
            c[2] - c[6],
            c[1] - c[5],
            -c[2] - c[4],
            -c[1] - c[3],
        ])
    }

    pub const fn norm_sq(self) -> Self {
        self.mul(self.conj())
    }

    pub const fn is_zero(self) -> bool {
        let c = self.0;
        c[0] == 0 && c[1] == 0 && c[2] == 0 && c[3] == 0
            && c[4] == 0 && c[5] == 0 && c[6] == 0 && c[7] == 0
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn golden_ratio_and_unit_identities() {
        assert_eq!(Cyc20::PHI.mul(Cyc20::PHI), Cyc20::PHI.add(Cyc20::ONE));
        assert_eq!(Cyc20::I.mul(Cyc20::I), Cyc20::ZERO.sub(Cyc20::ONE));
        assert_eq!(Cyc20::ZETA5.norm_sq(), Cyc20::ONE);
        let z5_pow5 = Cyc20::ZETA5.mul(Cyc20::ZETA5).mul(Cyc20::ZETA5)
            .mul(Cyc20::ZETA5).mul(Cyc20::ZETA5);
        assert_eq!(z5_pow5, Cyc20::ONE);
    }
}
