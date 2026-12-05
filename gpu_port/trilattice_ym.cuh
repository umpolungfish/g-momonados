#pragma once
#include <math.h>
#include <stdint.h>

__device__ __host__ __forceinline__ double ym_q4d() {
    return 729.0 / 2704.0;
}

__device__ __host__ __forceinline__ double ym_kappa() {
    return 2.0 * log(52.0 / 27.0);
}

__device__ __host__ __forceinline__ uint64_t ym_spectral_weld_steps(double delta_latt) {
    return static_cast<uint64_t>(ceil(ym_kappa() / delta_latt)) + 1ULL;
}

__device__ __host__ __forceinline__ double ym_dobrushin_alpha(double beta) {
    return 18.0 * (1.0 - exp(-12.0 * beta));
}
