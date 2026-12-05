#pragma once
#include <stdint.h>

#define GMOM_IPC_MAGIC 0x474D4F32u
#define GMOM_IPC_RING_CAP 256u

struct CrystalIpcSlot {
    uint32_t crystal_addr;
    uint8_t  reg16_state;
    uint8_t  phase_bit;
    uint8_t  work_rem;
    uint8_t  flags;
    uint64_t mu_delta_tag;
    uint64_t sic_masses_q32[4];
};

struct CrystalRingHeader {
    uint32_t magic;
    uint32_t capacity;
    uint32_t head;
    uint32_t tail;
    uint32_t calm_bank[16];
};

#ifdef __CUDA_ARCH__
__device__ __forceinline__ uint32_t calm_join_reg16(CrystalRingHeader *hdr, uint32_t idx, uint8_t reg16) {
    return atomicOr(&hdr->calm_bank[idx & 15u], static_cast<uint32_t>(reg16 & 0x0Fu));
}
#endif
