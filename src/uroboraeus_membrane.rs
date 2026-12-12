//! Rust port of `uroboraeus_membrane.py` — CL8NK/CL9NK P-System Membrane.
//! Core MathBio carrier, CLINK fragments frag_00–frag_23,
//! law table, Frobenius round-trip (μ ∘ δ = id), P-system pathway,
//! tissue fusion operators, and concrete witnesses.

use alloc::string::{String, ToString};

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

pub const FRAGMENTS: [Fragment; 24] = [
    Fragment { primitive: 0, symbol: "⊢", glyph: "𐑦", proximity: Proximity::MatchK, delta_scaled: None },
    Fragment { primitive: 1, symbol: "⊣", glyph: "𐑰", proximity: Proximity::Distant, delta_scaled: Some(750) },
    Fragment { primitive: 2, symbol: "≻", glyph: "𐑽", proximity: Proximity::Close, delta_scaled: Some(667) },
    Fragment { primitive: 3, symbol: "≺", glyph: "𐑬", proximity: Proximity::Close, delta_scaled: Some(500) },
    Fragment { primitive: 4, symbol: "⋈", glyph: "𐑐", proximity: Proximity::MatchK, delta_scaled: None },
    Fragment { primitive: 5, symbol: "⊤", glyph: "𐑧", proximity: Proximity::MatchK, delta_scaled: None },
    Fragment { primitive: 6, symbol: "∈", glyph: "𐑔", proximity: Proximity::Close, delta_scaled: None },
    Fragment { primitive: 7, symbol: "∋", glyph: "𐑝", proximity: Proximity::Distant, delta_scaled: Some(1000) },
    Fragment { primitive: 8, symbol: "⊙", glyph: "⊙", proximity: Proximity::MatchK, delta_scaled: None },
    Fragment { primitive: 9, symbol: "⊥", glyph: "𐑖", proximity: Proximity::Close, delta_scaled: Some(333) },
    Fragment { primitive: 10, symbol: "⊞", glyph: "𐑳", proximity: Proximity::MatchK, delta_scaled: None },
    Fragment { primitive: 11, symbol: "⊡", glyph: "𐑴", proximity: Proximity::Distant, delta_scaled: Some(333) },
    Fragment { primitive: 12, symbol: "⊢", glyph: "𐑦", proximity: Proximity::Distant, delta_scaled: Some(1000) },
    Fragment { primitive: 13, symbol: "⊣", glyph: "𐑰", proximity: Proximity::Distant, delta_scaled: Some(250) },
    Fragment { primitive: 14, symbol: "≻", glyph: "𐑽", proximity: Proximity::Close, delta_scaled: Some(333) },
    Fragment { primitive: 15, symbol: "≺", glyph: "𐑬", proximity: Proximity::MatchK, delta_scaled: None },
    Fragment { primitive: 16, symbol: "⋈", glyph: "𐑐", proximity: Proximity::MatchK, delta_scaled: None },
    Fragment { primitive: 17, symbol: "⊤", glyph: "𐑧", proximity: Proximity::Distant, delta_scaled: Some(286) },
    Fragment { primitive: 18, symbol: "∈", glyph: "𐑔", proximity: Proximity::MatchK, delta_scaled: None },
    Fragment { primitive: 19, symbol: "∋", glyph: "𐑝", proximity: Proximity::MatchK, delta_scaled: None },
    Fragment { primitive: 20, symbol: "⊙", glyph: "⊙", proximity: Proximity::MatchK, delta_scaled: None },
    Fragment { primitive: 21, symbol: "⊥", glyph: "𐑖", proximity: Proximity::Close, delta_scaled: Some(333) },
    Fragment { primitive: 22, symbol: "⊞", glyph: "𐑳", proximity: Proximity::MatchK, delta_scaled: None },
    Fragment { primitive: 23, symbol: "⊡", glyph: "𐑴", proximity: Proximity::Close, delta_scaled: Some(333) },
];
