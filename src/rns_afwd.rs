//! Fixed-width 64-prime RNS/CRT arithmetic (~1984-bit range) for `conventional prepare/read` (`exact896-bit`).

pub const RNS_LANES: usize = 64;

pub const RNS_PRIMES: [u32; RNS_LANES] = [
    2147483647, 2147483629, 2147483587, 2147483579, 2147483563, 2147483549, 2147483543, 2147483497,
    2147483489, 2147483477, 2147483423, 2147483399, 2147483353, 2147483323, 2147483269, 2147483249,
    2147483237, 2147483179, 2147483171, 2147483137, 2147483123, 2147483077, 2147483069, 2147483059,
    2147483053, 2147483033, 2147483029, 2147482951, 2147482949, 2147482943, 2147482937, 2147482921,
    2147482877, 2147482873, 2147482867, 2147482859, 2147482819, 2147482817, 2147482811, 2147482801,
    2147482763, 2147482739, 2147482697, 2147482693, 2147482681, 2147482663, 2147482661, 2147482621,
    2147482591, 2147482583, 2147482577, 2147482507, 2147482501, 2147482481, 2147482417, 2147482409,
    2147482367, 2147482361, 2147482349, 2147482343, 2147482327, 2147482291, 2147482273, 2147482237,
];

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct RnsWord {
    pub r: [u32; RNS_LANES],
}

impl RnsWord {
    pub const fn zero() -> Self {
        Self { r: [0; RNS_LANES] }
    }

    pub fn from_u64(v: u64) -> Self {
        let mut r = [0u32; RNS_LANES];
        let mut i = 0;
        while i < RNS_LANES {
            r[i] = (v % (RNS_PRIMES[i] as u64)) as u32;
            i += 1;
        }
        Self { r }
    }

    pub fn from_le_limbs(limbs: &[u64]) -> Self {
        let mut r = [0u32; RNS_LANES];
        for (i, &p32) in RNS_PRIMES.iter().enumerate() {
            let p = p32 as u128;
            let mut acc = 0u128;
            for &limb in limbs.iter().rev() {
                acc = ((acc << 64) + (limb as u128)) % p;
            }
            r[i] = acc as u32;
        }
        Self { r }
    }

    pub fn add(self, other: Self) -> Self {
        let mut r = [0u32; RNS_LANES];
        for i in 0..RNS_LANES {
            let p = RNS_PRIMES[i] as u64;
            r[i] = ((self.r[i] as u64 + other.r[i] as u64) % p) as u32;
        }
        Self { r }
    }

    pub fn sub(self, other: Self) -> Self {
        let mut r = [0u32; RNS_LANES];
        for i in 0..RNS_LANES {
            let p = RNS_PRIMES[i] as u64;
            let a = self.r[i] as u64;
            let b = other.r[i] as u64;
            r[i] = (if a >= b { a - b } else { a + p - b }) as u32;
        }
        Self { r }
    }

    pub fn mul(self, other: Self) -> Self {
        let mut r = [0u32; RNS_LANES];
        for i in 0..RNS_LANES {
            let p = RNS_PRIMES[i] as u64;
            r[i] = (((self.r[i] as u64) * (other.r[i] as u64)) % p) as u32;
        }
        Self { r }
    }

    pub fn to_le_limbs(self) -> Vec<u64> {
        let mut x = [0u32; RNS_LANES];
        for i in 0..RNS_LANES {
            let pi = RNS_PRIMES[i] as u64;
            let mut xi = self.r[i] as u64;
            for j in 0..i {
                let pj = RNS_PRIMES[j] as u64;
                let inv = mod_inv_u64(pj % pi, pi);
                let xj = (x[j] as u64) % pi;
                let diff = if xi >= xj { xi - xj } else { xi + pi - xj };
                xi = (diff * inv) % pi;
            }
            x[i] = xi as u32;
        }

        let mut acc: Vec<u64> = vec![0];
        let mut mult: Vec<u64> = vec![1];
        for i in 0..RNS_LANES {
            add_scaled_le(&mut acc, &mult, x[i] as u64);
            mul_scalar_le(&mut mult, RNS_PRIMES[i] as u64);
        }
        while acc.len() > 1 && *acc.last().unwrap() == 0 {
            acc.pop();
        }
        acc
    }
}

fn mod_inv_u64(a: u64, m: u64) -> u64 {
    let mut t: i128 = 0;
    let mut new_t: i128 = 1;
    let mut r: i128 = m as i128;
    let mut new_r: i128 = (a % m) as i128;
    while new_r != 0 {
        let q = r / new_r;
        (t, new_t) = (new_t, t - q * new_t);
        (r, new_r) = (new_r, r - q * new_r);
    }
    if t < 0 {
        t += m as i128;
    }
    t as u64
}

fn mul_scalar_le(limbs: &mut Vec<u64>, s: u64) {
    let mut carry = 0u128;
    for limb in limbs.iter_mut() {
        let prod = (*limb as u128) * (s as u128) + carry;
        *limb = prod as u64;
        carry = prod >> 64;
    }
    if carry > 0 {
        limbs.push(carry as u64);
    }
}

fn add_scaled_le(acc: &mut Vec<u64>, mult: &[u64], s: u64) {
    if s == 0 {
        return;
    }
    if acc.len() < mult.len() {
        acc.resize(mult.len(), 0);
    }
    let mut carry = 0u128;
    for (i, &m) in mult.iter().enumerate() {
        let sum = (acc[i] as u128) + (m as u128) * (s as u128) + carry;
        acc[i] = sum as u64;
        carry = sum >> 64;
    }
    let mut idx = mult.len();
    while carry > 0 {
        if idx >= acc.len() {
            acc.push(0);
        }
        let sum = (acc[idx] as u128) + carry;
        acc[idx] = sum as u64;
        carry = sum >> 64;
        idx += 1;
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn rns_896bit_mul_roundtrip() {
        let a_limbs: Vec<u64> = (1u64..=14).map(|k| k.wrapping_mul(0x9E37_79B9_7F4A_7C15)).collect();
        let b_limbs: Vec<u64> = (1u64..=14).map(|k| k.wrapping_mul(0xBF58_476D_1CE4_E5B9)).collect();
        let ra = RnsWord::from_le_limbs(&a_limbs);
        let rb = RnsWord::from_le_limbs(&b_limbs);
        assert_eq!(ra.to_le_limbs(), a_limbs);
        assert_eq!(rb.to_le_limbs(), b_limbs);

        let mut expected = vec![0u64; 28];
        for (i, &ai) in a_limbs.iter().enumerate() {
            let mut carry = 0u128;
            for (j, &bj) in b_limbs.iter().enumerate() {
                let cur = (expected[i + j] as u128) + (ai as u128) * (bj as u128) + carry;
                expected[i + j] = cur as u64;
                carry = cur >> 64;
            }
            expected[i + b_limbs.len()] = carry as u64;
        }
        while expected.len() > 1 && *expected.last().unwrap() == 0 {
            expected.pop();
        }
        assert_eq!(ra.mul(rb).to_le_limbs(), expected);
    }
}
