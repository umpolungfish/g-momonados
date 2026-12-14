//! lwe_native.rs: FFI binding to the native host reduction routines in
//! `lwe_hybrid/liblwe_hybrid.so` (`lwe_lll_reduce_i64`,
//! `lwe_bkz_reduce_i64`), built from `lwe_hybrid/gpu_lwe_hybrid_engine.cu`.
//!
//! Compiled only under `--features lwe-native`; build.rs emits the link
//! search path, link library, and an $ORIGIN-relative rpath to
//! `lwe_hybrid/` for the binary when that feature is enabled. Build the
//! library first:
//!   nvcc -O3 -arch=sm_86 -shared -Xcompiler -fPIC \
//!     lwe_hybrid/gpu_lwe_hybrid_engine.cu -o lwe_hybrid/liblwe_hybrid.so

extern "C" {
    fn lwe_lll_reduce_i64(b: *mut i64, n: i32, m: i32, delta: f64) -> i32;
    fn lwe_bkz_reduce_i64(b: *mut i64, n: i32, m: i32, block_size: i32,
                          max_tours: i32, delta: f64) -> i32;
}

/// Reduce a flat row-major basis in place via the native BKZ routine.
/// Returns the C return code (0 on success).
pub fn bkz_reduce_flat(basis: &mut [i64], n: usize, m: usize,
                       block_size: usize, max_tours: usize) -> i32 {
    assert_eq!(basis.len(), n * m);
    unsafe {
        lwe_bkz_reduce_i64(basis.as_mut_ptr(), n as i32, m as i32,
                           block_size as i32, max_tours as i32, 0.99)
    }
}

/// Reduce a flat row-major basis in place via the native LLL routine.
pub fn lll_reduce_flat(basis: &mut [i64], n: usize, m: usize) -> i32 {
    assert_eq!(basis.len(), n * m);
    unsafe { lwe_lll_reduce_i64(basis.as_mut_ptr(), n as i32, m as i32, 0.99) }
}

fn min_row_norm(basis: &[i64], n: usize, m: usize) -> f64 {
    let mut best = f64::INFINITY;
    for i in 0..n {
        let mut s = 0f64;
        for j in 0..m {
            let v = basis[i * m + j] as f64;
            s += v * v;
        }
        best = best.min(s.sqrt());
    }
    best
}

/// Deterministic demo: a fixed splitmix64-generated 16x16 basis reduced
/// by the native LLL and BKZ routines through FFI.
pub fn demo() -> String {
    let (n, m) = (16usize, 16usize);
    let mut state: u64 = 0x1234_5678_9abc_def0;
    let mut next = move || {
        state = state.wrapping_add(0x9e37_79b9_7f4a_7c15);
        let mut z = state;
        z = (z ^ (z >> 30)).wrapping_mul(0xbf58_476d_1ce4_e5b9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94d0_49bb_1331_11eb);
        (z ^ (z >> 31)) as i64
    };
    let mut basis: Vec<i64> = (0..n * m).map(|_| (next().unsigned_abs() % 2001) as i64 - 1000).collect();
    let before = min_row_norm(&basis, n, m);

    let mut via_lll = basis.clone();
    let rc_lll = lll_reduce_flat(&mut via_lll, n, m);
    let after_lll = min_row_norm(&via_lll, n, m);

    let mut via_bkz = basis.clone();
    let rc_bkz = bkz_reduce_flat(&mut via_bkz, n, m, 12, 2);
    let after_bkz = min_row_norm(&via_bkz, n, m);

    basis.clear();
    format!(
        "lwe_native_bkz: native C++ reduction via FFI to lwe_hybrid/liblwe_hybrid.so\n\
         \x20 basis 16x16 deterministic splitmix64 seed\n\
         \x20 min_row_norm before={before:.2} after_lll={after_lll:.2} (rc={rc_lll}) \
         after_bkz12={after_bkz:.2} (rc={rc_bkz})"
    )
}
