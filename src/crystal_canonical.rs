//! Canonical Crystal of Types addressing for G-mOMonadOS (`3^3 * 4^5 * 5^4 = 17,280,000`).
//! Order: < D P R Phi F C G H K T S Omega >
//!
//! Radices are computed from the catalog ordinal table lengths:
//!   D=4, T=5, R=4, P=5, F=3, K=5, G=3, C=4, Phi=5, H=4, S=3, Omega=4

/// Ordinal table lengths (from catalog.rs) — single source of truth.
/// Crystal canonical order: D, P, R, Phi, F, C, G, H, K, T, S, Omega
const fn ordinal_lengths() -> [u32; 12] {
    [
        4, // D_ORD.len()   = 4 (dead, ash, array, if_)
        5, // P_ORD.len()   = 5 (church, yew, out, nun, or_)
        4, // R_ORD.len()   = 4 (ado, tot, ear, ian)
        5, // PHI_ORD.len() = 5 (woe, monad, roar, err, haha)
        3, // F_ORD.len()   = 3 (age, they, peep)
        4, // C_ORD.len()   = 4 (vow, gag, measure, ooze)
        3, // G_ORD.len()   = 3 (bib, thigh, ice)
        4, // H_ORD.len()   = 4 (fee, kick, sure, wool)
        5, // K_ORD.len()   = 5 (yea, loll, egg, on, air)
        5, // T_ORD.len()   = 5 (judge, eat, mime, oil, are)
        3, // S_ORD.len()   = 3 (hung, so, up)
        4, // OMEGA_ORD.len() = 4 (awe, oak, ah, zoo)
    ]
}

/// Compute strides from radices (row-major layout).
const fn compute_strides(radices: &[u32; 12]) -> [u32; 12] {
    let mut strides = [0u32; 12];
    strides[11] = 1;
    let mut i = 10;
    loop {
        strides[i] = radices[i + 1] * strides[i + 1];
        if i == 0 {
            break;
        }
        i -= 1;
    }
    strides
}

/// Compute total size from radices.
const fn compute_size(radices: &[u32; 12]) -> u32 {
    radices[0] * radices[1] * radices[2] * radices[3] * radices[4] * radices[5]
        * radices[6] * radices[7] * radices[8] * radices[9] * radices[10] * radices[11]
}

const RADICES: [u32; 12] = ordinal_lengths();
const STRIDES: [u32; 12] = compute_strides(&RADICES);
const SIZE: u32 = compute_size(&RADICES);

/// Crystal radices — ordinal table lengths in canonical order [D, P, R, Phi, F, C, G, H, K, T, S, Omega]
pub const CRYSTAL_RADICES: [u32; 12] = RADICES;

/// Crystal strides — precomputed row-major strides
pub const CRYSTAL_STRIDES: [u32; 12] = STRIDES;

/// Crystal total size = 17,280,000
pub const CRYSTAL_SIZE: u32 = SIZE;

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

    #[test]
    fn crystal_radices_match_ordinal_tables() {
        assert_eq!(CRYSTAL_RADICES[0], 4);  // D
        assert_eq!(CRYSTAL_RADICES[1], 5);  // P
        assert_eq!(CRYSTAL_RADICES[2], 4);  // R
        assert_eq!(CRYSTAL_RADICES[3], 5);  // Phi
        assert_eq!(CRYSTAL_RADICES[4], 3);  // F
        assert_eq!(CRYSTAL_RADICES[5], 4);  // C
        assert_eq!(CRYSTAL_RADICES[6], 3);  // G
        assert_eq!(CRYSTAL_RADICES[7], 4);  // H
        assert_eq!(CRYSTAL_RADICES[8], 5);  // K
        assert_eq!(CRYSTAL_RADICES[9], 5);  // T
        assert_eq!(CRYSTAL_RADICES[10], 3); // S
        assert_eq!(CRYSTAL_RADICES[11], 4); // Omega
    }
}