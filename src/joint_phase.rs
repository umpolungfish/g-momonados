//! Direct CLI for the machine's own quantum module: the whole-register
//! phase executor driven one Born shot at a time (streaming nested work,
//! base 2, width derived from N — sole instance input N).
//!
//! joint_phase <N> [max_shots] [digit_bits]
//!
//! Each shot prints its progress; a shot whose closure names factors is
//! instant evidence: the factors are printed with exact product closure.
//! No wall-clock checks inside the shot loop — the caller budgets.

use alloc::{format, string::String, vec::Vec};

use num_bigint::BigUint;
use num_traits::One;

use g_momonados::whole_register_phase::WholeRegisterPhaseExecutor;
use g_momonados::ququart_factor::QuquartFactorClosure;

/// Run the joint Born stream on N. Returns (report, produced).
pub fn run(args: &[&str]) -> Result<(String, bool), String> {
    let n_dec = args.first().ok_or("usage: joint_phase <N> [max_shots] [digit_bits]")?;
    let max_shots: usize = args.get(1).and_then(|s| s.parse().ok()).unwrap_or(16);
    let digit_bits: usize = args.get(2).and_then(|s| s.parse().ok()).unwrap_or(8);

    let n = BigUint::parse_bytes(n_dec.trim().as_bytes(), 10)
        .ok_or_else(|| String::from("N is not a decimal numeral"))?;
    if n <= BigUint::one() {
        return Err(String::from("N must exceed one"));
    }

    let mut executor = WholeRegisterPhaseExecutor::prepare(n.clone(), BigUint::from(2u8), None)?;
    executor.use_streaming_nested_work(digit_bits)?;

    let mut lines: Vec<String> = Vec::new();
    let mut shot = 0usize;
    let mut produced = false;
    while shot < max_shots {
        shot += 1;
        let next = executor.advance_streaming_next()?;
        match next {
            None => {
                lines.push(format!("stream-exhausted shot={}", shot));
                break;
            }
            Some(s) => {
                let progress = executor.streaming_progress()
                    .map(|(a, b, c)| format!("{}/{} of {}", a, b, c))
                    .unwrap_or_else(|| String::from("n/a"));
                match s.closure {
                    Some(closure) => {
                        let closure: QuquartFactorClosure = closure;
                        let (p, q) = closure.factors();
                        let exact = p.clone() * q.clone() == n;
                        lines.push(format!(
                            "CLOSURE shot={} p={} q={} p×q=N: {}",
                            shot, p, q, exact
                        ));
                        produced = true;
                        break;
                    }
                    None => {
                        lines.push(format!("shot={} no-closure progress={}", shot, progress));
                    }
                }
            }
        }
    }
    if !produced && lines.is_empty() {
        lines.push(String::from("HELD: no shots executed"));
    }
    let mut out = lines.join("\n");
    if !produced {
        out.push_str(&format!("\nJOINT_PHASE_RETURN shots={} max_shots={}", shot, max_shots));
    }
    Ok((out, produced))
}
