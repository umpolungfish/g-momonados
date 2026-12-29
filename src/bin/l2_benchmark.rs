//! L2 Persistence Benchmark for SIXTEEN_3 LWE Hybrid Engine (G-mOMonadOS hosted).
//! Integrated into Cargo build via nvrtc runtime PTX compilation.

fn main() {
    #[cfg(feature = "hosted")]
    vox_core::ordering::cli::intercept();
    print!("{}", crate::l2_benchmark::run());
}

mod l2_benchmark {
    use cudarc::driver::{CudaContext, LaunchConfig, PushKernelArg};
    use cudarc::nvrtc::{compile_ptx_with_opts, CompileOptions};
    use std::time::Instant;

    /// SIXTEEN_3 LWE kernel with L2 persistence benchmarking
    const KERNEL_SRC: &str = r#"
#define Q_MLKEM 3329
#define Q_HALF  1664
#define M_ROWS  16
#define N_STATES 531441u

// Canonical gpu_sixteen3_tensor_kernel pack: big_t bit0 (1), big_f bit1 (2),
// small_t bit2 (4), small_f bit3 (8). meet_t ANDs the positive lanes
// {T,t} (mask 0x05) and ORs the negative lanes {F,f} (mask 0x0A), exactly
// imasm_core::imasm16_3::meet_t.
__device__ __forceinline__ unsigned char s16_meet_t(unsigned char x, unsigned char y) {
    return (unsigned char)((x & y & 0x05u) | ((x | y) & 0x0Au));
}

__device__ __forceinline__ unsigned char s16_truth_swap(unsigned char x) {
    // big_t <-> big_f (bits 0 and 1), small lanes unchanged.
    return (unsigned char)((x & 0x0Cu) | ((x & 0x02u) >> 1) | ((x & 0x01u) << 1));
}

__device__ __forceinline__ unsigned char row_eval_state(int abs_res, int beta_nom) {
    if (abs_res <= beta_nom)     return 0x01u; // {T}
    if (abs_res <= 2 * beta_nom) return 0x03u; // {T, F} = Crowley B-state
    return 0x02u;                              // {F}
}

__device__ __constant__ unsigned int CRYSTAL_STRIDES[12] = {
    4320000u, 864000u, 216000u, 43200u, 14400u, 2880u,
    960u,     240u,    48u,     12u,    4u,     1u
};

__device__ __forceinline__ unsigned int encode_ternary_crystal(unsigned int i0, unsigned int i1, unsigned int i2) {
    unsigned int idxs[3] = { i0, i1, i2 };
    unsigned int addr = 0;
    #pragma unroll
    for (int blk = 0; blk < 3; ++blk) {
        unsigned int v = idxs[blk];
        unsigned int d3 = v % 3u; v /= 3u;
        unsigned int d2 = v % 3u; v /= 3u;
        unsigned int d1 = v % 3u; v /= 3u;
        unsigned int d0 = v % 3u;
        addr += d0 * CRYSTAL_STRIDES[blk * 4 + 0];
        addr += d1 * CRYSTAL_STRIDES[blk * 4 + 1];
        addr += d2 * CRYSTAL_STRIDES[blk * 4 + 2];
        addr += d3 * CRYSTAL_STRIDES[blk * 4 + 3];
    }
    return addr;
}

extern "C" __global__ void gpu_lwe_dual_navigate(
    const int* __restrict__ P0,
    const int* __restrict__ P1,
    const int* __restrict__ P2,
    const int* __restrict__ b,
    int beta_nom,
    unsigned int* __restrict__ out_crystal_addrs,
    unsigned char* __restrict__ out_states,
    unsigned int* __restrict__ out_count,
    unsigned int max_out)
{
    unsigned int idx = blockIdx.x * blockDim.x + threadIdx.x;
    bool active = (idx < N_STATES);

    unsigned int i0 = 0, i1 = 0, i2 = 0;
    unsigned char acc = 0x05u; // topT = {T, t}

    if (active) {
        i0 = idx / 6561u;
        unsigned int rem = idx % 6561u;
        i1 = rem / 81u;
        i2 = rem % 81u;

        #pragma unroll
        for (int row = 0; row < M_ROWS; ++row) {
            int sum = P0[i0 * M_ROWS + row] + P1[i1 * M_ROWS + row] + P2[i2 * M_ROWS + row];
            int r = ((b[row] - sum) % Q_MLKEM + Q_MLKEM) % Q_MLKEM;
            if (r > Q_HALF) r -= Q_MLKEM;
            int ar = (r < 0) ? -r : r;
            acc = s16_meet_t(acc, row_eval_state(ar, beta_nom));
        }

        // Stage 3 self-reference check: truth_swap is its own inverse.
        unsigned char s3 = s16_truth_swap(acc);
        if (s16_truth_swap(s3) != acc) acc = 0x02u;
    }

    // Emit only surviving candidates with the big_t bit set
    // (pure {T} or Crowley {T, F}).
    bool hit = active && ((acc & 0x01u) != 0u);
    unsigned int mask = __ballot_sync(0xFFFFFFFFu, hit);
    if (mask == 0u) return;

    int lane = threadIdx.x & 31;
    int leader = __ffs(mask) - 1;
    unsigned int base = 0;
    if (lane == leader) base = atomicAdd(out_count, __popc(mask));
    base = __shfl_sync(0xFFFFFFFFu, base, leader);

    if (hit) {
        unsigned int rank = __popc(mask & ((1u << lane) - 1u));
        unsigned int out_i = base + rank;
        if (out_i < max_out) {
            out_crystal_addrs[out_i] = encode_ternary_crystal(i0, i1, i2);
            out_states[out_i] = acc;
        }
    }
}
"#;

    #[allow(dead_code)]
    const Q: i64 = 3329;
    #[allow(dead_code)]
    const M_ROWS: usize = 16;
    const N_STATES: u32 = 531_441;

    const A_ROWS: [[i64; 12]; 16] = [
        [3017,2055,2156,1295, 322, 122,1818,1332,1070,2207,2284,2676],
        [2034,3017,2055,2156,1997, 322, 122,1818, 653,1070,2207,2284],
        [1173,2034,3017,2055,1511,1997, 322, 122,1045, 653,1070,2207],
        [1274,1173,2034,3017,3207,1511,1997, 322,1122,1045, 653,1070],
        [1155,1533,1936,1437,1648,1895,3160, 879,3149,2777,1288,3138],
        [1892,1155,1533,1936,2450,1648,1895,3160, 191,3149,2777,1288],
        [1393,1892,1155,1533, 169,2450,1648,1895,2041, 191,3149,2777],
        [1796,1393,1892,1155,1434, 169,2450,1648, 552,2041, 191,3149],
        [2098,1066,1620, 808,1766,2979,1931, 994, 123, 227,1970,3175],
        [2521,2098,1066,1620,2335,1766,2979,1931, 154, 123, 227,1970],
        [1709,2521,2098,1066,1398,2335,1766,2979,1359, 154, 123, 227],
        [2263,1709,2521,2098, 350,1398,2335,1766,3102,1359, 154, 123],
        [1993,3217,1869,1926, 892,1699,2491,2598,2743,2986,1281,2254],
        [1403,1993,3217,1869, 731, 892,1699,2491,1075,2743,2986,1281],
        [1460,1403,1993,3217, 838, 731, 892,1699,2048,1075,2743,2986],
        [ 112,1460,1403,1993,1630, 838, 731, 892, 343,2048,1075,2743],
    ];
    const B_VEC: [i64; 16] = [98, 308, 2293, 248, 3181, 273, 464, 1987,
                              791, 243, 369, 1793, 3087, 1241, 221, 1469];

    pub fn run() -> String {
        let mut out = String::from(
            "L2 Persistence Benchmark: SIXTEEN_3 LWE Hybrid Engine (RTX 4070 / Ada SM89)\n"
        );

        // Build arm tables (FSPLIT preparation) - same as lwe_dual_navigate
        let arms = build_arms();
        let beta_nom: i32 = 1;

        // Flatten arms for GPU
        let p0: Vec<i32> = arms[0].to_vec();
        let p1: Vec<i32> = arms[1].to_vec();
        let p2: Vec<i32> = arms[2].to_vec();
        let b_vec: Vec<i32> = B_VEC.iter().map(|&x| x as i32).collect();

        let working_bytes = (p0.len() + p1.len() + p2.len() + b_vec.len()) * std::mem::size_of::<i32>();

        // Initialize CUDA context
        let ctx = match CudaContext::new(0) {
            Ok(c) => c,
            Err(e) => return format!("Failed to create CUDA context: {}", e),
        };
        let stream = ctx.default_stream();
        let device_name = ctx.name().unwrap_or_else(|_| String::from("unknown device"));
        out.push_str(&format!("  device: {}\n", device_name));
        out.push_str(&format!("Working set: {:.2} MB\n", working_bytes as f64 / (1024.0 * 1024.0)));

        // Compile PTX at runtime - use compute_86 (compatible with nvrtc, runs on SM89)
        let opts = CompileOptions {
            arch: Some("compute_86"),
            include_paths: vec![String::from("/usr/local/cuda-12.4/targets/x86_64-linux/include")],
            ..Default::default()
        };
        let ptx = match compile_ptx_with_opts(KERNEL_SRC, opts) {
            Ok(p) => p,
            Err(e) => return format!("PTX compilation failed: {}", e),
        };

        // Load module and get kernel function
        let module = match ctx.load_module(ptx) { Ok(m) => m, Err(e) => return format!("Module load failed: {}", e) };
        let func = match module.load_function("gpu_lwe_dual_navigate") { Ok(f) => f, Err(e) => return format!("Function lookup failed: {}", e) };

        // Upload arm tables and b vector
        let d_p0 = match stream.clone_htod(&p0) { Ok(d) => d, Err(e) => return format!("d_p0 upload failed: {}", e) };
        let d_p1 = match stream.clone_htod(&p1) { Ok(d) => d, Err(e) => return format!("d_p1 upload failed: {}", e) };
        let d_p2 = match stream.clone_htod(&p2) { Ok(d) => d, Err(e) => return format!("d_p2 upload failed: {}", e) };
        let d_b  = match stream.clone_htod(&b_vec) { Ok(d) => d, Err(e) => return format!("d_b upload failed: {}", e) };

        // Output buffers
        const MAX_OUT: u32 = 1024;
        let mut d_out_addrs = match stream.alloc_zeros::<u32>(MAX_OUT as usize) { Ok(d) => d, Err(e) => return format!("d_out_addrs alloc failed: {}", e) };
        let mut d_out_states = match stream.alloc_zeros::<u8>(MAX_OUT as usize) { Ok(d) => d, Err(e) => return format!("d_out_states alloc failed: {}", e) };
        let mut d_out_count = match stream.alloc_zeros::<u32>(1) { Ok(d) => d, Err(e) => return format!("d_out_count alloc failed: {}", e) };

        // Launch configuration
        const BLOCK_SIZE: u32 = 256;
        const GRID_SIZE: u32 = N_STATES.div_ceil(BLOCK_SIZE);
        let cfg = LaunchConfig {
            grid_dim: (GRID_SIZE, 1, 1),
            block_dim: (BLOCK_SIZE, 1, 1),
            shared_mem_bytes: 0,
        };

        out.push_str(&format!("Grid: {} blocks x {} threads\n", GRID_SIZE, BLOCK_SIZE));
        out.push_str(&format!("Total threads: {} (N_STATES={})\n", GRID_SIZE * BLOCK_SIZE, N_STATES));

        // Launch helper
        let launch = |d_addr: &mut cudarc::driver::CudaSlice<u32>,
                      d_state: &mut cudarc::driver::CudaSlice<u8>,
                      d_count: &mut cudarc::driver::CudaSlice<u32>| {
            let mut builder = stream.launch_builder(&func);
            builder.arg(&d_p0);
            builder.arg(&d_p1);
            builder.arg(&d_p2);
            builder.arg(&d_b);
            builder.arg(&beta_nom);
            builder.arg(d_addr);
            builder.arg(d_state);
            builder.arg(d_count);
            builder.arg(&MAX_OUT);
            unsafe { builder.launch(cfg) }
        };

        // Warmup runs
        const WARMUP_ITERS: u32 = 10;
        for _ in 0..WARMUP_ITERS {
            let _ = launch(&mut d_out_addrs, &mut d_out_states, &mut d_out_count);
            let _ = stream.synchronize();
        }

        // Cold kernel measurement (first timed launch)
        let cold_start = Instant::now();
        let _ = launch(&mut d_out_addrs, &mut d_out_states, &mut d_out_count);
        let _ = stream.synchronize();
        let cold_ms = cold_start.elapsed().as_secs_f64() * 1000.0;

        // Hot L2 steady-state measurement (100 iterations)
        const BENCH_ITERS: u32 = 100;
        let hot_start = Instant::now();
        for _ in 0..BENCH_ITERS {
            // Reset output counter by re-allocating zeros
            d_out_count = match stream.alloc_zeros::<u32>(1) { Ok(d) => d, Err(e) => return format!("d_out_count reset failed: {}", e) };
            let _ = launch(&mut d_out_addrs, &mut d_out_states, &mut d_out_count);
        }
        let _ = stream.synchronize();
        let total_hot_ms = hot_start.elapsed().as_secs_f64() * 1000.0;
        let hot_l2_ms = total_hot_ms / BENCH_ITERS as f64;

        // Read back result count to verify
        let h_count = match stream.clone_dtoh(&d_out_count) { Ok(v) => v[0], Err(_) => 0 };

        // Calculate throughput
        let states_per_sec_hot = (N_STATES as f64) / (hot_l2_ms / 1000.0);
        let states_per_sec_cold = (N_STATES as f64) / (cold_ms / 1000.0);

        out.push_str(&format!("\n=== L2 Persistence Benchmark Results ===\n"));
        out.push_str(&format!("Cold kernel (1st timed launch) : {:.4} ms\n", cold_ms));
        out.push_str(&format!("Hot L2 steady-state (avg 100 it): {:.4} ms\n", hot_l2_ms));
        out.push_str(&format!("Speedup (cold/hot)             : {:.2}x\n", cold_ms / hot_l2_ms));
        out.push_str(&format!("Throughput (cold)              : {:.2} M states/sec\n", states_per_sec_cold / 1_000_000.0));
        out.push_str(&format!("Throughput (hot L2)            : {:.2} B states/sec\n", states_per_sec_hot / 1_000_000_000.0));
        out.push_str(&format!("Survivors found                : {}\n", h_count));
        out.push_str(&format!("==========================================\n"));

        out.push_str("\nNote: Working set naturally populates Ada's 36MB L2 cache after warmup.\n");
        out.push_str("cudaDeviceSetLimit for explicit L2 persistence requires driver API (not in cudarc).\n");

        out
    }

    fn build_arms() -> [[i32; 81 * 16]; 3] {
        let mut arms = [[0i32; 81 * 16]; 3];
        let patterns = build_patterns();
        for blk in 0..3 {
            for idx in 0..81 {
                for row in 0..16 {
                    let mut sum = 0i64;
                    for j in 0..4 {
                        sum += A_ROWS[row][blk * 4 + j] * patterns[idx][j] as i64;
                    }
                    arms[blk][idx * 16 + row] = (((sum % Q) + Q) % Q) as i32;
                }
            }
        }
        arms
    }

    fn build_patterns() -> [[i32; 4]; 81] {
        let mut out = [[0i32; 4]; 81];
        for idx in 0..81 {
            let mut v = idx;
            let mut digs = [0i32; 4];
            for k in (0..4).rev() {
                digs[k] = (v % 3) as i32 - 1;
                v /= 3;
            }
            out[idx] = digs;
        }
        out
    }
}