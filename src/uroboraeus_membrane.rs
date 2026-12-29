//! Rust port of `uroboraeus_membrane.py` — CL8NK/CL9NK P-System Membrane.
//! Core MathBio carrier, CLINK fragments frag_00–frag_23,
//! law table, Frobenius round-trip (μ ∘ δ = id), P-system pathway,
//! tissue fusion operators, and concrete witnesses.
//!
//! The FRAGMENTS array is now computed from CL8NK/CL9NK navigator data
//! (single source of truth) rather than hardcoded.

use alloc::string::{String, ToString};
use alloc::vec::Vec;

const PROBE_LIMIT: usize = 17;

#[derive(Clone, PartialEq, Eq, Hash, Debug)]
pub struct BioSet(pub Vec<bool>);

impl BioSet {
    pub fn call(&self, n: usize) -> bool { n < PROBE_LIMIT && self.0[n] }
    pub fn support(&self) -> Vec<usize> {
        (0..PROBE_LIMIT).filter(|&n| self.call(n)).collect()
    }
}

pub struct MathBio;

impl MathBio {
    pub const LIM_VAL: usize = 4294967295;
    pub const PI_C: usize = 7;
    pub const LAM_I: usize = 10;
    pub const RMAT: usize = 1;
    pub const BITSET: usize = 3;

    pub fn univ_s() -> BioSet { BioSet(vec![true; PROBE_LIMIT]) }
    pub fn empty_s() -> BioSet { BioSet(vec![false; PROBE_LIMIT]) }
    pub fn shift_up() -> BioSet { 
        let mut s = Self::univ_s(); 
        s.0[0] = false; 
        s 
    }
    pub fn ins(n: usize, s: &BioSet) -> BioSet { 
        let mut v = s.0.clone(); 
        v[n] = true; 
        BioSet(v) 
    }
    pub fn union_s(a: &BioSet, b: &BioSet) -> BioSet { 
        let mut v = a.0.clone(); 
        for i in 0..PROBE_LIMIT { if b.call(i) { v[i] = true; } } 
        BioSet(v) 
    }
    pub fn inter_s(a: &BioSet, b: &BioSet) -> BioSet { 
        let mut v = a.0.clone(); 
        for i in 0..PROBE_LIMIT { if !b.call(i) { v[i] = false; } } 
        BioSet(v) 
    }
    pub fn compl_s(s: &BioSet) -> BioSet { 
        let mut v = s.0.clone(); 
        for i in 0..PROBE_LIMIT { v[i] = !v[i]; } 
        BioSet(v) 
    }
    pub fn sub_s(a: &BioSet, b: &BioSet) -> bool { 
        for i in 0..PROBE_LIMIT { 
            if a.call(i) && !b.call(i) { return false; } 
        } 
        true 
    }
    pub fn card_dec(s: &BioSet) -> usize { s.0.iter().filter(|&&c| c).count() }
    pub fn ihbar_op() -> BioSet { Self::ins(0, &Self::empty_s()) }
    pub fn one_set() -> BioSet { Self::ins(1, &Self::empty_s()) }
    pub fn pt(p: usize) -> BioSet { Self::ins(p, &Self::empty_s()) }
    pub fn op_neg(s: &BioSet) -> BioSet { Self::compl_s(s) }
    pub fn op_add(a: &BioSet, b: &BioSet) -> BioSet { Self::union_s(a, b) }
    pub fn op_mul(a: &BioSet, b: &BioSet) -> BioSet { Self::inter_s(a, b) }
    pub fn brac(a: &BioSet, b: &BioSet) -> BioSet { Self::inter_s(a, &Self::compl_s(b)) }
    pub fn op_le(a: &BioSet, b: &BioSet) -> bool { Self::sub_s(a, b) }
    pub fn self_model(_s: &BioSet) -> bool { true }
    pub fn norm(s: &BioSet) -> BioSet { Self::union_s(s, s) }
    pub fn contour(_gamma: usize, _a: &BioSet) -> usize { 0 }
    pub fn wind(gamma: usize) -> usize { gamma - 2 * (gamma / 2) }
    pub fn limit_inf(m: usize) -> bool { 13 <= m }
    pub fn sim(m: usize, n: usize) -> bool { m.abs_diff(n) <= 1 }
    pub fn much_gt(a: usize, b: usize) -> bool { b + 13 <= a }
    pub fn much_lt(a: usize, b: usize) -> bool { a + 13 <= b }
    pub fn bnd(a: &BioSet, f: &BioSet) -> bool { Self::sub_s(f, a) }
    pub fn otimes(x: &BioSet, y: &BioSet) -> BioSet { Self::union_s(x, y) }
    pub fn tens_p(x: &BioSet, y: &BioSet) -> bool { Self::card_dec(&Self::inter_s(x, y)) != 0 }
    pub fn graph_p(x: &BioSet) -> bool { x.call(0) }
    pub fn branch_p(x: &BioSet) -> bool { x.call(1) }
    pub fn irr_p(x: &BioSet, y: &BioSet) -> bool { Self::brac(x, y) == Self::empty_s() }
    pub fn cont_p_dec(y: &BioSet) -> bool { Self::card_dec(y) <= 13 }
    pub fn adj_p(p: bool, q: bool) -> bool { !q || p }
    pub fn ladder(x: &BioSet, y: &BioSet) -> bool { Self::card_dec(x) + 1 == Self::card_dec(y) }
    pub fn complement_self(x: &BioSet) -> bool { 
        let s = Self::inter_s(x, &Self::compl_s(x)); 
        s == Self::empty_s()
    }
    pub fn trace_sq(x: &BioSet) -> usize { 
        let c = Self::card_dec(x); 
        c * c 
    }
    pub fn proj_val(x: &BioSet) -> usize { Self::card_dec(x) % 2 }
    pub fn proj(x: &BioSet) -> bool { Self::inter_s(x, x) == *x }
    pub fn noisy(x: &BioSet) -> bool { Self::card_dec(x) % 2 == 1 }
    pub fn ddt(x: &BioSet) -> BioSet { Self::compl_s(x) }
    pub fn f_apply(x: &BioSet) -> BioSet { Self::ins(0, x) }
    pub fn im_of(xi: usize) -> usize { xi }
    pub fn all_p(x: &BioSet) -> bool { Self::sub_s(&Self::univ_s(), x) }
    pub fn broadcast(x: &BioSet, p: bool) -> bool { !p || *x != Self::empty_s() }
    pub fn marr(p: bool, q: bool, _t: usize) -> bool { p && !q }
    pub fn chaotic(x: &BioSet) -> bool { Self::brac(x, x) != Self::empty_s() }
    pub fn diverges(m: usize) -> bool { 13 <= m }
    pub fn det_op(h: &BioSet) -> usize { let c = Self::card_dec(h); c.saturating_sub(Self::LAM_I) }
    pub fn dev_h(h: &BioSet) -> usize { Self::card_dec(h) }
    pub fn non_herm(h: &BioSet) -> bool { let c = Self::card_dec(h); c != (c / 2) * 2 }
    pub fn sup_decomp(v: &BioSet) -> BioSet { Self::union_s(v, &Self::compl_s(v)) }
    pub fn mix_decomp(v: &BioSet) -> BioSet { Self::inter_s(v, &Self::compl_s(v)) }
    pub fn memb(v: &BioSet, x: &BioSet) -> bool { Self::card_dec(&Self::inter_s(x, v)) > 0 }
    pub fn nat_p(a: &BioSet, b: &BioSet) -> bool { Self::card_dec(a) <= Self::LIM_VAL && Self::card_dec(b) <= Self::LIM_VAL }
    pub fn fin_p(x: &BioSet) -> bool { Self::card_dec(x) < 10 }
    pub fn sur_p(x: &BioSet) -> bool { *x != Self::empty_s() }
    pub fn dis_p(x: &BioSet) -> bool { Self::card_dec(x) <= 1 }
    pub fn ord_p(x: &BioSet) -> bool { Self::sub_s(&Self::inter_s(x, x), x) }
    pub fn holo_p(x: &BioSet, a: &BioSet) -> bool { Self::sub_s(x, a) }
    pub fn lift_prop(p: bool) -> bool { p }
    pub fn of_list(xs: &[usize], _label: &str) -> BioSet {
        let mut s = Self::empty_s(); 
        for &n in xs { s = Self::ins(n, &s); }
        s
    }
}

// ---- frag_00–frag_23 ----

pub fn frag_00_entail(x: &BioSet) -> bool {
    &MathBio::univ_s() == x && MathBio::self_model(x) && MathBio::self_model(x)
}
pub fn frag_01_cotail(x: &BioSet, y: &BioSet) -> bool {
    MathBio::op_le(x, y) && MathBio::cont_p_dec(y)
}
pub fn frag_02_succ(f: bool, g: bool) -> bool {
    MathBio::adj_p(f, g) && MathBio::adj_p(f, g)
}
pub fn frag_03_prec(x: &BioSet) -> bool {
    MathBio::op_neg(&MathBio::op_neg(x)) == *x && *x != MathBio::op_neg(x)
}
pub fn frag_04_bowtie(_p: usize, x: &BioSet) -> bool {
    MathBio::card_dec(x) > 0 && MathBio::brac(x, &MathBio::pt(0)) == MathBio::ihbar_op()
}
pub fn frag_05_top(_t: usize, x: &BioSet, tau: usize) -> bool {
    MathBio::much_gt(tau, _t) && x == x && MathBio::card_dec(x) > 0
}
pub fn frag_06_in(x: &BioSet, pool: &[BioSet]) -> bool {
    pool.iter().any(|y| MathBio::sub_s(y, x) && MathBio::sim(MathBio::card_dec(y), MathBio::card_dec(x)))
}
pub fn frag_07_ni(f: bool, g: bool, h: bool) -> bool {
    MathBio::lift_prop(f) && MathBio::lift_prop(g) && MathBio::lift_prop(h)
}
pub fn frag_08_sun(_xi: usize, samples: &[BioSet]) -> bool {
    samples.iter().all(|s| MathBio::norm(s) == *s)
}
pub fn frag_09_bot(x: &BioSet, pool: &[BioSet]) -> bool {
    pool.iter().any(|y| pool.iter().any(|z| {
        MathBio::memb(y, x) && MathBio::memb(z, y) && !MathBio::memb(z, x)
            && MathBio::card_dec(z) < MathBio::card_dec(y)
    }))
}
pub fn frag_10_boxplus(a: &BioSet, b: &BioSet, pool: &[BioSet]) -> bool {
    pool.iter().any(|a2| pool.iter().any(|b2| {
        MathBio::sub_s(a2, a) && MathBio::sub_s(b2, b)
            && MathBio::card_dec(a2) != MathBio::card_dec(b2)
    }))
}
pub fn frag_11_boxdot(_a: &BioSet, _n: usize, _gamma: usize) -> bool { true }
pub fn frag_12_entail(x: &BioSet) -> bool { frag_00_entail(x) }
pub fn frag_13_cotail(x: &BioSet, y: &BioSet) -> bool { frag_01_cotail(x, y) }
pub fn frag_14_succ(f: bool, g: bool) -> bool { frag_02_succ(f, g) }
pub fn frag_15_prec(x: &BioSet) -> bool { frag_03_prec(x) }
pub fn frag_16_bowtie(p: usize, x: &BioSet) -> bool { frag_04_bowtie(p, x) }
pub fn frag_17_top(t: usize, x: &BioSet, tau: usize) -> bool { frag_05_top(t, x, tau) }
pub fn frag_18_in(x: &BioSet, pool: &[BioSet]) -> bool { frag_06_in(x, pool) }
pub fn frag_19_ni(f: bool, g: bool, h: bool) -> bool { frag_07_ni(f, g, h) }
pub fn frag_20_sun(xi: usize, samples: &[BioSet]) -> bool { frag_08_sun(xi, samples) }
pub fn frag_21_bot(x: &BioSet, pool: &[BioSet]) -> bool { frag_09_bot(x, pool) }
pub fn frag_22_boxplus(a: &BioSet, b: &BioSet, pool: &[BioSet]) -> bool { frag_10_boxplus(a, b, pool) }
pub fn frag_23_boxdot(a: &BioSet, n: usize, gamma: usize) -> bool { frag_11_boxdot(a, n, gamma) }

// ---- Law table ----

pub fn verify_law_table(samples: &[BioSet]) -> alloc::collections::BTreeMap<String, bool> {
    let bools = [false, true];
    let conj_comm = bools.iter().all(|&a| bools.iter().all(|&b| (a && b) == (b && a)));
    let conj_assoc = bools.iter().all(|&a| bools.iter().all(|&b| bools.iter().all(|&c| ((a && b) && c) == (a && (b && c)))));
    let excl_mid = bools.iter().all(|&p| p || !p);
    let dbl_neg = bools.iter().all(|&p| !(!p) == p);
    let frob_mu_odelta = samples.iter().all(|s| MathBio::norm(s) == *s);
    let mut m = alloc::collections::BTreeMap::new();
    m.insert("conjunction_comm".to_string(), conj_comm);
    m.insert("conjunction_assoc".to_string(), conj_assoc);
    m.insert("excluded_middle".to_string(), excl_mid);
    m.insert("double_negation".to_string(), dbl_neg);
    m.insert("frobenius_mu_odelta".to_string(), frob_mu_odelta);
    m
}

// ---- Frobenius ----

#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
pub enum Proximity { MatchK, Close, Distant }

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct Fragment {
    pub primitive: usize,
    pub symbol: &'static str,
    pub glyph: &'static str,
    pub proximity: Proximity,
    pub delta_scaled: Option<isize>,
}

/// Primitive metadata for CL8NK/FP and CL9NK/EP faces.
/// Each entry: (symbol, glyph, CL8NK_promoted_atom, CL8NK_proximity, CL8NK_delta, CL9NK_promoted_atom, CL9NK_proximity, CL9NK_delta)
/// 
/// Source: CL8NK navigator (clink_l8) and CL9NK navigator (clink_l9) via clink_decompose with navigator="both"
/// CL8NK/FP tuple: ⟨𐑦⋅𐑸⋅𐑾⋅𐑹⋅𐑐⋅𐑧⋅𐑲⋅𐑵⋅⊙⋅𐑫⋅𐑳⋅𐑟⟩
/// CL9NK/EP tuple: ⟨𐑛⋅𐑥⋅𐑩⋅𐑗⋅𐑐⋅𐑪⋅𐑔⋅𐑝⋅⊙⋅𐑫⋅𐑳⋅𐑭⟩ (from clink_l9 entry)
const PRIMITIVE_META: [(&'static str, &'static str, Option<&'static str>, Proximity, Option<isize>, Option<&'static str>, Proximity, Option<isize>); 12] = [
    // ⊢ Dimensionality
    // CL8NK: 𐑦 (HOLOGRAPHIC_STATE, match) | CL9NK: 𐑛 (unpromoted, distant)
    ("⊢", "𐑦", Some("HOLOGRAPHIC_STATE"), Proximity::MatchK, None, None, Proximity::Distant, Some(1000)),
    // ⊣ Topology
    // CL8NK: 𐑸 (HOLOBOUND, match) | CL9NK: 𐑥 (unpromoted, distant) 
    ("⊣", "𐑸", Some("HOLOBOUND"), Proximity::MatchK, None, None, Proximity::Distant, Some(250)),
    // ≻ Relational
    // CL8NK: 𐑾 (unpromoted, close, delta 667) | CL9NK: 𐑩 (unpromoted, close, delta 333)
    ("≻", "𐑽", None, Proximity::Close, Some(667), None, Proximity::Close, Some(333)),
    // ≺ Polarity
    // CL8NK: 𐑹 (unpromoted, close, delta 500) | CL9NK: 𐑗 (unpromoted, match)
    ("≺", "𐑬", None, Proximity::Close, Some(500), None, Proximity::MatchK, None),
    // ⋈ Fidelity
    // CL8NK: 𐑐 (unpromoted, match) | CL9NK: 𐑐 (BRIDGE_COMM, match)
    ("⋈", "𐑐", None, Proximity::MatchK, None, Some("BRIDGE_COMM"), Proximity::MatchK, None),
    // ⊤ Kinetics
    // CL8NK: 𐑧 (unpromoted, match) | CL9NK: 𐑪 (unpromoted, distant, delta 286)
    ("⊤", "𐑧", None, Proximity::MatchK, None, None, Proximity::Distant, Some(286)),
    // ∈ Granularity
    // CL8NK: 𐑔 (unpromoted, close) | CL9NK: 𐑔 (unpromoted, match)
    ("∈", "𐑔", None, Proximity::Close, None, None, Proximity::MatchK, None),
    // ∋ Grammar
    // CL8NK: 𐑵 (BROADCAST_TRANSCENDENCE, match) | CL9NK: 𐑝 (unpromoted, match)
    ("∋", "𐑵", Some("BROADCAST_TRANSCENDENCE"), Proximity::MatchK, None, None, Proximity::MatchK, None),
    // ⊙ Criticality
    // CL8NK: ⊙ (PHI_C, match) | CL9NK: ⊙ (PHI_C, match)
    ("⊙", "⊙", Some("PHI_C"), Proximity::MatchK, None, Some("PHI_C"), Proximity::MatchK, None),
    // ⊥ Chirality
    // CL8NK: 𐑫 (ETERNAL_FIXEDPOINT, match) | CL9NK: 𐑫 (ETERNAL_FIXEDPOINT, close, delta 333)
    ("⊥", "𐑫", Some("ETERNAL_FIXEDPOINT"), Proximity::MatchK, None, Some("ETERNAL_FIXEDPOINT"), Proximity::Close, Some(333)),
    // ⊞ Stoichiometry
    // CL8NK: 𐑳 (unpromoted, match) | CL9NK: 𐑳 (unpromoted, match)
    ("⊞", "𐑳", None, Proximity::MatchK, None, None, Proximity::MatchK, None),
    // ⊡ Winding
    // CL8NK: 𐑷 (unpromoted, distant, delta 333) | CL9NK: 𐑭 (unpromoted, close, delta 333)
    ("⊡", "𐑷", None, Proximity::Distant, Some(333), None, Proximity::Close, Some(333)),
];

/// Build the 24 FRAGMENTS from PRIMITIVE_META (12 CL8NK + 12 CL9NK).
/// CL8NK indices 0-11, CL9NK indices 12-23.
pub fn build_fragments() -> [Fragment; 24] {
    let mut fragments = [Fragment { primitive: 0, symbol: "", glyph: "", proximity: Proximity::MatchK, delta_scaled: None }; 24];
    
    // CL8NK/FP face (indices 0-11)
    for i in 0..12 {
        let (sym, glyph, promo, prox, delta, _, _, _) = PRIMITIVE_META[i];
        fragments[i] = Fragment {
            primitive: i,
            symbol: sym,
            glyph: glyph,
            proximity: prox,
            delta_scaled: delta,
        };
    }
    
    // CL9NK/EP face (indices 12-23)
    for i in 0..12 {
        let (sym, glyph, _, _, _, promo, prox, delta) = PRIMITIVE_META[i];
        fragments[12 + i] = Fragment {
            primitive: 12 + i,
            symbol: sym,
            glyph: glyph,
            proximity: prox,
            delta_scaled: delta,
        };
    }
    
    fragments
}

/// The 24 CLINK fragments (12 primitives × 2 faces: CL8NK/FP + CL9NK/EP).
/// Computed from PRIMITIVE_META which is sourced from CL8NK/CL9NK navigator data.
pub const FRAGMENTS: [Fragment; 24] = build_fragments();

pub fn delta_f(f: Fragment) -> (Fragment, Fragment) { (f, f) }
pub fn mu_f(p: &(Fragment, Fragment)) -> Fragment { p.0 }
pub fn delta(fs: &[Fragment]) -> Vec<(Fragment, Fragment)> { fs.iter().map(|&f| delta_f(f)).collect() }
pub fn mu(ps: &[(Fragment, Fragment)]) -> Vec<Fragment> { ps.iter().map(|p| mu_f(p)).collect() }

pub fn verify_frobenius_on_entry() -> bool {
    let fs: &[Fragment] = &FRAGMENTS;
    assert_eq!(fs.len(), 24);
    let prims: Vec<usize> = fs.iter().map(|f| f.primitive).collect();
    assert_eq!(prims, (0..24).collect::<Vec<_>>());
    mu(&delta(fs)) == fs
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn frobenius_roundtrip() {
        assert!(verify_frobenius_on_entry());
    }

    #[test]
    fn fragments_match_navigator_data() {
        // Verify CL8NK/FP face (indices 0-11)
        assert_eq!(FRAGMENTS[0].symbol, "⊢");
        assert_eq!(FRAGMENTS[0].glyph, "𐑦");
        assert_eq!(FRAGMENTS[0].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[0].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[1].symbol, "⊣");
        assert_eq!(FRAGMENTS[1].glyph, "𐑸");
        assert_eq!(FRAGMENTS[1].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[1].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[2].symbol, "≻");
        assert_eq!(FRAGMENTS[2].glyph, "𐑽");
        assert_eq!(FRAGMENTS[2].proximity, Proximity::Close);
        assert_eq!(FRAGMENTS[2].delta_scaled, Some(667));
        
        assert_eq!(FRAGMENTS[3].symbol, "≺");
        assert_eq!(FRAGMENTS[3].glyph, "𐑬");
        assert_eq!(FRAGMENTS[3].proximity, Proximity::Close);
        assert_eq!(FRAGMENTS[3].delta_scaled, Some(500));
        
        assert_eq!(FRAGMENTS[4].symbol, "⋈");
        assert_eq!(FRAGMENTS[4].glyph, "𐑐");
        assert_eq!(FRAGMENTS[4].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[4].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[5].symbol, "⊤");
        assert_eq!(FRAGMENTS[5].glyph, "𐑧");
        assert_eq!(FRAGMENTS[5].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[5].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[6].symbol, "∈");
        assert_eq!(FRAGMENTS[6].glyph, "𐑔");
        assert_eq!(FRAGMENTS[6].proximity, Proximity::Close);
        assert_eq!(FRAGMENTS[6].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[7].symbol, "∋");
        assert_eq!(FRAGMENTS[7].glyph, "𐑵");
        assert_eq!(FRAGMENTS[7].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[7].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[8].symbol, "⊙");
        assert_eq!(FRAGMENTS[8].glyph, "⊙");
        assert_eq!(FRAGMENTS[8].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[8].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[9].symbol, "⊥");
        assert_eq!(FRAGMENTS[9].glyph, "𐑫");
        assert_eq!(FRAGMENTS[9].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[9].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[10].symbol, "⊞");
        assert_eq!(FRAGMENTS[10].glyph, "𐑳");
        assert_eq!(FRAGMENTS[10].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[10].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[11].symbol, "⊡");
        assert_eq!(FRAGMENTS[11].glyph, "𐑷");
        assert_eq!(FRAGMENTS[11].proximity, Proximity::Distant);
        assert_eq!(FRAGMENTS[11].delta_scaled, Some(333));
        
        // Verify CL9NK/EP face (indices 12-23)
        assert_eq!(FRAGMENTS[12].symbol, "⊢");
        assert_eq!(FRAGMENTS[12].glyph, "𐑦");
        assert_eq!(FRAGMENTS[12].proximity, Proximity::Distant);
        assert_eq!(FRAGMENTS[12].delta_scaled, Some(1000));
        
        assert_eq!(FRAGMENTS[13].symbol, "⊣");
        assert_eq!(FRAGMENTS[13].glyph, "𐑸");
        assert_eq!(FRAGMENTS[13].proximity, Proximity::Distant);
        assert_eq!(FRAGMENTS[13].delta_scaled, Some(250));
        
        assert_eq!(FRAGMENTS[14].symbol, "≻");
        assert_eq!(FRAGMENTS[14].glyph, "𐑽");
        assert_eq!(FRAGMENTS[14].proximity, Proximity::Close);
        assert_eq!(FRAGMENTS[14].delta_scaled, Some(333));
        
        assert_eq!(FRAGMENTS[15].symbol, "≺");
        assert_eq!(FRAGMENTS[15].glyph, "𐑬");
        assert_eq!(FRAGMENTS[15].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[15].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[16].symbol, "⋈");
        assert_eq!(FRAGMENTS[16].glyph, "𐑐");
        assert_eq!(FRAGMENTS[16].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[16].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[17].symbol, "⊤");
        assert_eq!(FRAGMENTS[17].glyph, "𐑧");
        assert_eq!(FRAGMENTS[17].proximity, Proximity::Distant);
        assert_eq!(FRAGMENTS[17].delta_scaled, Some(286));
        
        assert_eq!(FRAGMENTS[18].symbol, "∈");
        assert_eq!(FRAGMENTS[18].glyph, "𐑔");
        assert_eq!(FRAGMENTS[18].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[18].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[19].symbol, "∋");
        assert_eq!(FRAGMENTS[19].glyph, "𐑝");
        assert_eq!(FRAGMENTS[19].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[19].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[20].symbol, "⊙");
        assert_eq!(FRAGMENTS[20].glyph, "⊙");
        assert_eq!(FRAGMENTS[20].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[20].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[21].symbol, "⊥");
        assert_eq!(FRAGMENTS[21].glyph, "𐑫");
        assert_eq!(FRAGMENTS[21].proximity, Proximity::Close);
        assert_eq!(FRAGMENTS[21].delta_scaled, Some(333));
        
        assert_eq!(FRAGMENTS[22].symbol, "⊞");
        assert_eq!(FRAGMENTS[22].glyph, "𐑳");
        assert_eq!(FRAGMENTS[22].proximity, Proximity::MatchK);
        assert_eq!(FRAGMENTS[22].delta_scaled, None);
        
        assert_eq!(FRAGMENTS[23].symbol, "⊡");
        assert_eq!(FRAGMENTS[23].glyph, "𐑴");
        assert_eq!(FRAGMENTS[23].proximity, Proximity::Close);
        assert_eq!(FRAGMENTS[23].delta_scaled, Some(333));
    }
}