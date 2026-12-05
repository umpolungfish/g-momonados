//! Dynamic prime-exponent & radical witness bridge for `imasm_edit_square` <-> `IUTT`.

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct IuttArithWitness {
    pub a: u128,
    pub b: u128,
    pub c: u128,
    pub radical: u128,
    pub exponents: Vec<(u128, u32)>,
}

pub fn gcd_u128(mut a: u128, mut b: u128) -> u128 {
    while b != 0 {
        let t = a % b;
        a = b;
        b = t;
    }
    a
}

pub fn factor_exponents_u128(mut n: u128) -> Vec<(u128, u32)> {
    let mut out = Vec::new();
    if n <= 1 {
        return out;
    }
    for p in [2u128, 3u128] {
        if n % p == 0 {
            let mut e = 0u32;
            while n % p == 0 {
                n /= p;
                e += 1;
            }
            out.push((p, e));
        }
    }
    let mut d = 5u128;
    while d * d <= n {
        for step in [d, d + 2] {
            if n % step == 0 {
                let mut e = 0u32;
                while n % step == 0 {
                    n /= step;
                    e += 1;
                }
                out.push((step, e));
            }
        }
        d += 6;
    }
    if n > 1 {
        out.push((n, 1));
    }
    out
}

pub fn verify_abc_edit_square(a: u128, b: u128, c: u128) -> Option<IuttArithWitness> {
    if a + b != c || a == 0 || b == 0 {
        return None;
    }
    let mut merged: Vec<(u128, u32)> = Vec::new();
    for val in [a, b, c] {
        for (p, e) in factor_exponents_u128(val) {
            if let Some(entry) = merged.iter_mut().find(|(mp, _)| *mp == p) {
                entry.1 += e;
            } else {
                merged.push((p, e));
            }
        }
    }
    merged.sort_unstable_by_key(|(p, _)| *p);
    let radical = merged.iter().fold(1u128, |acc, &(p, _)| acc.saturating_mul(p));
    Some(IuttArithWitness {
        a,
        b,
        c,
        radical,
        exponents: merged,
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn edit_square_dynamic_matches_3_5_8_and_2_4_8() {
        let w1 = verify_abc_edit_square(3, 5, 8).unwrap();
        assert_eq!(w1.radical, 30);
        assert_eq!(w1.exponents, vec![(2, 3), (3, 1), (5, 1)]);
        let w3 = verify_abc_edit_square(4, 4, 8).unwrap();
        assert_eq!(w3.radical, 2);
    }
}
