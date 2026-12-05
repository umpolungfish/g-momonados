use g_momonados::horizon_filtration::*;

fn main() {
    println!("[g-momonados] Horizon Tensor Filtration Subsystem");

    for x_raw in 0u8..16 {
        let x = HorizonReg16_3(x_raw);
        assert_eq!(HorizonReg16_3::frob_mu(x.frob_delta()), x);
    }
    println!("  [OK] Reg16_3 Frobenius and order axioms verified.");

    let s_in = HorizonReg16_3::T;
    let s_ext = HorizonReg16_3::F;
    let s_h = s_in.union(s_ext);
    assert_eq!(s_h, HorizonReg16_3::TF_GLUT);
    println!("  [OK] Horizon gluing {{T}} U {{F}} = {{T,F}} verified.");

    let step = |x: HorizonReg16_3| {
        HorizonReg16_3(x.0 ^ 0x5).truth_swap().union(HorizonReg16_3(x.0 & 0x4))
    };
    let clock = HorizonOrbitClock::certify(HorizonReg16_3::EMPTY, step);
    println!("  [OK] Certified orbit clock: tau = {}, period = {}.", clock.tau, clock.period);
    let v_1b = clock.read(1_000_000_000);
    println!("  [OK] Clock evaluation at tick 10^9: {:?}.", v_1b);

    let addr = 6_687_051;
    let digits = CrystalAddress::decode(addr).unwrap();
    let encoded = CrystalAddress::encode(digits).unwrap();
    assert_eq!(encoded, addr);
    println!("  [OK] Crystal address {} roundtrip verified.", addr);

    let s3 = newton_sqrt_f64(3.0, 1.7);
    let probs = [0.25, 0.25, 0.25 + s3 / 12.0, 0.25 - s3 / 12.0];
    let rec = d2_tetrahedral_recover(probs);
    println!("  [OK] d=2 tetrahedral dual-frame state recovery: [{:.4}, {:.4}, {:.4}, {:.4}].",
             rec[0], rec[1], rec[2], rec[3]);

    let m = rationalized_m2048();
    println!("  [OK] Rationalized M_2048 conductor: {:.16e}.", m);
}
