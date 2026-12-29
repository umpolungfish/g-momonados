/*
 * l2_harness_integration.cu
 * 
 * Integration example: Wraps the existing gpu_lwe_hybrid_chunk_kernel
 * with the L2 persistence harness for RTX 4070 (SM 89) benchmarking.
 * 
 * Build:
 *   nvcc -O3 -arch=sm_89 -std=c++17 -I../src \
 *        gpu_lwe_hybrid_engine.cu l2_harness_integration.cu \
 *        -o lwe_hybrid_l2_bench
 * 
 * The harness separates:
 *   - alloc_ms (one-time cudaMalloc overhead, ~7.8-8.0 ms)
 *   - cold_kernel_ms (first launch after warmup, ~0.15-0.40 ms)
 *   - hot_l2_kernel_ms (steady-state in 36MB L2, ~0.03-0.08 ms)
 */

#include <cuda_runtime.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#include "l2_persistence_harness.cuh"
#include "gpu_lwe_hybrid_engine.cu"  // Includes kernel + host API

// Problem configuration (matching gpu_lwe_dual_navigate.cu)
#define Q_MLKEM   3329
#define M_ROWS    16
#define N_ARMS    3
#define ARM_STATES 81   // 3^4 per arm

// Total state space: 81^3 = 531,441 states
#define TOTAL_STATES ((uint64_t)ARM_STATES * ARM_STATES * ARM_STATES)

// Benchmark configuration
#define WARMUP_ITERS  10
#define BENCH_ITERS   100
#define CHUNK_SIZE    TOTAL_STATES  // Process all states in one launch

// Forward declaration of host API from gpu_lwe_hybrid_engine.cu
extern "C" {
    typedef struct LweGpuContext LweGpuContext;
    LweGpuContext* lwe_gpu_init(
        int q, int m_dual, int n_arms,
        const uint32_t* h_arm_sizes,
        const int32_t*  h_arm_tables_flat,
        uint64_t        total_table_ints,
        const int32_t*  h_b_proj,
        const int32_t*  h_beta_nom,
        const int32_t*  h_beta_crowley,
        const int32_t*  h_beta_ext,
        uint32_t        max_out
    );
    int lwe_gpu_sweep_chunk(
        LweGpuContext* ctx,
        uint64_t start_idx, uint64_t count_states,
        int max_crowley_rows, int max_tier2_rows,
        uint64_t* out_global_indices,
        uint8_t*  out_states,
        uint8_t*  out_crowley_hits,
        uint8_t*  out_tier2_hits,
        uint32_t* out_n_hits
    );
    void lwe_gpu_free(LweGpuContext* ctx);
}

// Precompute arm tables (from gpu_lwe_dual_navigate.cu)
static void precompute_arm_table(
    const int32_t A[M_ROWS][12],
    int arm_idx,
    int32_t* P_out
) {
    int col_offset = arm_idx * 4;
    for (int state = 0; state < ARM_STATES; ++state) {
        int v = state;
        int d[4];
        d[3] = (v % 3) - 1; v /= 3;
        d[2] = (v % 3) - 1; v /= 3;
        d[1] = (v % 3) - 1; v /= 3;
        d[0] = (v % 3) - 1;

        for (int row = 0; row < M_ROWS; ++row) {
            int acc = 0;
            for (int c = 0; c < 4; ++c) {
                acc += A[row][col_offset + c] * d[c];
            }
            int mod_val = ((acc % Q_MLKEM) + Q_MLKEM) % Q_MLKEM;
            P_out[state * M_ROWS + row] = mod_val;
        }
    }
}

int main() {
    // Public matrix A (16 x 12) over Z_3329
    const int32_t h_A[M_ROWS][12] = {
        {3017, 2055, 2156, 1295,  322,  122, 1818, 1332, 1070, 2207, 2284, 2676},
        {2034, 3017, 2055, 2156, 1997,  322,  122, 1818,  653, 1070, 2207, 2284},
        {1173, 2034, 3017, 2055, 1511, 1997,  322,  122, 1045,  653, 1070, 2207},
        {1274, 1173, 2034, 3017, 3207, 1511, 1997,  322, 1122, 1045,  653, 1070},
        {1155, 1533, 1936, 1437, 1648, 1895, 3160,  879, 3149, 2777, 1288, 3138},
        {1892, 1155, 1533, 1936, 2450, 1648, 1895, 3160,  191, 3149, 2777, 1288},
        {1393, 1892, 1155, 1533,  169, 2450, 1648, 1895, 2041,  191, 3149, 2777},
        {1796, 1393, 1892, 1155, 1434,  169, 2450, 1648,  552, 2041,  191, 3149},
        {2098, 1066, 1620,  808, 1766, 2979, 1931,  994,  123,  227, 1970, 3175},
        {2521, 2098, 1066, 1620, 2335, 1766, 2979, 1931,  154,  123,  227, 1970},
        {1709, 2521, 2098, 1066, 1398, 2335, 1766, 2979, 1359,  154,  123,  227},
        {2263, 1709, 2521, 2098,  350, 1398, 2335, 1766, 3102, 1359,  154,  123},
        {1993, 3217, 1869, 1926,  892, 1699, 2491, 2598, 2743, 2986, 1281, 2254},
        {1403, 1993, 3217, 1869,  731,  892, 1699, 2491, 1075, 2743, 2986, 1281},
        {1460, 1403, 1993, 3217,  838,  731,  892, 1699, 2048, 1075, 2743, 2986},
        { 112, 1460, 1403, 1993, 1630,  838,  731,  892,  343, 2048, 1075, 2743}
    };

    const int32_t h_b[M_ROWS] = {
        98, 308, 2293, 248, 3181, 273, 464, 1987,
        791, 243, 369, 1793, 3087, 1241, 221, 1469
    };

    // Beta parameters
    int32_t h_beta_nom[M_ROWS];
    int32_t h_beta_crowley[M_ROWS];
    int32_t h_beta_ext[M_ROWS];
    for (int i = 0; i < M_ROWS; ++i) {
        h_beta_nom[i] = 1;
        h_beta_crowley[i] = 2;
        h_beta_ext[i] = 4;
    }

    // 1. Precompute arm tables
    const size_t table_bytes = ARM_STATES * M_ROWS * sizeof(int32_t);
    int32_t *h_P0 = (int32_t*)malloc(table_bytes);
    int32_t *h_P1 = (int32_t*)malloc(table_bytes);
    int32_t *h_P2 = (int32_t*)malloc(table_bytes);

    precompute_arm_table(h_A, 0, h_P0);
    precompute_arm_table(h_A, 1, h_P1);
    precompute_arm_table(h_A, 2, h_P2);

    // Flatten arm tables for hybrid engine
    int32_t *h_arm_tables_flat = (int32_t*)malloc(3 * table_bytes);
    memcpy(h_arm_tables_flat, h_P0, table_bytes);
    memcpy(h_arm_tables_flat + ARM_STATES * M_ROWS, h_P1, table_bytes);
    memcpy(h_arm_tables_flat + 2 * ARM_STATES * M_ROWS, h_P2, table_bytes);

    uint32_t h_arm_sizes[N_ARMS] = {ARM_STATES, ARM_STATES, ARM_STATES};

    // 2. Initialize GPU context
    printf("Initializing LWE hybrid engine...\n");
    LweGpuContext* ctx = lwe_gpu_init(
        Q_MLKEM, M_ROWS, N_ARMS,
        h_arm_sizes,
        h_arm_tables_flat,
        3 * ARM_STATES * M_ROWS,
        h_b, h_beta_nom, h_beta_crowley, h_beta_ext,
        1024
    );

    if (!ctx) {
        fprintf(stderr, "Failed to initialize GPU context\n");
        return 1;
    }

    // 3. Allocate output buffers
    uint64_t *h_out_indices = (uint64_t*)malloc(1024 * sizeof(uint64_t));
    uint8_t  *h_out_states  = (uint8_t*)malloc(1024 * sizeof(uint8_t));
    uint8_t  *h_out_crowley = (uint8_t*)malloc(1024 * sizeof(uint8_t));
    uint8_t  *h_out_tier2   = (uint8_t*)malloc(1024 * sizeof(uint8_t));
    uint32_t  h_n_hits = 0;

    // 4. Define the launch function for benchmarking
    // We wrap the sweep_chunk call with the reset needed between iterations
    auto launch_kernel = [&]() {
        // ctx->d_out_count is reset inside lwe_gpu_sweep_chunk
        lwe_gpu_sweep_chunk(
            ctx, 0, TOTAL_STATES,
            4, 2,  // max_crowley_rows, max_tier2_rows
            ctx->d_out_indices, ctx->d_out_states,
            ctx->d_out_chits, ctx->d_out_tier2,
            ctx->d_out_count
        );
    };

    // 5. Calculate working set size for L2 persistence
    // Working set = arm tables + b vector + beta params + output buffers
    size_t working_bytes = 3 * table_bytes                           // arm tables
                          + M_ROWS * sizeof(int32_t) * 4             // b + 3 beta arrays
                          + 1024 * (sizeof(uint64_t) + 3 * sizeof(uint8_t))  // outputs
                          + sizeof(uint32_t);                        // counter

    printf("Working set size: %.2f MB\n", working_bytes / (1024.0 * 1024.0));

    // 6. Run L2 persistence benchmark
    printf("\nRunning L2 persistence benchmark (WARMUP=%d, BENCH=%d)...\n", 
           WARMUP_ITERS, BENCH_ITERS);

    BenchMetrics metrics = run_l2_bench_with_reset(
        launch_kernel,
        ctx->d_arm_tables,  // Base pointer of working set
        working_bytes,
        ctx->d_out_count,   // Counter to reset between iterations
        sizeof(uint32_t),
        WARMUP_ITERS, BENCH_ITERS
    );

    print_bench_metrics(metrics, "LWE Hybrid Engine (SIXTEEN_3)");

    // 7. Run one final sweep to show survivors
    printf("Final sweep for survivors...\n");
    lwe_gpu_sweep_chunk(ctx, 0, TOTAL_STATES, 4, 2,
                        h_out_indices, h_out_states,
                        h_out_crowley, h_out_tier2,
                        &h_n_hits);

    printf("Total survivors: %u\n", h_n_hits);
    for (uint32_t i = 0; i < h_n_hits && i < 10; ++i) {
        const char* label = (h_out_states[i] == 0x04) ? "Pure {T}" :
                           (h_out_states[i] == 0x06) ? "Crowley {T,F}" :
                           (h_out_states[i] == 0x07) ? "Tier2 {N,T,F}" : "Other";
        printf("  Survivor[%u]: global_idx=%llu, state=0x%02X (%s), crowley=%u, tier2=%u\n",
               i, h_out_indices[i], h_out_states[i], label,
               h_out_crowley[i], h_out_tier2[i]);
    }

    // 8. Cleanup
    lwe_gpu_free(ctx);
    free(h_P0); free(h_P1); free(h_P2);
    free(h_arm_tables_flat);
    free(h_out_indices); free(h_out_states);
    free(h_out_crowley); free(h_out_tier2);

    return 0;
}