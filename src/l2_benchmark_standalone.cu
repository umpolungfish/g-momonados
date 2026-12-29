/*
 * l2_benchmark_standalone.cu
 * 
 * Standalone L2 persistence benchmark for the SIXTEEN_3 LWE Hybrid Engine.
 * Compiles the kernel and harness together to access internal device pointers.
 * 
 * Build:
 *   nvcc -O3 -arch=sm_86 -std=c++17 -I./src \
 *        ./src/l2_benchmark_standalone.cu \
 *        -o l2_benchmark_standalone
 */

#include <cuda_runtime.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "l2_persistence_harness.cuh"

// ============================================================================
// SIXTEEN_3 Paraconsistent Tensor Engine (inlined from gpu_lwe_hybrid_engine.cu)
// ============================================================================

#define MAX_ARMS   8
#define MAX_M_DUAL 256

#define CUDA_CHECK(call)                                                       \
    do {                                                                       \
        cudaError_t err = (call);                                              \
        if (err != cudaSuccess) {                                              \
            fprintf(stderr, "CUDA error at %s:%d: %s\n", __FILE__, __LINE__,   \
                    cudaGetErrorString(err));                                  \
            exit(EXIT_FAILURE);                                                \
        }                                                                      \
    } while (0)

// SIXTEEN_3 bitmasks: N=1, F=2, T=4, B=8
__device__ __forceinline__ uint8_t s16_meet_t(uint8_t x, uint8_t y) {
    return (uint8_t)((x & y & 0x0Cu) | ((x | y) & 0x03u));
}

__device__ __forceinline__ uint8_t s16_truth_swap(uint8_t x) {
    return (uint8_t)((x & 0x09u) | ((x & 0x04u) >> 1) | ((x & 0x02u) << 1));
}

__device__ __forceinline__ uint8_t row_eval_3tier(
    int abs_res, int beta_nom, int beta_crowley, int beta_ext)
{
    if (abs_res <= beta_nom)     return 0x04u; // {T}          Tier 0: core
    if (abs_res <= beta_crowley) return 0x06u; // {T, F}       Tier 1: Crowley
    if (abs_res <= beta_ext)     return 0x07u; // {N, T, F}    Tier 2: sparse overflow
    return 0x02u;                              // {F}          rejected
}

// Problem configuration
#define Q_MLKEM   3329
#define M_ROWS    16
#define N_ARMS    3
#define ARM_STATES 81   // 3^4 per arm
#define TOTAL_STATES ((uint64_t)ARM_STATES * ARM_STATES * ARM_STATES)
#define WARMUP_ITERS  10
#define BENCH_ITERS   100

// Kernel
__global__ void gpu_lwe_hybrid_chunk_kernel(
    const int32_t* __restrict__ d_arm_tables,
    const int32_t* __restrict__ d_arm_offsets,
    const uint32_t* __restrict__ d_arm_sizes,
    const int32_t* __restrict__ d_b_proj,
    const int32_t* __restrict__ d_beta_nom,
    const int32_t* __restrict__ d_beta_crowley,
    const int32_t* __restrict__ d_beta_ext,
    int q,
    int m_dual,
    int n_arms,
    uint64_t start_idx,
    uint64_t chunk_count,
    int max_crowley_rows,
    int max_tier2_rows,
    uint64_t* __restrict__ out_global_indices,
    uint8_t*  __restrict__ out_states,
    uint8_t*  __restrict__ out_crowley_hits,
    uint8_t*  __restrict__ out_tier2_hits,
    uint32_t* __restrict__ out_count,
    uint32_t max_out)
{
    __shared__ int32_t s_b[MAX_M_DUAL];
    __shared__ int32_t s_bnom[MAX_M_DUAL];
    __shared__ int32_t s_bcrow[MAX_M_DUAL];
    __shared__ int32_t s_bext[MAX_M_DUAL];
    __shared__ int32_t s_aoff[MAX_ARMS];
    __shared__ uint32_t s_asize[MAX_ARMS];

    for (int i = threadIdx.x; i < m_dual; i += blockDim.x) {
        s_b[i]     = d_b_proj[i];
        s_bnom[i]  = d_beta_nom[i];
        s_bcrow[i] = d_beta_crowley[i];
        s_bext[i]  = d_beta_ext[i];
    }
    if (threadIdx.x < n_arms) {
        s_aoff[threadIdx.x]  = d_arm_offsets[threadIdx.x];
        s_asize[threadIdx.x] = d_arm_sizes[threadIdx.x];
    }
    __syncthreads();

    uint64_t local_idx = (uint64_t)blockIdx.x * (uint64_t)blockDim.x + (uint64_t)threadIdx.x;
    bool active = (local_idx < chunk_count);
    uint64_t global_idx = start_idx + local_idx;

    uint8_t acc = 0x0Cu; // topT = {T, B}
    int crowley_hits = 0;
    int tier2_hits = 0;

    if (active) {
        uint32_t arm_st[MAX_ARMS];
        uint64_t rem = global_idx;
        for (int a = n_arms - 1; a >= 0; --a) {
            uint32_t sz = s_asize[a];
            arm_st[a] = (uint32_t)(rem % (uint64_t)sz);
            rem /= (uint64_t)sz;
        }

        const int q_half = q / 2;
        for (int row = 0; row < m_dual; ++row) {
            int64_t sum = 0;
            #pragma unroll 4
            for (int a = 0; a < n_arms; ++a) {
                sum += d_arm_tables[s_aoff[a] + (int)arm_st[a] * m_dual + row];
            }
            int r = (int)((((int64_t)s_b[row] - sum) % q + q) % q);
            if (r > q_half) r -= q;
            int ar = (r < 0) ? -r : r;

            uint8_t ev = row_eval_3tier(ar, s_bnom[row], s_bcrow[row], s_bext[row]);
            if (ev == 0x06u) ++crowley_hits;
            if (ev == 0x07u) ++tier2_hits;
            acc = s16_meet_t(acc, ev);
            if ((acc & 0x04u) == 0u || crowley_hits > max_crowley_rows ||
                tier2_hits > max_tier2_rows) {
                acc = 0x02u;
                break;
            }
        }

        uint8_t s3 = s16_truth_swap(acc);
        if (s16_truth_swap(s3) != acc) acc = 0x02u;
    }

    bool hit = active && ((acc & 0x04u) != 0u);
    uint32_t mask = __ballot_sync(0xFFFFFFFFu, hit);
    if (mask == 0u) return;

    int lane = threadIdx.x & 31;
    int leader = __ffs(mask) - 1;
    uint32_t base = 0;
    if (lane == leader) base = atomicAdd(out_count, __popc(mask));
    base = __shfl_sync(0xFFFFFFFFu, base, leader);

    if (hit) {
        uint32_t rank = __popc(mask & ((1u << lane) - 1u));
        uint32_t out_i = base + rank;
        if (out_i < max_out) {
            out_global_indices[out_i] = global_idx;
            out_states[out_i]         = acc;
            out_crowley_hits[out_i]   = (uint8_t)(crowley_hits > 255 ? 255 : crowley_hits);
            out_tier2_hits[out_i]     = (uint8_t)(tier2_hits > 255 ? 255 : tier2_hits);
        }
    }
}

// Host-side precomputation
static void precompute_arm_table(
    const int32_t A[M_ROWS][12],
    int arm_idx,
    int32_t* P_out)
{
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

// Context struct for device pointers
struct BenchContext {
    int q;
    int m_dual;
    int n_arms;
    uint32_t max_out;
    
    int32_t*  d_arm_tables;
    int32_t*  d_arm_offsets;
    uint32_t* d_arm_sizes;
    int32_t*  d_b_proj;
    int32_t*  d_beta_nom;
    int32_t*  d_beta_crowley;
    int32_t*  d_beta_ext;
    uint64_t* d_out_indices;
    uint8_t*  d_out_states;
    uint8_t*  d_out_chits;
    uint8_t*  d_out_tier2;
    uint32_t* d_out_count;
    
    // Host copies for final retrieval
    uint64_t *h_out_indices;
    uint8_t  *h_out_states;
    uint8_t  *h_out_crowley;
    uint8_t  *h_out_tier2;
};

static void bench_init(BenchContext* ctx) {
    const size_t table_bytes = ARM_STATES * M_ROWS * sizeof(int32_t);
    int32_t *h_P0 = (int32_t*)malloc(table_bytes);
    int32_t *h_P1 = (int32_t*)malloc(table_bytes);
    int32_t *h_P2 = (int32_t*)malloc(table_bytes);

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

    precompute_arm_table(h_A, 0, h_P0);
    precompute_arm_table(h_A, 1, h_P1);
    precompute_arm_table(h_A, 2, h_P2);

    // Flatten arm tables
    int32_t *h_arm_tables_flat = (int32_t*)malloc(3 * table_bytes);
    memcpy(h_arm_tables_flat, h_P0, table_bytes);
    memcpy(h_arm_tables_flat + ARM_STATES * M_ROWS, h_P1, table_bytes);
    memcpy(h_arm_tables_flat + 2 * ARM_STATES * M_ROWS, h_P2, table_bytes);

    uint32_t h_arm_sizes[N_ARMS] = {ARM_STATES, ARM_STATES, ARM_STATES};
    int32_t h_offsets[N_ARMS];
    int32_t off = 0;
    for (int a = 0; a < N_ARMS; ++a) {
        h_offsets[a] = off;
        off += (int32_t)(h_arm_sizes[a] * (uint32_t)M_ROWS);
    }

    const int32_t h_b[M_ROWS] = {
        98, 308, 2293, 248, 3181, 273, 464, 1987,
        791, 243, 369, 1793, 3087, 1241, 221, 1469
    };

    int32_t h_beta_nom[M_ROWS];
    int32_t h_beta_crowley[M_ROWS];
    int32_t h_beta_ext[M_ROWS];
    for (int i = 0; i < M_ROWS; ++i) {
        h_beta_nom[i] = 1;
        h_beta_crowley[i] = 2;
        h_beta_ext[i] = 4;
    }

    ctx->q = Q_MLKEM;
    ctx->m_dual = M_ROWS;
    ctx->n_arms = N_ARMS;
    ctx->max_out = 1024;

    CUDA_CHECK(cudaMalloc(&ctx->d_arm_tables,   3 * table_bytes));
    CUDA_CHECK(cudaMalloc(&ctx->d_arm_offsets,  N_ARMS * sizeof(int32_t)));
    CUDA_CHECK(cudaMalloc(&ctx->d_arm_sizes,    N_ARMS * sizeof(uint32_t)));
    CUDA_CHECK(cudaMalloc(&ctx->d_b_proj,       M_ROWS * sizeof(int32_t)));
    CUDA_CHECK(cudaMalloc(&ctx->d_beta_nom,     M_ROWS * sizeof(int32_t)));
    CUDA_CHECK(cudaMalloc(&ctx->d_beta_crowley, M_ROWS * sizeof(int32_t)));
    CUDA_CHECK(cudaMalloc(&ctx->d_beta_ext,     M_ROWS * sizeof(int32_t)));
    CUDA_CHECK(cudaMalloc(&ctx->d_out_indices,  ctx->max_out * sizeof(uint64_t)));
    CUDA_CHECK(cudaMalloc(&ctx->d_out_states,   ctx->max_out * sizeof(uint8_t)));
    CUDA_CHECK(cudaMalloc(&ctx->d_out_chits,    ctx->max_out * sizeof(uint8_t)));
    CUDA_CHECK(cudaMalloc(&ctx->d_out_tier2,    ctx->max_out * sizeof(uint8_t)));
    CUDA_CHECK(cudaMalloc(&ctx->d_out_count,    sizeof(uint32_t)));

    CUDA_CHECK(cudaMemcpy(ctx->d_arm_tables,   h_arm_tables_flat, 3 * table_bytes, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(ctx->d_arm_offsets,  h_offsets,         N_ARMS * sizeof(int32_t), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(ctx->d_arm_sizes,    h_arm_sizes,       N_ARMS * sizeof(uint32_t), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(ctx->d_b_proj,       h_b,               M_ROWS * sizeof(int32_t), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(ctx->d_beta_nom,     h_beta_nom,        M_ROWS * sizeof(int32_t), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(ctx->d_beta_crowley, h_beta_crowley,    M_ROWS * sizeof(int32_t), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(ctx->d_beta_ext,     h_beta_ext,        M_ROWS * sizeof(int32_t), cudaMemcpyHostToDevice));

    ctx->h_out_indices = (uint64_t*)malloc(ctx->max_out * sizeof(uint64_t));
    ctx->h_out_states  = (uint8_t*)malloc(ctx->max_out * sizeof(uint8_t));
    ctx->h_out_crowley = (uint8_t*)malloc(ctx->max_out * sizeof(uint8_t));
    ctx->h_out_tier2   = (uint8_t*)malloc(ctx->max_out * sizeof(uint8_t));

    free(h_P0); free(h_P1); free(h_P2);
    free(h_arm_tables_flat);
}

static void bench_free(BenchContext* ctx) {
    cudaFree(ctx->d_arm_tables);
    cudaFree(ctx->d_arm_offsets);
    cudaFree(ctx->d_arm_sizes);
    cudaFree(ctx->d_b_proj);
    cudaFree(ctx->d_beta_nom);
    cudaFree(ctx->d_beta_crowley);
    cudaFree(ctx->d_beta_ext);
    cudaFree(ctx->d_out_indices);
    cudaFree(ctx->d_out_states);
    cudaFree(ctx->d_out_chits);
    cudaFree(ctx->d_out_tier2);
    cudaFree(ctx->d_out_count);
    free(ctx->h_out_indices);
    free(ctx->h_out_states);
    free(ctx->h_out_crowley);
    free(ctx->h_out_tier2);
}

static void launch_kernel(BenchContext* ctx) {
    const uint32_t tpb = 256u;
    const uint64_t blocks = (TOTAL_STATES + tpb - 1ull) / tpb;

    CUDA_CHECK(cudaMemsetAsync(ctx->d_out_count, 0, sizeof(uint32_t)));
    gpu_lwe_hybrid_chunk_kernel<<<(uint32_t)blocks, tpb>>>(
        ctx->d_arm_tables, ctx->d_arm_offsets, ctx->d_arm_sizes,
        ctx->d_b_proj, ctx->d_beta_nom, ctx->d_beta_crowley, ctx->d_beta_ext,
        ctx->q, ctx->m_dual, ctx->n_arms,
        0, TOTAL_STATES, 4, 2,
        ctx->d_out_indices, ctx->d_out_states, ctx->d_out_chits, ctx->d_out_tier2,
        ctx->d_out_count, ctx->max_out
    );
    CUDA_CHECK(cudaGetLastError());
}

static void run_final_sweep(BenchContext* ctx, uint32_t* out_n_hits) {
    CUDA_CHECK(cudaMemset(ctx->d_out_count, 0, sizeof(uint32_t)));
    const uint32_t tpb = 256u;
    const uint64_t blocks = (TOTAL_STATES + tpb - 1ull) / tpb;
    gpu_lwe_hybrid_chunk_kernel<<<(uint32_t)blocks, tpb>>>(
        ctx->d_arm_tables, ctx->d_arm_offsets, ctx->d_arm_sizes,
        ctx->d_b_proj, ctx->d_beta_nom, ctx->d_beta_crowley, ctx->d_beta_ext,
        ctx->q, ctx->m_dual, ctx->n_arms,
        0, TOTAL_STATES, 4, 2,
        ctx->d_out_indices, ctx->d_out_states, ctx->d_out_chits, ctx->d_out_tier2,
        ctx->d_out_count, ctx->max_out
    );
    CUDA_CHECK(cudaDeviceSynchronize());

    CUDA_CHECK(cudaMemcpy(out_n_hits, ctx->d_out_count, sizeof(uint32_t), cudaMemcpyDeviceToHost));
    uint32_t copy_n = (*out_n_hits < ctx->max_out) ? *out_n_hits : ctx->max_out;
    if (copy_n > 0) {
        CUDA_CHECK(cudaMemcpy(ctx->h_out_indices, ctx->d_out_indices, copy_n * sizeof(uint64_t), cudaMemcpyDeviceToHost));
        CUDA_CHECK(cudaMemcpy(ctx->h_out_states,  ctx->d_out_states,  copy_n * sizeof(uint8_t),  cudaMemcpyDeviceToHost));
        CUDA_CHECK(cudaMemcpy(ctx->h_out_crowley, ctx->d_out_chits,   copy_n * sizeof(uint8_t),  cudaMemcpyDeviceToHost));
        CUDA_CHECK(cudaMemcpy(ctx->h_out_tier2,   ctx->d_out_tier2,   copy_n * sizeof(uint8_t),  cudaMemcpyDeviceToHost));
    }
}

int main() {
    printf("=== SIXTEEN_3 LWE Hybrid Engine: L2 Persistence Benchmark ===\n");
    printf("RTX 4070 (SM 89) target, compiling for SM 86 compatibility\n");
    printf("State space: 3^12 = %llu states\n\n", (unsigned long long)TOTAL_STATES);

    BenchContext ctx;
    bench_init(&ctx);

    // Calculate working set size
    size_t table_bytes = ARM_STATES * M_ROWS * sizeof(int32_t);
    size_t working_bytes = 3 * table_bytes
                          + M_ROWS * sizeof(int32_t) * 4
                          + 1024 * (sizeof(uint64_t) + 3 * sizeof(uint8_t))
                          + sizeof(uint32_t);

    printf("Working set size: %.2f MB (RTX 4070 L2 cache: 36 MB, max persist: 32 MB)\n\n", 
           working_bytes / (1024.0 * 1024.0));

    // Run benchmark
    printf("Running L2 persistence benchmark (WARMUP=%d, BENCH=%d)...\n\n", 
           WARMUP_ITERS, BENCH_ITERS);

    auto launch_fn = [&ctx]() { launch_kernel(&ctx); };

    BenchMetrics metrics = run_l2_bench_with_reset(
        launch_fn,
        ctx.d_arm_tables,
        working_bytes,
        ctx.d_out_count,
        sizeof(uint32_t),
        WARMUP_ITERS, BENCH_ITERS
    );

    print_bench_metrics(metrics, "SIXTEEN_3 LWE Hybrid Engine (RTX 4070)");

    // Final sweep for survivors
    printf("Final sweep for survivors...\n");
    uint32_t n_hits = 0;
    run_final_sweep(&ctx, &n_hits);

    printf("Total survivors: %u\n", n_hits);
    for (uint32_t i = 0; i < n_hits && i < 10; ++i) {
        const char* label = (ctx.h_out_states[i] == 0x04) ? "Pure {T}" :
                           (ctx.h_out_states[i] == 0x06) ? "Crowley {T,F}" :
                           (ctx.h_out_states[i] == 0x07) ? "Tier2 {N,T,F}" : "Other";
        printf("  Survivor[%u]: global_idx=%llu, state=0x%02X (%s), crowley=%u, tier2=%u\n",
               i, (unsigned long long)ctx.h_out_indices[i], ctx.h_out_states[i], label,
               ctx.h_out_crowley[i], ctx.h_out_tier2[i]);
    }

    bench_free(&ctx);
    return 0;
}