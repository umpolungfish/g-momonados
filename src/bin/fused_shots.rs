//! fused-shots — cross-shot winding fusion driver.
//!
//! The kernel binary owns the CUDA drives (gpu_kernel is binary-private). This
//! host-side instrument launches one kernel `phase_unbraid gpu` drive per
//! partial shot, kills it at the planned readout depth (the live tape keeps
//! every emitted digit), rebuilds the shot's phase bin from that tape, and
//! fuses all shots through `PhaseReadoutAccumulator::close_fraction` — the
//! same cross-shot lcm-and-certify closure the kernel itself uses across
//! shots of one register run, here extended across depths, tiles, bases and
//! both CUDA devices. A certified split is checked by exact product closure
//! and stops the whole run.
//!
//! Entropy: a kernel drive is a deterministic function of (N, base, tile), so
//! the schedule never repeats a (base, tile) pair; same-base shots on
//! different tiles still fuse into one per-base denominator in the shared
//! accumulator because close_fraction resets only when the (N, base) pair
//! changes.
//!
//! Usage: fused-shots <N> [total_seconds=7200] [shot_seconds=300]
//!                       [kernel=<target>/<host>/release/g-momonados]

use g_momonados::phase_unbraid::PhaseReadoutAccumulator;
use num_bigint::BigUint;
use num_traits::{One, Zero};
use std::fs::OpenOptions;
use std::io::Write as _;
use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};
use std::sync::atomic::{AtomicBool, Ordering as AtomicOrdering};
use std::sync::{Arc, Mutex};
use std::time::{Duration, Instant, SystemTime, UNIX_EPOCH};

fn gcd_euclid(mut a: BigUint, mut b: BigUint) -> BigUint {
    while !b.is_zero() {
        let r = &a % &b;
        a = b;
        b = r;
    }
    a
}

fn host_target() -> String {
    let rustc = "rustc";
    if let Ok(reply) = Command::new(rustc).arg("-vV").output() {
        for line in String::from_utf8_lossy(&reply.stdout).lines() {
            if let Some(host) = line.strip_prefix("host: ") {
                return host.to_string();
            }
        }
    }
    "x86_64-unknown-linux-gnu".to_string()
}

fn default_kernel() -> Option<PathBuf> {
    let triple = host_target();
    let candidate = PathBuf::from(format!("target/{triple}/release/g-momonados"));
    if candidate.exists() {
        return Some(candidate);
    }
    let candidate = PathBuf::from("target/release/g-momonados");
    if candidate.exists() {
        return Some(candidate);
    }
    None
}

/// Strictly-descending consecutive `power_bit` prefix; stops at the first
/// incomplete or out-of-order row so a killed write cannot corrupt the bin.
fn tape_rows(tape_path: &Path) -> Vec<(u64, u8)> {
    let text = match std::fs::read_to_string(tape_path) {
        Ok(text) => text,
        Err(_) => return Vec::new(),
    };
    let mut rows: Vec<(u64, u8)> = Vec::new();
    for line in text.lines().skip(1) {
        let mut fields = line.split('\t');
        let power_bit = match fields.next().and_then(|f| f.parse::<u64>().ok()) {
            Some(value) => value,
            None => break,
        };
        let measured_bit = match fields.next().and_then(|f| f.parse::<u8>().ok()) {
            Some(value @ 0) | Some(value @ 1) => value,
            _ => break,
        };
        if let Some(last) = rows.last() {
            if power_bit + 1 != last.0 {
                break;
            }
        }
        rows.push((power_bit, measured_bit));
    }
    rows
}

/// Rebuild the shot's measured phase prefix from tape rows.
/// `j_std` follows standard IPE: first measured digit is the coarsest
/// fraction place (2^-1) and the bin's most significant bit.
/// `j_krn` mirrors the kernel's readout-bit placement (first measured digit
/// at the low integer position). Both closures are independently certified,
/// so the driver lets the accumulator test either spelling.
fn rebuild_bins(rows: &[(u64, u8)]) -> (BigUint, BigUint, usize) {
    let d = rows.len();
    let mut j_std = BigUint::zero();
    let mut j_krn = BigUint::zero();
    for (index, &(_, bit)) in rows.iter().enumerate() {
        j_std |= BigUint::from(bit as u64) << (d - 1 - index);
        j_krn |= BigUint::from(bit as u64) << index;
    }
    (j_std, j_krn, d)
}

/// The kernel writes report.txt only when a drive completed its register and
/// its own accumulator closed; harvest that closure when it exists.
fn report_factors(report_path: &Path) -> Option<(BigUint, BigUint)> {
    let text = std::fs::read_to_string(report_path).ok()?;
    let position = text.find("factors = ")?;
    let tail = &text[position + "factors = ".len()..];
    let line = tail.lines().next()?;
    let (left, right) = line.split_once("×")?;
    let p = left.trim().parse::<BigUint>().ok()?;
    let q = right.trim().parse::<BigUint>().ok()?;
    Some((p, q))
}

fn sanitize(text: &str) -> String {
    let mut compact = String::with_capacity(text.len().min(220));
    for ch in text.trim().chars() {
        if ch == '"' || ch == '\\' {
            compact.push(' ');
        } else if ch == '\n' || ch == '\r' || ch == '\t' {
            compact.push(' ');
        } else {
            compact.push(ch);
        }
        if compact.len() >= 220 {
            break;
        }
    }
    compact
}

struct Schedule {
    bases: Vec<BigUint>,
    tiles: Vec<u64>,
    depths: Vec<usize>,
    slot: usize,
}

impl Schedule {
    fn pickup(&mut self) -> (BigUint, u64, usize) {
        let base = self.bases[self.slot % self.bases.len()].clone();
        let tile = self.tiles[(self.slot / self.bases.len()) % self.tiles.len()];
        let depth = self.depths[(self.slot / (self.bases.len() * self.tiles.len())) % self.depths.len()];
        self.slot += 1;
        (base, tile, depth)
    }
}

fn run_shot(
    kernel: &Path,
    n: &BigUint,
    device: &str,
    base: &BigUint,
    tile: u64,
    depth: usize,
    shot_seconds: u64,
    tape_root: &Path,
) -> Result<(Vec<(u64, u8)>, bool), String> {
    std::fs::create_dir_all(tape_root).map_err(|e| format!("tape root: {e}"))?;
    let shot_root = tape_root.join("shot_1");
    let stderr_path = tape_root.join("kernel_stderr.txt");
    let mut child = Command::new(kernel)
        .env("CUDA_VISIBLE_DEVICES", device)
        .stdin(Stdio::piped())
        .stdout(Stdio::null())
        .stderr(std::fs::File::create(&stderr_path).map_err(|e| format!("stderr file: {e}"))?)
        .spawn()
        .map_err(|e| format!("spawn kernel: {e}"))?;
    {
        let mut stdin = child.stdin.take().ok_or("kernel stdin")?;
        let _ = writeln!(stdin, "phase_unbraid gpu {n} {base} {tile} {} 1", tape_root.display());
        let _ = writeln!(stdin, "quit");
    }
    let deadline = Instant::now() + Duration::from_secs(shot_seconds);
    let tape_path = shot_root.join("measurements.tsv");
    let mut completed = false;
    loop {
        std::thread::sleep(Duration::from_millis(400));
        match child.try_wait() {
            Ok(Some(_)) => {
                completed = true;
                break;
            }
            Ok(None) => {}
            Err(error) => {
                let _ = child.kill();
                return Err(format!("kernel wait: {error}"));
            }
        }
        if let Ok(rows) = std::fs::read_to_string(&tape_path) {
            let measured = rows.lines().count().saturating_sub(1);
            if measured >= depth {
                let _ = child.kill();
                let _ = child.wait();
                break;
            }
        }
        if Instant::now() >= deadline {
            let _ = child.kill();
            let _ = child.wait();
            break;
        }
    }
    if !completed {
        // Ensure the kernel is gone even if the tape-depth path skipped wait.
        let _ = child.kill();
        let _ = child.wait();
    }
    let rows = tape_rows(&tape_path);
    Ok((rows, completed))
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    if args.len() < 2 {
        eprintln!("usage: fused-shots <N> [total_seconds=7200] [shot_seconds=300] [kernel=auto]");
        std::process::exit(1);
    }
    let n = match BigUint::parse_bytes(args[1].trim().as_bytes(), 10) {
        Some(n) if n.bits() >= 128 => n,
        _ => {
            eprintln!("fused-shots: N must be a decimal natural of at least 128 bits");
            std::process::exit(1);
        }
    };
    let n_bits = n.bits();
    let total_seconds: u64 = args.get(2).and_then(|v| v.parse().ok()).unwrap_or(7200);
    let shot_seconds: u64 = args.get(3).and_then(|v| v.parse().ok()).unwrap_or(300);
    let kernel: PathBuf = args
        .get(4)
        .map(PathBuf::from)
        .or_else(default_kernel)
        .unwrap_or_else(|| {
            eprintln!("fused-shots: kernel binary not found; pass it as argument 4");
            std::process::exit(1);
        });

    let qubits = n.bits() * 2 + 8;
    let started = Instant::now();
    let receipts_dir_default = PathBuf::from("/home/mrnob0dy666/imsgct/measurements/dyadic_reentry_20261115/factor_battery_20261118");
    let receipts_dir = match std::env::var("GM_FUSED_RECEIPTS") {
        Ok(path) => PathBuf::from(path),
        Err(_) => receipts_dir_default,
    };
    let _ = std::fs::create_dir_all(&receipts_dir);
    let stamp = SystemTime::now().duration_since(UNIX_EPOCH).map(|d| d.as_secs()).unwrap_or(0);
    let receipt_path = receipts_dir.join(format!("fused_shots_{}_{}b.jsonl", stamp, n.bits()));
    let tape_dir_root = receipts_dir.join(format!("fused_tapes_{stamp}"));
    let _ = std::fs::create_dir_all(&tape_dir_root);

    let stop = Arc::new(AtomicBool::new(false));
    let accumulator = Arc::new(Mutex::new(PhaseReadoutAccumulator::default()));
    let receipt = Arc::new(Mutex::new(
        OpenOptions::new()
            .create(true)
            .append(true)
            .open(&receipt_path)
            .expect("receipt file"),
    ));

    println!(
        "fused-shots: n_bits={n_bits} qubits={qubits} kernel={} receipts={} total_seconds={total_seconds} shot_seconds={shot_seconds}",
        kernel.display(),
        receipts_dir.display()
    );
    let schedule = Arc::new(Mutex::new(Schedule {
        bases: [2u64, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53]
            .iter()
            .map(|b| BigUint::from(*b))
            .collect(),
        tiles: vec![4096u64, 2048, 8192, 3072],
        depths: vec![16usize, 24, 32, 40, 48, 56, 64, 80],
        slot: 0,
    }));

    let mut handles = Vec::new();
    for (lane, device) in [("0".to_string()), ("1".to_string())].into_iter().enumerate() {
        let stop = stop.clone();
        let accumulator = accumulator.clone();
        let receipt = receipt.clone();
        let schedule = schedule.clone();
        let kernel = kernel.clone();
        let n = n.clone();
        let tape_dir_root = tape_dir_root.clone();
        let started = started;
        let total_seconds = total_seconds;
        let shot_seconds = shot_seconds;
        handles.push(
            std::thread::Builder::new()
                .name(format!("fused-lane-{lane}"))
                .stack_size(64 * 1024 * 1024)
                .spawn(move || {
                    let mut shot_no = 0usize;
                    while !stop.load(AtomicOrdering::Relaxed)
                        && started.elapsed() < Duration::from_secs(total_seconds)
                    {
                        let (base, tile, depth) = {
                            let mut pick = schedule.lock().unwrap();
                            pick.pickup()
                        };
                        let copy = gcd_euclid(base.clone(), n.clone());
                        if copy > BigUint::one() && copy < n {
                            println!("CERTIFIED gcd base={base} p={copy} q={} lane={lane}", &n / &copy);
                            stop.store(true, AtomicOrdering::Relaxed);
                            break;
                        }
                        shot_no += 1;
                        let shot_dir = tape_dir_root.join(format!("lane{lane}_shot{shot_no}"));
                        let shot_start = Instant::now();
                        let outcome = run_shot(
                            &kernel, &n, &device, &base, tile, depth,
                            shot_seconds, &shot_dir,
                        );
                        let (rows, completed, failure) = match outcome {
                            Ok((rows, completed)) => (rows, completed, String::new()),
                            Err(message) => (Vec::new(), false, sanitize(&message)),
                        };
                        let d = rows.len();
                        let mut close_notes: Vec<String> = Vec::new();
                        let mut certified: Option<(BigUint, BigUint, BigUint)> = None;
                        if d >= 8 {
                            let m = BigUint::one() << d;
                            let (j_std, j_krn, _) = rebuild_bins(&rows);
                            let mut acc = accumulator.lock().unwrap();
                            for (spelling, k) in [("std", &j_std), ("krn", &j_krn)] {
                                match acc.close_fraction(&k, &m, &base, &n) {
                                    Ok(Some((period, p, q))) => {
                                        close_notes.push(format!("{spelling}:split"));
                                        if &p * &q == n && p > BigUint::one() && q > BigUint::one() {
                                            certified = Some((period, p, q));
                                            break;
                                        }
                                    }
                                    Ok(None) => close_notes.push(format!("{spelling}:no_split")),
                                    Err(message) => {
                                        close_notes.push(format!("{spelling}:err({})", sanitize(&message)));
                                        break;
                                    }
                                }
                            }
                            drop(acc);
                        } else {
                            close_notes.push(format!("depth {d} below closure floor"));
                        }
                        if certified.is_none() {
                            if let Some((p, q)) = report_factors(&shot_dir.join("report.txt")) {
                                if &p * &q == n && p > BigUint::one() && q > BigUint::one() {
                                    close_notes.push("kernel_report:split".to_string());
                                    certified = Some((BigUint::zero(), p, q));
                                }
                            }
                        }
                        let note = close_notes.join(",");
                        let line = format!(
                            "{{\"lane\":{lane},\"device\":\"{device}\",\"base\":\"{base}\",\"tile\":{tile},\"depth_target\":{depth},\"digits\":{d},\"completed\":{completed},\"close\":\"{note}\",\"failure\":\"{failure}\",\"elapsed_s\":{:.2}}}",
                            shot_start.elapsed().as_secs_f64()
                        );
                        println!("SHOT {line}");
                        if let Ok(mut file) = receipt.lock() {
                            let _ = writeln!(file, "{line}");
                            let _ = file.flush();
                        }
                        if let Some((period, p, q)) = certified {
                            println!(
                                "CERTIFIED winding base={base} period={period} p={p} q={q} lane={lane} digits={d} product_closed=true"
                            );
                            stop.store(true, AtomicOrdering::Relaxed);
                            break;
                        }
                    }
                })
                .expect("lane spawn"),
        );
    }
    for handle in handles {
        let _ = handle.join();
    }
    println!(
        "fused-shots: finished, total={:.1}s, receipt={}",
        started.elapsed().as_secs_f64(),
        receipt_path.display()
    );
}
