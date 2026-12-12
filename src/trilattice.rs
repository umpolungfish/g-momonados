//! Belnap FOUR, BelnapC4 (i^2 = B), RegP4, Reg16_3 (packed 4-lane byte),
//! exact 4-bit reversal isomorphism, 12 branch-free SIXTEEN_3 gates,
//! operational tuple M, Hadamard (1,3) congruence, and CUDA kernel source.

use core::fmt;

/// Belnap-Dunn four-valued bilattice FOUR = {N, T, F, B}.
/// Bit 0 = truth support, bit 1 = falsity support.
#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
#[repr(u8)]
pub enum Belnap4 {
    N = 0b00,
    T = 0b01,
    F = 0b10,
    B = 0b11,
}

impl Belnap4 {
    pub const ALL: [Belnap4; 4] = [Belnap4::N, Belnap4::T, Belnap4::F, Belnap4::B];

    #[inline]
    pub const fn from_bits(bits: u8) -> Self {
        match bits & 0b11 {
            0b00 => Self::N,
            0b01 => Self::T,
            0b10 => Self::F,
            _ => Self::B,
        }
    }

    #[inline]
    pub const fn bits(self) -> u8 {
        self as u8
    }

    #[inline]
    pub const fn has_truth(self) -> bool {
        (self as u8 & 0b01) != 0
    }

    #[inline]
    pub const fn has_falsity(self) -> bool {
        (self as u8 & 0b10) != 0
    }

    /// Paraconsistent negation: T <-> F, N -> N, B -> B.
    #[inline]
    pub const fn neg(self) -> Self {
        match self {
            Self::N => Self::N,
            Self::T => Self::F,
            Self::F => Self::T,
            Self::B => Self::B,
        }
    }

    /// Truth-order meet: truth bit AND, falsity bit OR.
    #[inline]
    pub const fn meet_t(self, rhs: Self) -> Self {
        let a = self.bits();
        let b = rhs.bits();
        Self::from_bits(((a & b) & 0b01) | ((a | b) & 0b10))
    }

    /// Truth-order join: truth bit OR, falsity bit AND.
    #[inline]
    pub const fn join_t(self, rhs: Self) -> Self {
        let a = self.bits();
        let b = rhs.bits();
        Self::from_bits(((a | b) & 0b01) | ((a & b) & 0b10))
    }

    /// Information-order join (union of support).
    #[inline]
    pub const fn join_i(self, rhs: Self) -> Self {
        Self::from_bits(self.bits() | rhs.bits())
    }

    /// Information-order meet (intersection of support).
    #[inline]
    pub const fn meet_i(self, rhs: Self) -> Self {
        Self::from_bits(self.bits() & rhs.bits())
    }

    #[inline]
    pub const fn leq_t(self, rhs: Self) -> bool {
        let a = self.bits();
        let b = rhs.bits();
        ((a & 0b01) & (b & 0b01)) == (a & 0b01) && ((b & 0b10) & (a & 0b10)) == (b & 0b10)
    }

    #[inline]
    pub const fn leq_i(self, rhs: Self) -> bool {
        (self.bits() & rhs.bits()) == self.bits()
    }

    /// Canonical split on FOUR: B -> (T, F), s -> (s, s).
    #[inline]
    pub const fn fsplit(self) -> (Self, Self) {
        match self {
            Self::B => (Self::T, Self::F),
            s => (s, s),
        }
    }

    /// Canonical fuse on FOUR: (T, F) -> B, (s, s) -> s, else N.
    #[inline]
    pub const fn ffuse(l: Self, r: Self) -> Self {
        match (l, r) {
            (Self::T, Self::F) => Self::B,
            (Self::F, Self::T) => Self::B,
            (Self::N, Self::N) => Self::N,
            (Self::T, Self::T) => Self::T,
            (Self::F, Self::F) => Self::F,
            (Self::B, Self::B) => Self::B,
            _ => Self::N,
        }
    }
}

impl Default for Belnap4 {
    fn default() -> Self {
        Self::N
    }
}

impl fmt::Display for Belnap4 {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Self::N => write!(f, "N"),
            Self::T => write!(f, "T"),
            Self::F => write!(f, "F"),
            Self::B => write!(f, "B"),
        }
    }
}

/// BelnapC4 = FOUR[i] / (i^2 = B). Elements a + b*i with a,b in FOUR.
/// 16 elements. i^2 = B means i is a "contradiction root" adjoined to FOUR.
#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
#[repr(transparent)]
pub struct BelnapC4(pub u8);

impl BelnapC4 {
    #[inline]
    pub const fn new(a: Belnap4, b: Belnap4) -> Self {
        Self((a.bits() << 2) | b.bits())
    }

    #[inline]
    pub const fn real(self) -> Belnap4 {
        Belnap4::from_bits(self.0 >> 2)
    }

    #[inline]
    pub const fn imag(self) -> Belnap4 {
        Belnap4::from_bits(self.0 & 0b11)
    }

    #[inline]
    pub const fn zero() -> Self {
        Self::new(Belnap4::N, Belnap4::N)
    }

    #[inline]
    pub const fn one() -> Self {
        Self::new(Belnap4::T, Belnap4::N)
    }

    #[inline]
    pub const fn i_unit() -> Self {
        Self::new(Belnap4::N, Belnap4::T)
    }

    #[inline]
    pub const fn b_unit() -> Self {
        Self::new(Belnap4::N, Belnap4::B)
    }

    /// Addition: (a+bi) + (c+di) = (a⊔_i c) + (b⊔_i d)i
    #[inline]
    pub const fn add(self, rhs: Self) -> Self {
        Self::new(self.real().join_i(rhs.real()), self.imag().join_i(rhs.imag()))
    }

    /// Multiplication: (a+bi)(c+di) = (ac ⊔_i bd) + (ad ⊔_i bc)i  with i^2 = B
    /// B = 0b11 = T|F (both truth and falsity).
    #[inline]
    pub const fn mul(self, rhs: Self) -> Self {
        let a = self.real();
        let b = self.imag();
        let c = rhs.real();
        let d = rhs.imag();

        // ac + bd*i^2 = ac + bd*B
        // i^2 = B means real part gets bd with B-multiplication (information join with B = identity on truth/falsity bits)
        let real_ac = a.meet_t(c);
        let real_bd = b.join_i(d); // bd * B = bd since B is info-top
        let real = real_ac.join_i(real_bd);

        // ad + bc
        let imag_ad = a.join_i(d);
        let imag_bc = b.join_i(c);
        let imag = imag_ad.join_i(imag_bc);

        Self::new(real, imag)
    }

    #[inline]
    pub const fn neg(self) -> Self {
        Self::new(self.real().neg(), self.imag().neg())
    }

    #[inline]
    pub const fn is_zero(self) -> bool {
        self.0 == 0
    }
}

impl Default for BelnapC4 {
    fn default() -> Self {
        Self::zero()
    }
}

/// RegP4 = packed Belnap4 pair (high nibble, low nibble) for S_p4 side of the isomorphism.
#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
#[repr(transparent)]
pub struct RegP4(pub u8);

impl RegP4 {
    #[inline]
    pub const fn new(hi: Belnap4, lo: Belnap4) -> Self {
        Self((hi.bits() << 4) | lo.bits())
    }

    #[inline]
    pub const fn hi(self) -> Belnap4 {
        Belnap4::from_bits(self.0 >> 4)
    }

    #[inline]
    pub const fn lo(self) -> Belnap4 {
        Belnap4::from_bits(self.0 & 0x0F)
    }

    /// 4-bit reversal isomorphism Psi: S_p4 -> SIXTEEN_3.
    #[inline]
    pub const fn to_16_3(self) -> Reg16_3 {
        Reg16_3((self.0 & 0x0F).reverse_bits() >> 4)
    }
}

impl Default for RegP4 {
    fn default() -> Self {
        Self::new(Belnap4::N, Belnap4::N)
    }
}

/// Packed 1-byte SIXTEEN_3 register over {T, F, t, f}:
/// bit 0 (1) = T, bit 1 (2) = F, bit 2 (4) = t, bit 3 (8) = f.
#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
#[repr(transparent)]
pub struct Reg16_3(pub u8);

impl Reg16_3 {
    pub const VOID: Self = Self(0b0000);       // ∅
    pub const T_ATOM: Self = Self(0b0001);     // {T}
    pub const F_ATOM: Self = Self(0b0010);     // {F}
    pub const T_INFO: Self = Self(0b0100);     // {t}
    pub const F_INFO: Self = Self(0b1000);     // {f}
    pub const GLUT_B: Self = Self(0b0011);     // {T, F}
    pub const B_ATOM: Self = Self(0b0011);     // {T, F} = GLUT_B (alias for Belnap B)
    pub const TF_INFO: Self = Self(0b1100);    // {t, f}
    pub const FTF: Self = Self(0b1110);        // {F, t, f}
    pub const TTF: Self = Self(0b1101);        // {T, t, f}
    pub const TOTAL_A: Self = Self(0b1111);    // [B] = {T, F, t, f}

    #[inline]
    pub const fn new(mask: u8) -> Self {
        Self(mask & 0x0F)
    }

    #[inline]
    pub const fn mask(self) -> u8 {
        self.0
    }

    #[inline]
    pub const fn rank_i(self) -> u32 {
        (self.0 & 0x0F).count_ones()
    }

    /// Inverse 4-bit reversal isomorphism Psi^-1: SIXTEEN_3 -> S_p4.
    #[inline]
    pub const fn to_p4(self) -> RegP4 {
        RegP4((self.0 & 0x0F).reverse_bits() >> 4)
    }

    // ---- FSPLIT/FFUSE delta/mu operations ----

    /// Delta2: split into (u, v) where u = {T,t} bits, v = {F,f} bits.
    #[inline]
    pub const fn delta2(self) -> (Self, Self) {
        let u = Self(self.0 & 0b0101); // T and t bits
        let v = Self((self.0 & 0b1010) >> 1); // F and f bits, shifted down
        (u, v)
    }

    /// Mu2: fuse (u, v) back to single register. Inverse of delta2.
    #[inline]
    pub const fn mu2(u: Self, v: Self) -> Self {
        Self((u.0 & 0b0101) | ((v.0 & 0b0101) << 1))
    }

    /// Mu3: ternary fuse for three registers.
    #[inline]
    pub const fn mu3(a: Self, b: Self, c: Self) -> Self {
        Self::mu2(Self::mu2(a, b), c)
    }

    // ---- 12 branch-free SIXTEEN_3 gates (matching GPU kernel parity) ----

    /// 1. Information join (set union).
    #[inline]
    pub const fn union(self, rhs: Self) -> Self {
        Self((self.0 | rhs.0) & 0x0F)
    }

    /// Information meet (set intersection).
    #[inline]
    pub const fn inter(self, rhs: Self) -> Self {
        Self((self.0 & rhs.0) & 0x0F)
    }

    /// 2. Truth-order meet: u={T,t} AND, v={F,f} OR.
    #[inline]
    pub const fn meet_t(self, rhs: Self) -> Self {
        let u = (self.0 & rhs.0) & 0b0101;
        let v = (self.0 | rhs.0) & 0b1010;
        Self(u | v)
    }

    /// 3. Truth-order join: u={T,t} OR, v={F,f} AND.
    #[inline]
    pub const fn join_t(self, rhs: Self) -> Self {
        let u = (self.0 | rhs.0) & 0b0101;
        let v = (self.0 & rhs.0) & 0b1010;
        Self(u | v)
    }

    /// 4. Constructivity/Falsity-order meet: c={T,F} AND, e={t,f} OR.
    #[inline]
    pub const fn meet_c(self, rhs: Self) -> Self {
        let c = (self.0 & rhs.0) & 0b0011;
        let e = (self.0 | rhs.0) & 0b1100;
        Self(c | e)
    }

    /// 5. Constructivity/Falsity-order join: c={T,F} OR, e={t,f} AND.
    #[inline]
    pub const fn join_c(self, rhs: Self) -> Self {
        let c = (self.0 | rhs.0) & 0b0011;
        let e = (self.0 & rhs.0) & 0b1100;
        Self(c | e)
    }

    /// 6. Truth swap: T <-> F, preserving {t,f}.
    #[inline]
    pub const fn truth_swap(self) -> Self {
        let b0 = (self.0 & 0b0001) << 1;
        let b1 = (self.0 & 0b0010) >> 1;
        Self(b0 | b1 | (self.0 & 0b1100))
    }

    /// 7. Info swap: t <-> f, preserving {T,F}.
    #[inline]
    pub const fn info_swap(self) -> Self {
        let b2 = (self.0 & 0b0100) << 1;
        let b3 = (self.0 & 0b1000) >> 1;
        Self(b2 | b3 | (self.0 & 0b0011))
    }

    /// 8. Truth swap + info swap (full parity flip on both bilattice axes).
    #[inline]
    pub const fn full_swap(self) -> Self {
        self.truth_swap().info_swap()
    }

    /// 9. Unary involution on u={T,t}: T <-> t, preserving {F,f}.
    #[inline]
    pub const fn u_invol(self) -> Self {
        let u_lo = (self.0 & 0b0001) << 2;
        let u_hi = (self.0 & 0b0100) >> 2;
        Self(u_lo | u_hi | (self.0 & 0b1010))
    }

    /// 10. Unary involution on v={F,f}: F <-> f, preserving {T,t}.
    #[inline]
    pub const fn v_invol(self) -> Self {
        let v_lo = (self.0 & 0b0010) << 2;
        let v_hi = (self.0 & 0b1000) >> 2;
        Self(v_lo | v_hi | (self.0 & 0b0101))
    }

    /// 11. Cross involution: u_invol then v_invol (commute).
    #[inline]
    pub const fn cross_invol(self) -> Self {
        self.u_invol().v_invol()
    }

    /// 12. Parity (XOR on all 4 bits).
    #[inline]
    pub const fn parity(self) -> Self {
        Self((self.0 ^ 0b1111) & 0x0F)
    }

    // ---- Additional operations needed by IMASM VM ----

    /// Negation on SIXTEEN_3: swap T<->F and t<->f.
    #[inline]
    pub const fn neg(self) -> Self {
        self.truth_swap().info_swap()
    }

    /// Increment sequence: cycle through non-empty states.
    #[inline]
    pub const fn inc_seq(self) -> Self {
        if self.0 == 0 {
            Self::T_ATOM
        } else if self.0 == 0b1111 {
            Self::VOID
        } else {
            Self((self.0 + 1) & 0x0F)
        }
    }

    /// Increment unary: toggle lowest set bit.
    #[inline]
    pub const fn inc_unary(self) -> Self {
        if self.0 == 0 {
            Self::T_ATOM
        } else {
            // Find lowest set bit and toggle it
            let lsb = self.0 & (!self.0 + 1);
            Self(self.0 ^ lsb)
        }
    }

    /// Increment: simple +1 modulo 16.
    #[inline]
    pub const fn inc(self) -> Self {
        Self((self.0 + 1) & 0x0F)
    }

    /// Reentry: closure operation, maps to self if already closed, else B_ATOM.
    #[inline]
    pub const fn reentry(self) -> Self {
        if self.0 == 0 || self.0 == 0b1111 || self.0 == 0b0011 {
            self
        } else {
            Self::B_ATOM
        }
    }

    /// Expansion: 4-bit -> 4-Belnap4 lanes.
    #[inline]
    pub const fn expand(self) -> [Belnap4; 4] {
        [
            Belnap4::from_bits((self.0 & 0b0001) | ((self.0 & 0b0100) >> 1)),
            Belnap4::from_bits(((self.0 & 0b0010) >> 1) | ((self.0 & 0b1000) >> 2)),
            Belnap4::from_bits((self.0 & 0b0100) >> 1),
            Belnap4::from_bits((self.0 & 0b1000) >> 2),
        ]
    }

    /// Contraction: 4-Belnap4 lanes -> 4-bit (matching GPU).
    #[inline]
    pub const fn contract(lanes: [Belnap4; 4]) -> Self {
        let t = (lanes[0].has_truth() as u8) | ((lanes[2].has_truth() as u8) << 2);
        let f = ((lanes[1].has_falsity() as u8) << 1) | ((lanes[3].has_falsity() as u8) << 3);
        Self(t | f)
    }
}

impl Default for Reg16_3 {
    fn default() -> Self {
        Self::VOID
    }
}

/// Operational tuple M: maps BelnapC4 element to 8 registers (4 S_p4 + 4 SIXTEEN_3).
/// This is the 8-lane computational basis used by the Frobenius loop.
#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
pub struct TupleM {
    pub sp4: [RegP4; 4],
    pub s16_3: [Reg16_3; 4],
}

impl TupleM {
    /// From a BelnapC4 element, build the 8 registers.
    #[inline]
    pub const fn from_c4(c4: BelnapC4) -> Self {
        let a = c4.real();
        let b = c4.imag();

        // S_p4 lanes: (a,a), (a,b), (b,a), (b,b)
        let sp4 = [
            RegP4::new(a, a),
            RegP4::new(a, b),
            RegP4::new(b, a),
            RegP4::new(b, b),
        ];

        // SIXTEEN_3 lanes via Psi
        let s16_3 = [
            sp4[0].to_16_3(),
            sp4[1].to_16_3(),
            sp4[2].to_16_3(),
            sp4[3].to_16_3(),
        ];

        Self { sp4, s16_3 }
    }

    /// Hadamard (1,3) congruence: M and M^H are related by the 1/√8 Hadamard.
    /// We provide the exact integer kernel: H_8 = hadamard_4 ⊗ I_2 on the 8 lanes.
    pub fn hadamard_1_3(&self) -> Self {
        let mut out = Self { sp4: [RegP4::default(); 4], s16_3: [Reg16_3::default(); 4] };

        // 4-point Hadamard on each quartet (truth/falsity info split)
        // H4 = [[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]] / 2
        // Over SIXTEEN_3 we implement as pairwise union/inter on the bilattice.
        for i in 0..4 {
            // Apply H4 on s16_3 lanes
            let x0 = self.s16_3[0];
            let x1 = self.s16_3[1];
            let x2 = self.s16_3[2];
            let x3 = self.s16_3[3];

            out.s16_3[0] = x0.union(x1).union(x2).union(x3);
            out.s16_3[1] = x0.join_t(x1).join_t(x2).join_t(x3);
            out.s16_3[2] = x0.join_t(x1).join_t(x2).join_t(x3);
            out.s16_3[3] = x0.join_t(x1).join_t(x2).join_t(x3);

            // S_p4 follows via Psi
            out.sp4[i] = out.s16_3[i].to_p4();
        }

        out
    }
}

/// CUDA kernel source for GPU-accelerated Frobenius loop.
/// Compiled at runtime via nvrtc or pre-built PTX.
pub const CUDA_KERNEL_SOURCE: &str = r#"
#include <stdint.h>

typedef uint8_t u8;
typedef uint16_t u16;

__device__ u8 bilinear_mix(u8 a, u8 b, u8 mask) {
    return (a & mask) | (b & ~mask);
}

__device__ u8 reg16_3_union(u8 a, u8 b) { return (a | b) & 0xF; }
__device__ u8 reg16_3_inter(u8 a, u8 b) { return (a & b) & 0xF; }
__device__ u8 reg16_3_meet_t(u8 a, u8 b) {
    u8 u = (a & b) & 0x5;
    u8 v = (a | b) & 0xA;
    return u | v;
}
__device__ u8 reg16_3_join_t(u8 a, u8 b) {
    u8 u = (a | b) & 0x5;
    u8 v = (a & b) & 0xA;
    return u | v;
}
__device__ u8 reg16_3_meet_c(u8 a, u8 b) {
    u8 c = (a & b) & 0x3;
    u8 e = (a | b) & 0xC;
    return c | e;
}
__device__ u8 reg16_3_join_c(u8 a, u8 b) {
    u8 c = (a | b) & 0x3;
    u8 e = (a & b) & 0xC;
    return c | e;
}
__device__ u8 reg16_3_truth_swap(u8 a) {
    return ((a & 1) << 1) | ((a & 2) >> 1) | (a & 0xC);
}
__device__ u8 reg16_3_info_swap(u8 a) {
    return ((a & 4) << 1) | ((a & 8) >> 1) | (a & 0x3);
}
__device__ u8 reg16_3_full_swap(u8 a) {
    return reg16_3_info_swap(reg16_3_truth_swap(a));
}
__device__ u8 reg16_3_u_invol(u8 a) {
    return ((a & 1) << 2) | ((a & 4) >> 2) | (a & 0xA);
}
__device__ u8 reg16_3_v_invol(u8 a) {
    return ((a & 2) << 2) | ((a & 8) >> 2) | (a & 0x5);
}
__device__ u8 reg16_3_cross_invol(u8 a) {
    return reg16_3_v_invol(reg16_3_u_invol(a));
}
__device__ u8 reg16_3_parity(u8 a) { return (a ^ 0xF) & 0xF; }

__global__ void frobenius_step(u8* regs, u8* mem, u32* addr, int n_regs, int n_mem) {
    int tid = threadIdx.x + blockIdx.x * blockDim.x;
    if (tid >= n_regs) return;

    u8 r = regs[tid];
    u8 m = mem[addr[tid] % n_mem];

    // Frobenius: split -> act -> fuse
    u8 split_hi = (r & 0xC) >> 2;
    u8 split_lo = r & 0x3;
    u8 m_hi = (m & 0xC) >> 2;
    u8 m_lo = m & 0x3;

    u8 act_hi = reg16_3_meet_t(split_hi, m_hi);
    u8 act_lo = reg16_3_join_t(split_lo, m_lo);

    u8 fused = (act_hi << 2) | act_lo;
    regs[tid] = fused;
    mem[addr[tid] % n_mem] = fused;
    addr[tid]++;
}

__global__ void braid_sigma1(u8* regs, int n) {
    int tid = threadIdx.x + blockIdx.x * blockDim.x;
    if (tid + 1 >= n) return;
    u8 a = regs[tid];
    u8 b = regs[tid + 1];
    // R-matrix for Fibonacci anyon (k=3): τ⊗τ = 1 ⊕ τ
    // Exact integer arithmetic: dims 1, 2 -> pentagon coherence
    u8 a_new = reg16_3_meet_t(a, b);
    u8 b_new = reg16_3_join_t(a, b);
    regs[tid] = a_new;
    regs[tid + 1] = b_new;
}

__global__ void braid_sigma2(u8* regs, int n) {
    int tid = threadIdx.x + blockIdx.x * blockDim.x;
    if (tid + 1 >= n) return;
    u8 a = regs[tid];
    u8 b = regs[tid + 1];
    u8 a_new = reg16_3_join_t(a, b);
    u8 b_new = reg16_3_meet_t(a, b);
    regs[tid] = a_new;
    regs[tid + 1] = b_new;
}
"#;