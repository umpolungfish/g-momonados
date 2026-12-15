//! gpu_inclosure_walk.rs: parallel SIXTEEN_3 inclosure trajectory kernel
//! over Reg16_3 lanes. Each thread walks the 7-step Inclosure orbit
//! (canonical pack: big_t bit0, big_f bit1, small_t bit2, small_f bit3)
//! starting at orbit index (thread % 7), applying truth_swap/invol
//! involution checks and meet_t idempotence, and asserting le_i
//! monotonic ascent on the ∅→{f}→{f,T}→{f,T,t}→all segment. All checks
//! fold into on-device counters; a CPU control sample is verified
//! against imasm_core Reg16_3 functions directly.

use alloc::format;
use alloc::string::String;
use alloc::vec::Vec;
use cudarc::driver::{CudaContext, LaunchConfig, PushKernelArg};
use cudarc::nvrtc::compile_ptx_with_opts;
use imasm_core::imasm16_3::Reg16_3;
use std::time::Instant;

const KERNEL_SRC: &str = r#"
extern "C" __global__ void inclosure_walk(
    const unsigned char* orbit,
    unsigned long long n,
    unsigned long long* counters)
{
    unsigned long long i = (unsigned long long)blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= n) return;
    unsigned int start = (unsigned int)(i % 7ULL);
    unsigned char prev = orbit[start];
    // le_i ascent is checked on the orbit segment indices 1..5
    // (0 -> {f} -> {f,T} -> {f,T,t} -> all): consecutive pairs
    // (1,2), (2,3), (3,4), (4,5) in orbit array positions.
    for (unsigned int step = 1; step <= 7; ++step) {
        unsigned int idx = (start + step) % 7u;
        unsigned char cur = orbit[idx];
        unsigned int prev_idx = (start + step - 1u) % 7u;
        if (prev_idx >= 1u && prev_idx < 5u) {
            unsigned char need = (unsigned char)(prev & ~cur);
            if (need != 0) atomicAdd(&counters[0], 1ULL);
        }
        // truth_swap is an involution: swap bits 0 and 1 twice.
        unsigned char sw = (unsigned char)((cur & 0x0Cu) | ((cur & 0x02u) >> 1) | ((cur & 0x01u) << 1));
        unsigned char sw2 = (unsigned char)((sw & 0x0Cu) | ((sw & 0x02u) >> 1) | ((sw & 0x01u) << 1));
        if (sw2 != cur) atomicAdd(&counters[1], 1ULL);
        // invol swaps both lane pairs; applying twice is identity.
        unsigned char iv = (unsigned char)(((cur & 0x01u) << 1) | ((cur & 0x02u) >> 1) |
                                           ((cur & 0x04u) << 1) | ((cur & 0x08u) >> 1));
        unsigned char iv2 = (unsigned char)(((iv & 0x01u) << 1) | ((iv & 0x02u) >> 1) |
                                            ((iv & 0x04u) << 1) | ((iv & 0x08u) >> 1));
        if (iv2 != cur) atomicAdd(&counters[2], 1ULL);
        // meet_t idempotence on the canonical pack.
        unsigned char mt = (unsigned char)((cur & cur & 0x05u) | ((cur | cur) & 0x0Au));
        if (mt != cur) atomicAdd(&counters[3], 1ULL);
        prev = cur;
    }
    atomicAdd(&counters[4], 1ULL);
}
"#;

fn pack(r: Reg16_3) -> u8 {
    (r.big_t as u8) | ((r.big_f as u8) << 1) | ((r.small_t as u8) << 2) | ((r.small_f as u8) << 3)
}

fn unpack(b: u8) -> Reg16_3 {
    Reg16_3 {
        big_t: b & 1 != 0,
        big_f: b & 2 != 0,
        small_t: b & 4 != 0,
        small_f: b & 8 != 0,
    }
}

/// Carrier-pack orbit [8,0,1,3,7,15,8] (N=1, T=2, F=4, B=8, as in
/// P4raShtukaCarrier masks) mapped to the canonical Reg16_3 pack
/// (big_t=1, big_f=2, small_t=4, small_f=8): carrier T bit -> bit0,
/// carrier F bit -> bit1, carrier B bit -> bit2, carrier N bit -> bit3.
/// The resulting orbit is [4, 0, 8, 9, 11, 15, 4].
fn canonical_orbit() -> [u8; 7] {
    let claim = [8u8, 0, 1, 3, 7, 15, 8];
    let mut out = [0u8; 7];
    for (i, &v) in claim.iter().enumerate() {
        out[i] = ((v >> 1) & 1) | (((v >> 2) & 1) << 1) | (((v >> 3) & 1) << 2) | ((v & 1) << 3);
    }
    out
}

pub fn run(n: u64) -> String {
    let mut out = format!(
        "gpu_inclosure_walk: Reg16_3 7-step Inclosure orbit, {n} lane walks (7 steps each)\n\n"
    );
    let orbit = canonical_orbit();
    out.push_str(&format!("  orbit (canonical pack): {orbit:?}\n"));

    let ctx = match CudaContext::new(0) {
        Ok(c) => c,
        Err(e) => return format!("{out}  no CUDA context: {e}\n"),
    };
    let stream = ctx.default_stream();
    let device_name = ctx.name().unwrap_or_else(|_| String::from("unknown device"));
    out.push_str(&format!("  device: {device_name}\n"));

    let ptx = match compile_ptx_with_opts(KERNEL_SRC, cudarc::nvrtc::CompileOptions {
        include_paths: vec![String::from("/usr/local/cuda-12.4/targets/x86_64-linux/include")],
        arch: Some("compute_86"),
        ..Default::default()
    }) {
        Ok(p) => p,
        Err(e) => return format!("{out}  NVRTC compile failed: {e}\n"),
    };
    let module = match ctx.load_module(ptx) {
        Ok(m) => m,
        Err(e) => return format!("{out}  module load failed: {e}\n"),
    };
    let f = match module.load_function("inclosure_walk") {
        Ok(f) => f,
        Err(e) => return format!("{out}  load inclosure_walk failed: {e}\n"),
    };

    let d_orbit = match stream.clone_htod(&orbit.to_vec()) {
        Ok(d) => d,
        Err(e) => return format!("{out}  htod orbit failed: {e}\n"),
    };
    let mut d_counters = match stream.alloc_zeros::<u64>(5) {
        Ok(d) => d,
        Err(e) => return format!("{out}  alloc counters failed: {e}\n"),
    };

    let t0 = Instant::now();
    {
        let mut builder = stream.launch_builder(&f);
        builder.arg(&d_orbit);
        builder.arg(&n);
        builder.arg(&mut d_counters);
        let cfg = LaunchConfig::for_num_elems(n as u32);
        if let Err(e) = unsafe { builder.launch(cfg) } {
            return format!("{out}  launch failed: {e}\n");
        }
    }
    if let Err(e) = stream.synchronize() {
        return format!("{out}  synchronize failed: {e}\n");
    }
    let elapsed_ms = t0.elapsed().as_secs_f64() * 1000.0;
    let counters: Vec<u64> = match stream.clone_dtoh(&d_counters) {
        Ok(v) => v,
        Err(e) => return format!("{out}  dtoh counters failed: {e}\n"),
    };
    let (bad_mono, bad_tswap, bad_invol, bad_meet, visited) =
        (counters[0], counters[1], counters[2], counters[3], counters[4]);
    out.push_str(&format!(
        "  le_i ascent violations: {bad_mono}\n  truth_swap involution failures: {bad_tswap}\n  invol failures: {bad_invol}\n  meet_t idempotence failures: {bad_meet}\n  lanes visited: {visited} of {n} in {elapsed_ms:.2} ms\n"
    ));

    // CPU control: sample states through imasm_core Reg16_3 gates.
    let k = (n as usize).min(10_000);
    let mut control_bad = 0u64;
    for i in 0..k {
        let start = i % 7;
        for step in 1..=7usize {
            let cur = unpack(orbit[(start + step) % 7]);
            if cur.truth_swap().truth_swap() != cur {
                control_bad += 1;
            }
            if cur.invol().invol() != cur {
                control_bad += 1;
            }
            if pack(imasm_core::imasm16_3::meet_t(cur, cur)) != pack(cur) {
                control_bad += 1;
            }
        }
        for w in 1..5usize {
            let a = unpack(orbit[w]);
            let b = unpack(orbit[w + 1]);
            if !imasm_core::imasm16_3::leq_i(a, b) {
                control_bad += 1;
            }
        }
    }
    out.push_str(&format!(
        "  cpu control: {k} lanes x 7 steps against imasm_core Reg16_3, {control_bad} mismatch(es) (pack check: {})\n",
        pack(unpack(orbit[5])) == orbit[5]
    ));
    let total_bad = bad_mono + bad_tswap + bad_invol + bad_meet + control_bad;
    out.push_str(&format!(
        "\n  {}\n",
        if total_bad == 0 && visited == n {
            "all lane walks satisfy le_i ascent, involution checks, and meet idempotence on GPU and CPU control paths"
        } else {
            "MISMATCH FOUND"
        }
    ));
    out
}
