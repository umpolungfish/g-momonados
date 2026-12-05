//! Standalone AFA semiprime tool: Aczel hyperset coalgebras and
//! fixed-point factor extraction over Z/NZ.
//!
//! The same engine is reachable from the main menu as `afa`. Subcommands:
//!   afa_semiprime help            this text
//!   afa_semiprime factor <N>      factor via GFP bisimulation / rho-cycle
//!   afa_semiprime system <N>      inverse-squaring coalgebra Sylow report
//!   afa_semiprime rho <N>         principal rho-cycle of discriminant 4N
//!   afa_semiprime quine           the Quine atom Ω = {Ω}
//!   afa_semiprime idem <N> <E>    split by idempotent fixed point
//!   afa_semiprime inv <N> <U>     split by involution fixed point
//!   afa_semiprime peirce <N> <E1> <E2>  lossless split/join check

use g_momonados::afa_semiprime;

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let refs: Vec<&str> = args.iter().map(|s| s.as_str()).collect();
    print!("{}", afa_semiprime::run(&refs));
}
