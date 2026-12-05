//! Canonical Crystal of Types addressing for G-mOMonadOS (`3^3 * 4^5 * 5^4 = 17,280,000`).
//! Order: < D P R Phi f C G g O H S Omega >

pub const CRYSTAL_RADICES: [u32; 12] = [4, 5, 4, 5, 3, 5, 3, 4, 5, 4, 3, 4];

pub const CRYSTAL_STRIDES: [u32; 12] = [
    4_320_000, 864_000, 216_000, 43_200, 14_400, 2_880,
    960, 240, 48, 12, 4, 1,
];

pub const CRYSTAL_SIZE: u32 = 17_280_000;

const _: () = {
    assert!(CRYSTAL_RADICES[0] * CRYSTAL_STRIDES[0] == CRYSTAL_SIZE);
    let mut i = 0;
    while i < 11 {
        assert!(CRYSTAL_STRIDES[i] == CRYSTAL_RADICES[i + 1] * CRYSTAL_STRIDES[i + 1]);
        i += 1;
    }
};

#[inline]
pub fn encode_crystal(coords: &[u32; 12]) -> Option<u32> {
    let mut addr = 0u32;
    let mut i = 0usize;
    while i < 12 {
        if coords[i] >= CRYSTAL_RADICES[i] {
            return None;
        }
        addr += coords[i] * CRYSTAL_STRIDES[i];
        i += 1;
    }
    Some(addr)
}

#[inline]
pub fn decode_crystal(mut addr: u32) -> Option<[u32; 12]> {
    if addr >= CRYSTAL_SIZE {
        return None;
    }
    let mut out = [0u32; 12];
    let mut i = 0usize;
    while i < 12 {
        out[i] = addr / CRYSTAL_STRIDES[i];
        addr %= CRYSTAL_STRIDES[i];
        i += 1;
    }
    Some(out)
}

/// Dialect-safe cross-primitive guard (Axiom B, Axiom C, and order-safe Axiom A: frozen C => eternal H).
#[inline]
pub fn is_admissible_dialect_safe(coords: &[u32; 12]) -> bool {
    let d = coords[0];
    let p = coords[1];
    let c = coords[5];
    let h = coords[9];
    let w = coords[11];
    let axiom_c = (d == 3) == (p == 4);
    let axiom_b = !((w == 1 || w == 2) && h == 0);
    let axiom_a_safe = !(c == 4 && h != 3);
    axiom_c && axiom_b && axiom_a_safe
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn crystal_roundtrip_and_bounds() {
        for addr in [0u32, 1, 4_319_999, 4_320_000, 15_552_000, 17_279_999] {
            let coords = decode_crystal(addr).expect("valid addr");
            assert_eq!(encode_crystal(&coords), Some(addr));
        }
        assert!(decode_crystal(CRYSTAL_SIZE).is_none());
    }
}
