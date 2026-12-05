//! Complete Reg16_3 Re-entrant Trilattice extensions for G-mOMonadOS (`gpu16_3` + `imasm_core`).
//! Bit layout: bit0 = T_c/B, bit1 = F_c/F, bit2 = t_nc/T, bit3 = f_nc/N.

/// Embedded CUDA device snippet for NVRTC / cudarc runtime compilation in `gpu_port`.
pub const REG16_3_EXT_CUDA_SRC: &str = r#"
__device__ __forceinline__ unsigned char reg16_meet_i(unsigned char a, unsigned char b) {
    return (unsigned char)((a & b) & 0x0Fu);
}
__device__ __forceinline__ unsigned char reg16_inc_noncomm(unsigned char a, unsigned char b) {
    return (unsigned char)((0x01u | (b & 0x0Au) | (a & 0x04u)) & 0x0Fu);
}
__device__ __forceinline__ unsigned char reg16_wind_info(unsigned char x) {
    unsigned char n = x & 0x08u;
    unsigned char t = (x & 0x04u) & (n >> 1);
    unsigned char f = (x & 0x02u) & (t >> 1);
    return (unsigned char)((x | 0x08u | (n >> 1) | (t >> 1) | (f >> 1)) & 0x0Fu);
}
__device__ __forceinline__ unsigned int reg16_work(unsigned char x) {
    return 4u - (unsigned int)__popc(x & 0x0Fu);
}
__device__ __forceinline__ unsigned char reg16_fuse_ntf(unsigned char n_p, unsigned char t_p, unsigned char f_p) {
    return (unsigned char)(((n_p & 0x08u) | (t_p & 0x04u) | (f_p & 0x02u) | ((t_p & f_p) & 0x01u)) & 0x0Fu);
}
__device__ __forceinline__ unsigned char reg16_paradox_step(unsigned char x, unsigned char phase_bit) {
    unsigned char has_tf = (unsigned char)(((x >> 2) & (x >> 1)) & 0x01u);
    return (unsigned char)((phase_bit ^ has_tf) & 0x01u);
}
"#;

#[inline(always)]
pub const fn reg16_meet_i(a: u8, b: u8) -> u8 {
    (a & b) & 0x0F
}

#[inline(always)]
pub const fn reg16_join_i(a: u8, b: u8) -> u8 {
    (a | b) & 0x0F
}

#[inline(always)]
pub const fn reg16_leq_i(a: u8, b: u8) -> bool {
    ((a & 0x0F) & !(b & 0x0F)) == 0
}

#[inline(always)]
pub const fn reg16_inc_noncomm(a: u8, b: u8) -> u8 {
    (0x01 | (b & 0x0A) | (a & 0x04)) & 0x0F
}

#[inline(always)]
pub const fn reg16_wind_info(x: u8) -> u8 {
    let n = x & 0x08;
    let t = (x & 0x04) & (n >> 1);
    let f = (x & 0x02) & (t >> 1);
    (x | 0x08 | (n >> 1) | (t >> 1) | (f >> 1)) & 0x0F
}

#[inline(always)]
pub const fn reg16_work(x: u8) -> u32 {
    4 - (x & 0x0F).count_ones()
}

#[inline(always)]
pub const fn reg16_split_ntf(x: u8) -> (u8, u8, u8) {
    (x & 0x08, x & 0x05, x & 0x03)
}

#[inline(always)]
pub const fn reg16_fuse_ntf(n_p: u8, t_p: u8, f_p: u8) -> u8 {
    ((n_p & 0x08) | (t_p & 0x04) | (f_p & 0x02) | ((t_p & f_p) & 0x01)) & 0x0F
}

#[inline(always)]
pub const fn reg16_paradox_step(x: u8, phase_bit: u8) -> u8 {
    let has_tf = ((x >> 2) & (x >> 1)) & 0x01;
    (phase_bit ^ has_tf) & 0x01
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn exhaustive_reg16_3_invariants() {
        assert!(REG16_3_EXT_CUDA_SRC.contains("reg16_wind_info"));
        for x in 0u8..16 {
            let (n, t, f) = reg16_split_ntf(x);
            assert_eq!(reg16_fuse_ntf(n, t, f), x);

            let rx = reg16_inc_noncomm(x, x);
            assert_eq!(reg16_inc_noncomm(rx, rx), rx);
            assert_ne!(rx, 0);

            let wx = reg16_wind_info(x);
            assert!(reg16_leq_i(x, wx));
            if x != 0x0F {
                assert_ne!(wx, x);
                assert_eq!(reg16_work(wx) + 1, reg16_work(x));
            } else {
                assert_eq!(wx, 0x0F);
                assert_eq!(reg16_work(x), 0);
            }
            let mut cur = x;
            for _ in 0..reg16_work(x) {
                cur = reg16_wind_info(cur);
            }
            assert_eq!(cur, 0x0F);
        }
        assert_ne!(reg16_inc_noncomm(0x04, 0x02), reg16_inc_noncomm(0x02, 0x04));
        assert_eq!(reg16_inc_noncomm(0x0F, 0x0F), 0x0F);
        assert_eq!(reg16_paradox_step(0x06, 0), 1);
        assert_eq!(reg16_paradox_step(0x06, 1), 0);
    }
}
