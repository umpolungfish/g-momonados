#pragma once
#include <stdint.h>

// G-mOMonadOS Reg16_3 Re-entrant Trilattice extensions.
// Bit layout: bit0 = T_c/B, bit1 = F_c/F, bit2 = t_nc/T, bit3 = f_nc/N.

__device__ __host__ __forceinline__ uint8_t reg16_meet_i(uint8_t a, uint8_t b) {
    return static_cast<uint8_t>((a & b) & 0x0Fu);
}

__device__ __host__ __forceinline__ uint8_t reg16_inc_noncomm(uint8_t a, uint8_t b) {
    return static_cast<uint8_t>((0x01u | (b & 0x0Au) | (a & 0x04u)) & 0x0Fu);
}

__device__ __host__ __forceinline__ uint8_t reg16_wind_info(uint8_t x) {
    uint8_t n = x & 0x08u;
    uint8_t t = (x & 0x04u) & (n >> 1);
    uint8_t f = (x & 0x02u) & (t >> 1);
    return static_cast<uint8_t>((x | 0x08u | (n >> 1) | (t >> 1) | (f >> 1)) & 0x0Fu);
}

__device__ __host__ __forceinline__ uint32_t reg16_work(uint8_t x) {
#ifdef __CUDA_ARCH__
    return 4u - static_cast<uint32_t>(__popc(x & 0x0Fu));
#else
    uint8_t v = x & 0x0Fu;
    uint32_t c = 0;
    while (v) { c += (v & 1u); v >>= 1; }
    return 4u - c;
#endif
}

__device__ __host__ __forceinline__ void reg16_split_ntf(
    uint8_t x, uint8_t &n_p, uint8_t &t_p, uint8_t &f_p
) {
    n_p = static_cast<uint8_t>(x & 0x08u);
    t_p = static_cast<uint8_t>(x & 0x05u);
    f_p = static_cast<uint8_t>(x & 0x03u);
}

__device__ __host__ __forceinline__ uint8_t reg16_fuse_ntf(
    uint8_t n_p, uint8_t t_p, uint8_t f_p
) {
    return static_cast<uint8_t>(
        ((n_p & 0x08u) | (t_p & 0x04u) | (f_p & 0x02u) | ((t_p & f_p) & 0x01u)) & 0x0Fu
    );
}

__device__ __host__ __forceinline__ uint8_t reg16_paradox_step(uint8_t x, uint8_t phase_bit) {
    uint8_t has_tf = static_cast<uint8_t>(((x >> 2) & (x >> 1)) & 0x01u);
    return static_cast<uint8_t>((phase_bit ^ has_tf) & 0x01u);
}
