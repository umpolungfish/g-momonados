use std::fmt;

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum V {
    N,
    T,
    F,
    B,
}

impl V {
    pub fn from_evidence(supports: bool, refutes: bool) -> V {
        match (supports, refutes) {
            (false, false) => V::N,
            (true, false) => V::T,
            (false, true) => V::F,
            (true, true) => V::B,
        }
    }

    fn bits(self) -> (bool, bool) {
        match self {
            V::N => (false, false),
            V::T => (true, false),
            V::F => (false, true),
            V::B => (true, true),
        }
    }

    pub fn join(self, other: V) -> V {
        let (s1, r1) = self.bits();
        let (s2, r2) = other.bits();
        V::from_evidence(s1 || s2, r1 || r2)
    }

    pub fn meet(self, other: V) -> V {
        let (s1, r1) = self.bits();
        let (s2, r2) = other.bits();
        V::from_evidence(s1 && s2, r1 && r2)
    }

    pub fn neg(self) -> V {
        let (s, r) = self.bits();
        V::from_evidence(r, s)
    }
}

pub fn fsplit(v: V) -> (V, V) {
    (v, v)
}

pub fn ffuse(a: V, b: V) -> V {
    a.join(b)
}

#[derive(Clone, Copy, Debug)]
pub struct Measured {
    pub comp_err: Option<f64>,
    pub leak_prob: Option<f64>,
}

#[derive(Clone, Copy, Debug)]
pub struct Thresholds {
    pub eps: f64,
    pub reject: f64,
}

fn classify_scalar(x: Option<f64>, t: Thresholds) -> V {
    debug_assert!(t.eps < t.reject, "thresholds must be disjoint");
    match x {
        None => V::N,
        Some(val) => V::from_evidence(val <= t.eps, val >= t.reject),
    }
}

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct CnotResidual {
    pub comp: V,
    pub leak: V,
}

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Tier {
    Terminal,
    UnresolvedLeak,
    Crowley,
    Contaminated,
    InconsistentGate,
    Failed,
    Unmeasured,
}

impl CnotResidual {
    pub fn tier(self) -> Tier {
        match (self.comp, self.leak) {
            (V::T, V::T) => Tier::Terminal,
            (V::T, V::N) => Tier::UnresolvedLeak,
            (V::T, V::B) => Tier::Crowley,
            (V::T, V::F) => Tier::Contaminated,
            (V::B, _) => Tier::InconsistentGate,
            (V::F, _) => Tier::Failed,
            (V::N, _) => Tier::Unmeasured,
        }
    }

    pub fn compose(self, other: CnotResidual) -> CnotResidual {
        CnotResidual {
            comp: self.comp.join(other.comp),
            leak: self.leak.join(other.leak),
        }
    }

    pub fn fuse(a: CnotResidual, b: CnotResidual) -> CnotResidual {
        a.compose(b)
    }

    pub fn split(self) -> (CnotResidual, CnotResidual) {
        (self, self)
    }

    pub fn special_closed(self) -> bool {
        let (a, b) = self.split();
        CnotResidual::fuse(a, b) == self
    }
}

pub fn arms_agree(a: CnotResidual, b: CnotResidual) -> bool {
    a == b
}

pub struct FibonacciPair {
    pub measured: Measured,
    pub thresholds: Thresholds,
}

impl FibonacciPair {
    pub fn cnot_residual(&self) -> CnotResidual {
        CnotResidual {
            comp: classify_scalar(self.measured.comp_err, self.thresholds),
            leak: classify_scalar(self.measured.leak_prob, self.thresholds),
        }
    }
}

impl fmt::Display for CnotResidual {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "(comp: {:?}, leak: {:?}) -> {:?}", self.comp, self.leak, self.tier())
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    const ALL: [V; 4] = [V::N, V::T, V::F, V::B];
    const TH: Thresholds = Thresholds { eps: 1e-6, reject: 1e-2 };

    #[test]
    fn join_is_idempotent_commutative_associative() {
        for &a in &ALL {
            assert_eq!(a.join(a), a);
            assert_eq!(a.join(V::N), a);
            for &b in &ALL {
                assert_eq!(a.join(b), b.join(a));
                for &c in &ALL {
                    assert_eq!(a.join(b).join(c), a.join(b.join(c)));
                }
            }
        }
    }

    #[test]
    fn contradiction_does_not_explode() {
        assert_eq!(V::T.join(V::F), V::B);
        assert_eq!(V::B.join(V::T), V::B);
        assert_ne!(V::B, V::T);
        assert_ne!(V::B, V::F);
    }

    #[test]
    fn negation_is_involutive() {
        for &a in &ALL {
            assert_eq!(a.neg().neg(), a);
        }
        assert_eq!(V::N.neg(), V::N);
        assert_eq!(V::B.neg(), V::B);
    }

    #[test]
    fn middle_band_is_unknown_not_both() {
        let d = FibonacciPair {
            measured: Measured { comp_err: Some(1e-8), leak_prob: Some(1e-4) },
            thresholds: TH,
        };
        let r = d.cnot_residual();
        assert_eq!(r.comp, V::T);
        assert_eq!(r.leak, V::N);
        assert_eq!(r.tier(), Tier::UnresolvedLeak);
    }

    #[test]
    fn independent_conflicting_evidence_produces_crowley() {
        let wide_branch = CnotResidual { comp: V::T, leak: V::T };
        let inf1_obstruction = CnotResidual { comp: V::T, leak: V::F };
        let fused = CnotResidual::fuse(wide_branch, inf1_obstruction);
        assert_eq!(fused.comp, V::T);
        assert_eq!(fused.leak, V::B);
        assert_eq!(fused.tier(), Tier::Crowley);
        assert!(fused.special_closed());
    }

    #[test]
    fn terminal_requires_positive_leakage_cleanliness() {
        let d = FibonacciPair {
            measured: Measured { comp_err: Some(1e-9), leak_prob: Some(1e-9) },
            thresholds: TH,
        };
        assert_eq!(d.cnot_residual().tier(), Tier::Terminal);
    }

    #[test]
    fn special_split_fuse_closure_is_exact() {
        for &comp in &ALL {
            for &leak in &ALL {
                let r = CnotResidual { comp, leak };
                assert!(r.special_closed());
            }
        }
    }
}