// interrupts_hosted.rs — the interrupt surface on a host that has an OS.
//
// Nothing here is emulated. A hosted process does not own the IDT, does not
// remap the PIC, and has no business programming the PIT; the host kernel is
// already doing all three. What the rest of the kernel actually asks of this
// module is four questions, and on a host the answers are constants except
// for escape, which is real.
//
// The timer answers are `false`/`0` rather than a simulated tick because the
// callers use them to decide whether a periodic slot is due. On bare metal that
// is a real 100Hz interrupt. Hosted, there is no such slot, and inventing one
// would make the loop behave differently rather than identically-but-elsewhere.
//
// Escape: the run/watch loops poll `escape_pressed()` each tick. Pressed keys
// arrive on the controlling terminal, so while a run loop is live this module
// holds /dev/tty open nonblocking and polls it. The terminal is put into raw
// mode only inside that window and restored when it closes; the REPL's line
// reading on stdin is untouched, and piped sessions (no controlling terminal,
// or stdin not a terminal) get the old constant-false behaviour, which keeps
// scripted runs bounded by their tick arguments rather than hanging on an
// ESC that can never come.
#![allow(dead_code)]

use std::fs::{File, OpenOptions};
use std::io::{ErrorKind, IsTerminal, Read};
use std::os::unix::fs::OpenOptionsExt;
use std::process::{Command, Stdio};
use std::sync::atomic::{AtomicIsize, Ordering};
use std::sync::Mutex;

/// Linux O_NONBLOCK.
const O_NONBLOCK: i32 = 0o4000;

/// Nesting depth of live run/watch loops. The terminal state is only touched
/// on the 0↔1 transitions, so a run loop inside the watch HUD arms once.
static WATCH_DEPTH: AtomicIsize = AtomicIsize::new(0);
static SAVED_STTY: Mutex<Option<String>> = Mutex::new(None);
static TTY: Mutex<Option<File>> = Mutex::new(None);

fn open_tty() -> Option<File> {
    OpenOptions::new()
        .read(true)
        .custom_flags(O_NONBLOCK)
        .open("/dev/tty")
        .ok()
}

/// Run `stty <args>` against our controlling terminal, returning stdout.
fn stty(args: &[&str], tty: &File) -> Option<String> {
    let out = Command::new("stty")
        .args(args)
        .stdin(Stdio::from(tty.try_clone().ok()?))
        .stdout(Stdio::piped())
        .stderr(Stdio::null())
        .output()
        .ok()?;
    if out.status.success() {
        Some(String::from_utf8_lossy(&out.stdout).trim().to_string())
    } else {
        None
    }
}

fn tty_handle() -> Option<File> {
    let guard = TTY.lock().ok()?;
    guard.as_ref().and_then(|f| f.try_clone().ok())
}

/// Arm escape watching for one run/watch loop. Returns a guard; on drop the
/// terminal is restored and watching stops. Nested loops arm the same window
/// twice and restore once, at the outermost drop.
pub fn watch_guard() -> WatchGuard {
    if WATCH_DEPTH.fetch_add(1, Ordering::AcqRel) == 0 {
        let tty = if std::io::stdin().is_terminal() { open_tty() } else { None };
        if let Some(t) = tty {
            let mut saved_opt = SAVED_STTY.lock().ok();
            let mut tty_opt = TTY.lock().ok();
            let saved = stty(&["-g"], &t);
            let mut armed = false;
            if let (Some(slot), Some(s)) = (saved_opt.as_mut(), &saved) {
                if stty(&["raw", "-echo", "min", "0", "time", "0"], &t).is_some() {
                    **slot = Some(s.clone());
                    armed = true;
                }
            }
            if armed {
                if let Some(slot) = tty_opt.as_mut() {
                    **slot = Some(t);
                    // The terminal is now raw and a display loop is about to
                    // own the screen: vessel capture must pass bytes through,
                    // or the HUD accumulates until the command ends.
                    crate::runtime_nesting::set_live_display(true);
                }
            }
        }
    }
    WatchGuard
}

/// Drop point for `watch_guard`. Do not call directly; the guard owns the
/// restore.
pub struct WatchGuard;

impl Drop for WatchGuard {
    fn drop(&mut self) {
        if WATCH_DEPTH.fetch_sub(1, Ordering::AcqRel) != 1 {
            return;
        }
        crate::runtime_nesting::set_live_display(false);
        if let Ok(mut t) = TTY.lock() {
            *t = None;
        }
        if let Ok(mut saved) = SAVED_STTY.lock() {
            if let Some(s) = saved.take() {
                if let Some(tty) = open_tty() {
                    let _ = stty(&[&s], &tty);
                }
            }
        }
    }
}

/// True while a run/watch loop has a live terminal to watch. Callers use it
/// to decide between "run until ESC" and "run until the tick bound".
pub fn tty_watchable() -> bool {
    WATCH_DEPTH.load(Ordering::Acquire) > 0
        && TTY.lock().map(|g| g.is_some()).unwrap_or(false)
}

/// No PIT, so no ticks have accrued.
pub fn pending_ticks() -> u64 { 0 }

/// No periodic slot is ever due.
pub fn timer_ready() -> bool { false }

/// Escape is a keyboard-controller read on bare metal. Hosted, a live run
/// loop polls the controlling terminal; outside such a loop the answer stays
/// false — nothing else reads keys here, and the REPL's line reader owns
/// stdin.
pub fn escape_pressed() -> bool {
    if WATCH_DEPTH.load(Ordering::Acquire) == 0 {
        return false;
    }
    let Some(mut tty) = tty_handle() else { return false };
    let mut byte = [0u8; 1];
    loop {
        match tty.read(&mut byte) {
            Ok(1) => {
                if byte[0] == 0x1b {
                    return true;
                }
                // Any other key typed during the run is not part of the
                // command line the REPL will read next; discard it.
            }
            Ok(_) => return false,
            Err(e) if e.kind() == ErrorKind::WouldBlock => return false,
            Err(_) => return false,
        }
    }
}

pub fn init_idt() {}
pub fn remap_pic() {}
pub fn init_pit(_hz: u32) {}

/// Boot calls this once. On a host it is the whole of what needs doing.
pub fn init(_hz: u32) {}
