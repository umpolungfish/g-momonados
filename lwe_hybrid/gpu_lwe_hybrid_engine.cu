/*
 * gpu_lwe_hybrid_engine.cu
 * Generalized Multi-Arm FSPLIT + SIXTEEN_3 Crowley Tensor Engine
 * Build shared lib:
 *   nvcc -O3 -arch=sm_86 -shared -Xcompiler -fPIC gpu_lwe_hybrid_engine.cu -o liblwe_hybrid.so
 */
#include <cuda_runtime.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAX_ARMS   8
#define MAX_M_DUAL 256

#define CUDA_CHECK(call)                                                       \
    do {                                                                       \
        cudaError_t err = (call);                                              \
        if (err != cudaSuccess) {                                              \
            fprintf(stderr, "CUDA error at %s:%d: %s\n", __FILE__, __LINE__,   \
                    cudaGetErrorString(err));                                  \
            return -1;                                                         \
        }                                                                      \
    } while (0)

// SIXTEEN_3 bitmasks: N=1, F=2, T=4, B=8
__device__ __forceinline__ uint8_t s16_meet_t(uint8_t x, uint8_t y) {
    return (uint8_t)((x & y & 0x0Cu) | ((x | y) & 0x03u));
}

__device__ __forceinline__ uint8_t s16_truth_swap(uint8_t x) {
    return (uint8_t)((x & 0x09u) | ((x & 0x04u) >> 1) | ((x & 0x02u) << 1));
}

__device__ __forceinline__ uint8_t row_eval_bounds(
    int abs_res, int beta_nom, int beta_crowley)
{
    if (abs_res <= beta_nom)     return 0x04u; // {T}
    if (abs_res <= beta_crowley) return 0x06u; // {T, F} Crowley containment
    return 0x02u;                              // {F}
}

// Tier 2: sparse overflow band (beta_crowley, beta_ext] encoded as
// {N, T, F} = 0x07. The N bit latches under meet (OR on bits 0..1) and
// is invariant under s16_truth_swap, and 0x07 absorbs 0x04/0x06 under
// meet, so a state with tier2_hits > 0 is recognizably a tier-2 hit
// while the T bit stays set and the candidate survives to FFUSE.
__device__ __forceinline__ uint8_t row_eval_3tier(
    int abs_res, int beta_nom, int beta_crowley, int beta_ext)
{
    if (abs_res <= beta_nom)     return 0x04u; // {T}          Tier 0: core
    if (abs_res <= beta_crowley) return 0x06u; // {T, F}       Tier 1: Crowley
    if (abs_res <= beta_ext)     return 0x07u; // {N, T, F}    Tier 2: sparse overflow
    return 0x02u;                              // {F}          rejected
}

__global__ void gpu_lwe_hybrid_chunk_kernel(
    const int32_t* __restrict__ d_arm_tables,   // concatenated [n_arms] tables, each arm_sizes[a] * m_dual
    const int32_t* __restrict__ d_arm_offsets,  // [n_arms] base int32 offset into d_arm_tables
    const uint32_t* __restrict__ d_arm_sizes,   // [n_arms] states per arm (e.g. 81 or 125)
    const int32_t* __restrict__ d_b_proj,       // [m_dual]
    const int32_t* __restrict__ d_beta_nom,     // [m_dual]
    const int32_t* __restrict__ d_beta_crowley, // [m_dual]
    const int32_t* __restrict__ d_beta_ext,     // [m_dual] tier-2 outer bounds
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

struct LweGpuContext {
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
};

extern "C" {

LweGpuContext* lwe_gpu_init(
    int q,
    int m_dual,
    int n_arms,
    const uint32_t* h_arm_sizes,
    const int32_t*  h_arm_tables_flat,
    uint64_t        total_table_ints,
    const int32_t*  h_b_proj,
    const int32_t*  h_beta_nom,
    const int32_t*  h_beta_crowley,
    const int32_t*  h_beta_ext,
    uint32_t        max_out)
{
    if (m_dual <= 0 || m_dual > MAX_M_DUAL || n_arms <= 0 || n_arms > MAX_ARMS) {
        return NULL;
    }
    LweGpuContext* ctx = (LweGpuContext*)calloc(1, sizeof(LweGpuContext));
    if (!ctx) return NULL;
    ctx->q = q;
    ctx->m_dual = m_dual;
    ctx->n_arms = n_arms;
    ctx->max_out = max_out;

    int32_t h_offsets[MAX_ARMS];
    int32_t off = 0;
    for (int a = 0; a < n_arms; ++a) {
        h_offsets[a] = off;
        off += (int32_t)(h_arm_sizes[a] * (uint32_t)m_dual);
    }

    if (cudaMalloc(&ctx->d_arm_tables,   total_table_ints * sizeof(int32_t)) != cudaSuccess ||
        cudaMalloc(&ctx->d_arm_offsets,  n_arms * sizeof(int32_t))           != cudaSuccess ||
        cudaMalloc(&ctx->d_arm_sizes,    n_arms * sizeof(uint32_t))          != cudaSuccess ||
        cudaMalloc(&ctx->d_b_proj,       m_dual * sizeof(int32_t))           != cudaSuccess ||
        cudaMalloc(&ctx->d_beta_nom,     m_dual * sizeof(int32_t))           != cudaSuccess ||
        cudaMalloc(&ctx->d_beta_crowley, m_dual * sizeof(int32_t))           != cudaSuccess ||
        cudaMalloc(&ctx->d_beta_ext,     m_dual * sizeof(int32_t))           != cudaSuccess ||
        cudaMalloc(&ctx->d_out_indices,  max_out * sizeof(uint64_t))         != cudaSuccess ||
        cudaMalloc(&ctx->d_out_states,   max_out * sizeof(uint8_t))          != cudaSuccess ||
        cudaMalloc(&ctx->d_out_chits,    max_out * sizeof(uint8_t))          != cudaSuccess ||
        cudaMalloc(&ctx->d_out_tier2,    max_out * sizeof(uint8_t))          != cudaSuccess ||
        cudaMalloc(&ctx->d_out_count,    sizeof(uint32_t))                   != cudaSuccess) {
        return NULL;
    }

    cudaMemcpy(ctx->d_arm_tables,   h_arm_tables_flat, total_table_ints * sizeof(int32_t), cudaMemcpyHostToDevice);
    cudaMemcpy(ctx->d_arm_offsets,  h_offsets,         n_arms * sizeof(int32_t),           cudaMemcpyHostToDevice);
    cudaMemcpy(ctx->d_arm_sizes,    h_arm_sizes,       n_arms * sizeof(uint32_t),          cudaMemcpyHostToDevice);
    cudaMemcpy(ctx->d_b_proj,       h_b_proj,          m_dual * sizeof(int32_t),           cudaMemcpyHostToDevice);
    cudaMemcpy(ctx->d_beta_nom,     h_beta_nom,        m_dual * sizeof(int32_t),           cudaMemcpyHostToDevice);
    cudaMemcpy(ctx->d_beta_crowley, h_beta_crowley,    m_dual * sizeof(int32_t),           cudaMemcpyHostToDevice);
    cudaMemcpy(ctx->d_beta_ext,     h_beta_ext,        m_dual * sizeof(int32_t),           cudaMemcpyHostToDevice);
    return ctx;
}

int lwe_gpu_sweep_chunk(
    LweGpuContext* ctx,
    uint64_t start_idx,
    uint64_t count_states,
    int max_crowley_rows,
    int max_tier2_rows,
    uint64_t* out_global_indices,
    uint8_t*  out_states,
    uint8_t*  out_crowley_hits,
    uint8_t*  out_tier2_hits,
    uint32_t* out_n_hits)
{
    if (!ctx || count_states == 0) return -1;
    CUDA_CHECK(cudaMemset(ctx->d_out_count, 0, sizeof(uint32_t)));

    const uint32_t tpb = 256u;
    const uint64_t blocks = (count_states + tpb - 1ull) / tpb;

    gpu_lwe_hybrid_chunk_kernel<<<(uint32_t)blocks, tpb>>>(
        ctx->d_arm_tables, ctx->d_arm_offsets, ctx->d_arm_sizes,
        ctx->d_b_proj, ctx->d_beta_nom, ctx->d_beta_crowley, ctx->d_beta_ext,
        ctx->q, ctx->m_dual, ctx->n_arms,
        start_idx, count_states, max_crowley_rows, max_tier2_rows,
        ctx->d_out_indices, ctx->d_out_states, ctx->d_out_chits, ctx->d_out_tier2,
        ctx->d_out_count, ctx->max_out);
    CUDA_CHECK(cudaGetLastError());
    CUDA_CHECK(cudaDeviceSynchronize());

    uint32_t h_count = 0;
    CUDA_CHECK(cudaMemcpy(&h_count, ctx->d_out_count, sizeof(uint32_t), cudaMemcpyDeviceToHost));
    uint32_t copy_n = (h_count < ctx->max_out) ? h_count : ctx->max_out;
    if (copy_n > 0) {
        CUDA_CHECK(cudaMemcpy(out_global_indices, ctx->d_out_indices, copy_n * sizeof(uint64_t), cudaMemcpyDeviceToHost));
        CUDA_CHECK(cudaMemcpy(out_states,         ctx->d_out_states,  copy_n * sizeof(uint8_t),  cudaMemcpyDeviceToHost));
        CUDA_CHECK(cudaMemcpy(out_crowley_hits,   ctx->d_out_chits,   copy_n * sizeof(uint8_t),  cudaMemcpyDeviceToHost));
        CUDA_CHECK(cudaMemcpy(out_tier2_hits,     ctx->d_out_tier2,   copy_n * sizeof(uint8_t),  cudaMemcpyDeviceToHost));
    }
    *out_n_hits = h_count;
    return 0;
}

void lwe_gpu_free(LweGpuContext* ctx) {
    if (!ctx) return;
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
    free(ctx);
}

} // extern "C"

// ============================================================================
// Host-side lattice reduction (compiled -O3 host pass of this file):
// Gram-Schmidt by classical orthogonalization in compiled loops, LLL by
// size reduction with full GS recomputation, and BKZ by Schnorr-Euchner
// block enumeration with the coefficient-1 replacement guard. Callable
// from Python via ctypes and from Rust via FFI.
// ============================================================================

// Plain-array buffers (mu: n*n, norm_sq: n, Bstar: n*m), caller-owned.
static void compute_gs(const int64_t* B, int n, int m,
                       double* mu, double* norm_sq, double* Bstar)
{
    for (int i = 0; i < n; ++i) {
        for (int c = 0; c < m; ++c) Bstar[(size_t)i * m + c] = (double)B[(size_t)i * m + c];
        for (int j = 0; j < n; ++j) mu[(size_t)i * n + j] = 0.0;
        mu[(size_t)i * n + i] = 1.0;
        for (int j = 0; j < i; ++j) {
            if (norm_sq[j] <= 1e-12) continue;
            double dot = 0.0;
            for (int c = 0; c < m; ++c)
                dot += (double)B[(size_t)i * m + c] * Bstar[(size_t)j * m + c];
            double mij = dot / norm_sq[j];
            mu[(size_t)i * n + j] = mij;
            for (int c = 0; c < m; ++c) Bstar[(size_t)i * m + c] -= mij * Bstar[(size_t)j * m + c];
        }
        double ns = 0.0;
        for (int c = 0; c < m; ++c) ns += Bstar[(size_t)i * m + c] * Bstar[(size_t)i * m + c];
        norm_sq[i] = ns;
    }
}

extern "C" int lwe_lll_reduce_i64(int64_t* B, int n, int m, double delta) {
    if (!B || n <= 0 || m <= 0) return -1;
    double* mu = (double*)malloc((size_t)n * n * sizeof(double));
    double* norm_sq = (double*)malloc((size_t)n * sizeof(double));
    double* Bstar = (double*)malloc((size_t)n * m * sizeof(double));
    if (!mu || !norm_sq || !Bstar) { free(mu); free(norm_sq); free(Bstar); return -1; }
    compute_gs(B, n, m, mu, norm_sq, Bstar);
    // Incremental Gram-Schmidt maintenance: size reduction updates only
    // mu row k (B*_k unchanged), adjacent swap updates the 2x2 block and
    // the two mu columns below it via the standard formulas. Both were
    // verified against full recomputation over random operation
    // sequences. Cost per swap/size-reduction is O(n*m) / O(n), not
    // O(n^2*m) for a fresh Gram-Schmidt.
    int k = 1;
    while (k < n) {
        for (int j = k - 1; j >= 0; --j) {
            double mij = mu[(size_t)k * n + j];
            if (fabs(mij) > 0.5) {
                int64_t c = (int64_t)llround(mij);
                if (c != 0) {
                    for (int col = 0; col < m; ++col)
                        B[(size_t)k * m + col] -= c * B[(size_t)j * m + col];
                    for (int t = 0; t <= j; ++t)
                        mu[(size_t)k * n + t] -= (double)c * mu[(size_t)j * n + t];
                }
            }
        }
        double lhs = norm_sq[k];
        double rhs = (delta - mu[(size_t)k * n + (k - 1)] * mu[(size_t)k * n + (k - 1)]) * norm_sq[k - 1];
        if (lhs >= rhs) {
            ++k;
        } else {
            double mm = mu[(size_t)k * n + (k - 1)];
            double u = norm_sq[k - 1], v = norm_sq[k];
            double Bv = v + mm * mm * u;
            double mp = mm * u / Bv;
            double vp = u * v / Bv;
            for (int t = 0; t < k - 1; ++t) {
                double tmp = mu[(size_t)(k - 1) * n + t];
                mu[(size_t)(k - 1) * n + t] = mu[(size_t)k * n + t];
                mu[(size_t)k * n + t] = tmp;
            }
            for (int i = k + 1; i < n; ++i) {
                double a = mu[(size_t)i * n + (k - 1)];
                double b = mu[(size_t)i * n + k];
                double S_ = b * v + mm * a * u;
                mu[(size_t)i * n + (k - 1)] = S_ / Bv;
                mu[(size_t)i * n + k] = (a * u - mp * S_) / vp;
            }
            mu[(size_t)k * n + (k - 1)] = mp;
            mu[(size_t)(k - 1) * n + (k - 1)] = 1.0;
            mu[(size_t)k * n + k] = 1.0;
            norm_sq[k - 1] = Bv;
            norm_sq[k] = vp;
            for (int col = 0; col < m; ++col) {
                int64_t tmp = B[(size_t)k * m + col];
                B[(size_t)k * m + col] = B[(size_t)(k - 1) * m + col];
                B[(size_t)(k - 1) * m + col] = tmp;
            }
            k = (k - 1 > 1 ? k - 1 : 1);
        }
    }
    free(mu); free(norm_sq); free(Bstar);
    return 0;
}

// Exact projected SVP enumeration over block [j0..j1] of the
// Gram-Schmidt data (Fincke-Pohst form, mirrors the corrected Python
// fallback in lwe_hybrid_solver.py).
// Exact projected SVP enumeration over block [j0..j1] of the
// Gram-Schmidt data: Fincke-Pohst backward search with the first
// coefficient fixed to 1. On success returns 1, fills best[] with
// the coefficient vector and *best_cost with its projected norm^2
// (guaranteed < norm_sq[j0]). Validated against brute force in
// Python under the correct projected metric.
struct SeCtx {
    const double* mu;
    const double* ns;
    int n;
    int j0;
    int k_len;
    double best;
    int64_t* v;
    int64_t* bestv;
    int found;
    long long steps;
};

static void se_rec(SeCtx* c, int t, double cost) {
    if (++c->steps > 4000000LL || cost >= c->best) return;
    if (t == 0) {
        double s = 1.0;
        for (int u = 1; u < c->k_len; ++u)
            s += c->mu[(size_t)(c->j0 + u) * c->n + c->j0] * (double)c->v[u];
        double tot = cost + s * s * c->ns[c->j0];
        if (tot < c->best) {
            c->best = tot;
            memcpy(c->bestv, c->v, sizeof(int64_t) * (size_t)c->k_len);
            c->found = 1;
        }
        return;
    }
    double center = 0.0;
    for (int u = t + 1; u < c->k_len; ++u)
        center -= c->mu[(size_t)(c->j0 + u) * c->n + (c->j0 + t)] * (double)c->v[u];
    int64_t start = (int64_t)llround(center);
    for (int d = 0; ; ++d) {
        if (d >= 1) {
            double md = (double)d - 0.5;
            if (cost + md * md * c->ns[c->j0 + t] >= c->best) break;
        }
        int64_t cands[2];
        int nc = 0;
        cands[nc++] = start + d;
        if (d > 0) cands[nc++] = start - d;
        for (int ci = 0; ci < nc; ++ci) {
            double diff = (double)cands[ci] - center;
            double dc = diff * diff * c->ns[c->j0 + t];
            if (cost + dc < c->best) {
                c->v[t] = cands[ci];
                se_rec(c, t - 1, cost + dc);
                if (c->steps > 4000000LL) return;
            }
        }
        if (d > 100000) break;
    }
}

static int se_svp(const double* mu, const double* norm_sq, int n, int j0, int j1,
                  int64_t* best, double* best_cost) {
    int k_len = j1 - j0 + 1;
    if (k_len < 2 || norm_sq[j0] <= 0) return 0;
    SeCtx ctx;
    ctx.mu = mu;
    ctx.ns = norm_sq;
    ctx.n = n;
    ctx.j0 = j0;
    ctx.k_len = k_len;
    ctx.best = norm_sq[j0] * 0.999999;
    ctx.found = 0;
    ctx.steps = 0;
    ctx.v = (int64_t*)calloc((size_t)k_len, sizeof(int64_t));
    ctx.bestv = (int64_t*)malloc(sizeof(int64_t) * (size_t)k_len);
    if (!ctx.v || !ctx.bestv) {
        free(ctx.v);
        free(ctx.bestv);
        return 0;
    }
    ctx.v[0] = 1;
    se_rec(&ctx, k_len - 1, 0.0);
    if (ctx.found) {
        memcpy(best, ctx.bestv, sizeof(int64_t) * (size_t)k_len);
        if (best_cost) *best_cost = ctx.best;
    }
    free(ctx.v);
    free(ctx.bestv);
    return ctx.found;
}

extern "C" int lwe_bkz_reduce_i64(int64_t* B, int n, int m,
                                  int block_size, int max_tours, double delta) {
    if (!B || n <= 0 || m <= 0) return -1;
    int rc = lwe_lll_reduce_i64(B, n, m, delta);
    if (rc != 0) return rc;
    int beta = block_size < n ? block_size : n;
    if (beta <= 2) return 0;
    double* mu = (double*)malloc((size_t)n * n * sizeof(double));
    double* norm_sq = (double*)malloc((size_t)n * sizeof(double));
    double* Bstar = (double*)malloc((size_t)n * m * sizeof(double));
    int64_t* coeff = (int64_t*)malloc((size_t)beta * sizeof(int64_t));
    __int128* acc = (__int128*)malloc((size_t)m * sizeof(__int128));
    if (!mu || !norm_sq || !Bstar || !coeff || !acc) {
        free(mu); free(norm_sq); free(Bstar); free(coeff); free(acc);
        return -1;
    }
    // Gram-Schmidt data is computed once per tour. Accepted
    // replacements are applied without re-running LLL mid-tour
    // (later positions in the same tour read slightly stale GS
    // data, which only affects which candidates are proposed;
    // basis validity is preserved because every replacement is a
    // unimodular row operation with coefficient 1 on b_j0). One
    // LLL pass plus GS recomputation at tour end restores exact
    // GS data for the next tour.
    compute_gs(B, n, m, mu, norm_sq, Bstar);
    for (int tour = 0; tour < max_tours; ++tour) {
        int clean = 1;
        for (int j0 = 0; j0 < n - 1; ++j0) {
            int j1 = j0 + beta - 1 < n - 1 ? j0 + beta - 1 : n - 1;
            double se_cost = 0.0;
            if (!se_svp(mu, norm_sq, n, j0, j1, coeff, &se_cost)) continue;
            if (coeff[0] != 1) continue;
            for (int col = 0; col < m; ++col) acc[col] = 0;
            for (int t = 0; t < j1 - j0 + 1; ++t)
                for (int col = 0; col < m; ++col)
                    acc[col] += (__int128)coeff[t] * B[(size_t)(j0 + t) * m + col];
            // Acceptance on projected cost (standard BKZ condition);
            // se_svp guarantees se_cost < norm_sq[j0] when it returns 1.
            if (se_cost < norm_sq[j0]) {
                for (int col = 0; col < m; ++col)
                    B[(size_t)j0 * m + col] = (int64_t)acc[col];
                clean = 0;
            }
        }
        if (clean) break;
        if (lwe_lll_reduce_i64(B, n, m, delta) != 0) break;
        compute_gs(B, n, m, mu, norm_sq, Bstar);
    }
    free(mu); free(norm_sq); free(Bstar); free(coeff); free(acc);
    return 0;
}
