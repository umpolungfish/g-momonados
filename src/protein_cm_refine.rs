//! Distance-geometry / contact-constraint coordinate refinement for `g-momonados vox compile`.
//! Unresolved steric-vs-contact clashes are flagged as Reg16_3 `{T, F}` (0b0110) dialetheias.

#[derive(Clone, Copy, Debug, PartialEq)]
pub struct ContactTension {
    pub i: usize,
    pub j: usize,
    pub reg16_state: u8,
    pub distance: f64,
    pub target_max: f64,
}

pub fn refine_contacts_with_tensions(
    coords: &mut [[f64; 3]],
    contacts: &[(usize, usize, f64)],
    iters: usize,
    bond_len: f64,
    steric_min: f64,
) -> Vec<ContactTension> {
    if coords.len() >= 3 {
        for (idx, c) in coords.iter_mut().enumerate() {
            if c[1].abs() < 1e-12 && c[2].abs() < 1e-12 {
                c[1] += if idx % 2 == 0 { 1e-3 } else { -1e-3 };
                c[2] += 1e-3 * ((idx % 3) as f64 - 1.0);
            }
        }
    }
    for _ in 0..iters {
        for i in 0..coords.len().saturating_sub(1) {
            apply_pair_spring(coords, i, i + 1, bond_len, bond_len, 0.25);
        }
        for &(i, j, r_cut) in contacts {
            if i < coords.len() && j < coords.len() && i != j {
                apply_pair_spring(coords, i, j, steric_min, r_cut, 0.20);
            }
        }
    }
    let mut tensions = Vec::new();
    for &(i, j, r_cut) in contacts {
        if i >= coords.len() || j >= coords.len() || i == j {
            continue;
        }
        let d = pair_dist(coords[i], coords[j]);
        if d > r_cut + 0.25 || d < steric_min - 0.15 {
            tensions.push(ContactTension {
                i,
                j,
                reg16_state: 0x06,
                distance: d,
                target_max: r_cut,
            });
        }
    }
    tensions
}

fn pair_dist(a: [f64; 3], b: [f64; 3]) -> f64 {
    let dx = b[0] - a[0];
    let dy = b[1] - a[1];
    let dz = b[2] - a[2];
    (dx * dx + dy * dy + dz * dz).sqrt()
}

fn apply_pair_spring(
    coords: &mut [[f64; 3]],
    i: usize,
    j: usize,
    min_d: f64,
    max_d: f64,
    alpha: f64,
) {
    let d = pair_dist(coords[i], coords[j]).max(1e-9);
    let target = if d < min_d {
        min_d
    } else if d > max_d {
        max_d
    } else {
        return;
    };
    let scale = ((d - target) / d) * alpha;
    for k in 0..3 {
        let delta = scale * (coords[j][k] - coords[i][k]);
        coords[i][k] += delta;
        coords[j][k] -= delta;
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn contact_refinement_closes_long_range_contact() {
        let mut pts = [[0.0, 0.0, 0.0], [3.8, 0.5, 0.0], [7.4, 1.2, 0.4], [10.8, 0.2, 0.8]];
        let tensions = refine_contacts_with_tensions(&mut pts, &[(0, 3, 6.5)], 140, 3.8, 3.4);
        assert!(tensions.is_empty());
        assert!(pair_dist(pts[0], pts[3]) <= 6.6);
    }
}
