//! Standalone Module-LWE dual-navigation sweep (G-mOMonadOS hosted).
fn main() {
    #[cfg(feature = "hosted")]
    vox_core::ordering::cli::intercept();
    print!("{}", g_momonados::lwe_dual_navigate::run());
}
