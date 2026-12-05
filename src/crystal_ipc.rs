//! Zero-copy CUDA pinned/unified ring ABI for `g-momonados` <-> `Vox` <-> `sic-tool` (`gpu_ipc_no_serialization`).

use std::sync::atomic::{AtomicU32, Ordering};

pub const GMOM_IPC_MAGIC: u32 = 0x474D_4F32; // "GMO2"
pub const GMOM_IPC_RING_CAP: usize = 256;

#[repr(C)]
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct CrystalIpcSlot {
    pub crystal_addr: u32,
    pub reg16_state: u8,
    pub phase_bit: u8,
    pub work_rem: u8,
    pub flags: u8,
    pub mu_delta_tag: u64,
    pub sic_masses_q32: [u64; 4],
}

impl Default for CrystalIpcSlot {
    fn default() -> Self {
        Self {
            crystal_addr: 0,
            reg16_state: 0,
            phase_bit: 0,
            work_rem: 4,
            flags: 0,
            mu_delta_tag: 0,
            sic_masses_q32: [0; 4],
        }
    }
}

#[repr(C)]
pub struct CrystalRingHeader {
    pub magic: u32,
    pub capacity: u32,
    pub head: AtomicU32,
    pub tail: AtomicU32,
    /// Monotonic CALM CRDT accumulator per bank (`join_i` = bitwise OR).
    pub calm_bank: [AtomicU32; 16],
}

impl CrystalRingHeader {
    pub fn new() -> Self {
        Self {
            magic: GMOM_IPC_MAGIC,
            capacity: GMOM_IPC_RING_CAP as u32,
            head: AtomicU32::new(0),
            tail: AtomicU32::new(0),
            calm_bank: std::array::from_fn(|_| AtomicU32::new(0)),
        }
    }

    pub fn calm_join_reg16(&self, bank_idx: usize, reg16: u8) -> u32 {
        let idx = bank_idx % self.calm_bank.len();
        self.calm_bank[idx].fetch_or((reg16 & 0x0F) as u32, Ordering::AcqRel)
    }
}

impl Default for CrystalRingHeader {
    fn default() -> Self {
        Self::new()
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn calm_join_is_monotone_and_idempotent() {
        let hdr = CrystalRingHeader::new();
        assert_eq!(hdr.magic, GMOM_IPC_MAGIC);
        hdr.calm_join_reg16(0, 0x04);
        hdr.calm_join_reg16(0, 0x02);
        hdr.calm_join_reg16(0, 0x02);
        assert_eq!(hdr.calm_bank[0].load(Ordering::Acquire), 0x06);
    }
}
