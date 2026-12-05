//! Modular-order phase interference observable for `FixedQuquartSic` (`examples/encoding_frame`).

use crate::imasm_arith_bridge::gcd_u128;

pub fn modular_ququart_masses(n: u128, base_a: u128, steps: usize) -> Result<[f64; 4], u128> {
    let g = gcd_u128(base_a, n);
    if g > 1 && g < n {
        return Err(g);
    }
    let mut re = [0i64; 4];
    let mut im = [0i64; 4];
    let mut y = 1u128;
    for k in 0..steps {
        let phase = ((k as u128 * (y & 3)) & 3) as usize;
        let bin = k & 3;
        match phase {
            0 => re[bin] += 1,
            1 => im[bin] += 1,
            2 => re[bin] -= 1,
            _ => im[bin] -= 1,
        }
        y = (y * base_a) % n;
    }
    let mut raw = [0.0f64; 4];
    let mut sum = 0.0f64;
    for i in 0..4 {
        raw[i] = (re[i] * re[i] + im[i] * im[i]) as f64;
        sum += raw[i];
    }
    if sum > 0.0 {
        for v in &mut raw {
            *v /= sum;
        }
    }
    Ok(raw)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn normalized_ququart_masses_for_15_and_21() {
        let m15 = modular_ququart_masses(15, 2, 64).expect("coprime");
        let sum: f64 = m15.iter().sum();
        assert!((sum - 1.0).abs() < 1e-12);
        assert_eq!(modular_ququart_masses(21, 6, 16), Err(3));
    }
}
