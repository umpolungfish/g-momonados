//! SemiprimeOrbit Module
//!
//! High-level Rust wrapper for the y_divisor semiprime factorization path.
//! This module exposes the existing y_divisor functionality from main.rs
//! as a clean library API for external callers (Python bindings, CLI, etc.).

use alloc::string::{String, ToString};
use num_bigint::BigUint;

/// Result of a semiprime factorization attempt.
#[derive(Debug, Clone)]
pub struct SemiprimeOrbitResult {
    /// The proper divisor found (1 < divisor < N)
    pub divisor: BigUint,
    /// The cofactor N / divisor
    pub quotient: BigUint,
    /// Human-readable evidence trace
    pub evidence: String,
    /// The producer that found the divisor (e.g., "resident-glut", "bitfold", "winding")
    pub producer: String,
}

/// Configuration for a factorization run.
#[derive(Debug, Clone, Default)]
pub struct SemiprimeOrbitConfig {
    /// Include contradictory evidence ("both" flag)
    pub both: bool,
    /// Base for winding route (None = default)
    pub winding_base: Option<u64>,
}

/// Run y_divisor factorization via the CLI entry point in main.rs.
///
/// This uses the existing working y_divisor path: resident-glut -> bitfold -> winding -> Lean bridge.
#[cfg(feature = "hosted")]
pub fn factor_semiprime(
    n: BigUint,
    route: &str,
    config: SemiprimeOrbitConfig,
) -> Result<SemiprimeOrbitResult, String> {
    let args = build_y_divisor_args(n, route, config);
    let mut output = Vec::new();
    let code = crate::lean_kernel::run_to(&args, |bytes| output.extend_from_slice(bytes));
    if code != 0 {
        return Err("y_divisor CLI failed".into());
    }
    let stdout = String::from_utf8_lossy(&output).to_string();
    parse_y_divisor_output(&stdout, route)
}

/// Build the argument vector for y_divisor CLI.
#[cfg(feature = "hosted")]
fn build_y_divisor_args(n: BigUint, route: &str, config: SemiprimeOrbitConfig) -> Vec<String> {
    let mut args = vec!["y_divisor".to_owned(), route.to_owned(), n.to_string()];
    match route {
        "factor" | "bitfold" | "winding" => {
            if config.both {
                args.push("both".to_owned());
            }
            if route == "winding" {
                if let Some(base) = config.winding_base {
                    args.insert(2, base.to_string());
                }
            }
        }
        _ => {}
    }
    args
}

/// Parse the stdout from y_divisor CLI into a structured result.
#[cfg(feature = "hosted")]
fn parse_y_divisor_output(stdout: &str, route: &str) -> Result<SemiprimeOrbitResult, String> {
    // Expected format:
    // factor=<p> cofactor=<q> product=<n> evidence=<...>
    // Y-seed=<p>
    let mut divisor = None;
    let mut quotient = None;
    let mut evidence = String::new();
    let mut producer = route.to_string();

    for line in stdout.lines() {
        if line.starts_with("factor=") {
            // factor=7 cofactor=13 product=91 evidence=...
            let parts: Vec<&str> = line.split_whitespace().collect();
            for part in parts {
                if let Some(val) = part.strip_prefix("factor=") {
                    divisor = Some(val.parse::<BigUint>().map_err(|_| "invalid factor")?);
                } else if let Some(val) = part.strip_prefix("cofactor=") {
                    quotient = Some(val.parse::<BigUint>().map_err(|_| "invalid cofactor")?);
                } else if let Some(val) = part.strip_prefix("evidence=") {
                    evidence = val.to_string();
                }
            }
        } else if line.starts_with("candidate-source=") {
            evidence.push_str(line);
            evidence.push('\n');
        } else if let Some(prod) = line.strip_prefix("producer=") {
            producer = prod.to_string();
        }
    }

    let divisor = divisor.ok_or("no factor found in output")?;
    let quotient = quotient.ok_or("no cofactor found in output")?;

    // Also capture Y-seed line for evidence
    for line in stdout.lines() {
        if line.starts_with("Y-seed=") {
            evidence.push_str(line);
            evidence.push('\n');
            break;
        }
    }

    Ok(SemiprimeOrbitResult { divisor, quotient, evidence, producer })
}

/// Convenience wrapper that returns just the factor pair as a tuple.
#[cfg(feature = "hosted")]
pub fn factor(n: BigUint) -> Result<(BigUint, BigUint), String> {
    let result = factor_semiprime(n, "factor", SemiprimeOrbitConfig::default())?;
    Ok((result.divisor, result.quotient))
}

/// Run with the "both" flag for contradictory evidence.
#[cfg(feature = "hosted")]
pub fn factor_both(n: BigUint) -> Result<SemiprimeOrbitResult, String> {
    factor_semiprime(n, "factor", SemiprimeOrbitConfig { both: true, ..Default::default() })
}

/// Run the bitfold route.
#[cfg(feature = "hosted")]
pub fn factor_bitfold(n: BigUint) -> Result<SemiprimeOrbitResult, String> {
    factor_semiprime(n, "bitfold", SemiprimeOrbitConfig::default())
}

/// Run the winding route with optional base.
#[cfg(feature = "hosted")]
pub fn factor_winding(n: BigUint, base: Option<u64>) -> Result<SemiprimeOrbitResult, String> {
    factor_semiprime(n, "winding", SemiprimeOrbitConfig { winding_base: base, ..Default::default() })
}

/// CLI entry point for the `y_divisor` command (re-exported from main.rs logic).
///
/// This can be called from `main.rs` or external callers.
/// `args` should be the arguments after "y_divisor" (e.g., ["factor", "91"]).
#[cfg(feature = "hosted")]
pub fn run_y_divisor_cli(args: &[String]) -> Result<String, i32> {
    let args = args.to_vec(); // owned
    let mut output = Vec::new();
    let code = crate::lean_kernel::run_to(&args, |bytes| output.extend_from_slice(bytes));
    if code != 0 { return Err(2); }
    Ok(String::from_utf8_lossy(&output).to_string())
}

// Re-export for main.rs
#[cfg(feature = "hosted")]
pub use run_y_divisor_cli as run;