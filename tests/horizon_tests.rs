use g_momonados::horizon_filtration::*;

#[test]
fn test_horizon_tensor_filtration_axioms() {
    for x_raw in 0u8..16 {
        let x = HorizonReg16_3(x_raw);
        assert_eq!(HorizonReg16_3::frob_mu(x.frob_delta()), x);
        assert_eq!(x.truth_swap().truth_swap(), x);
        assert_eq!(x.const_swap().const_swap(), x);
        assert_eq!(x.info_swap().info_swap(), x);
    }
}

#[test]
fn test_belnap_c4_arithmetic() {
    let i_sq = BelnapC4::IMAG.mul(BelnapC4::IMAG);
    assert_eq!(i_sq, BelnapC4 { re: Four::B, im: Four::N });
    assert_eq!(Four::B.neg(), Four::B);
}

#[test]
fn test_crystal_address_bijection() {
    for &addr in &[0u32, 1, 6_687_051, 12_089_822, 17_279_999] {
        let digits = CrystalAddress::decode(addr).unwrap();
        assert_eq!(CrystalAddress::encode(digits), Some(addr));
    }
    assert_eq!(CrystalAddress::decode(17_280_000), None);
}

#[test]
fn test_modular_clock_readout() {
    let step = |x: HorizonReg16_3| {
        HorizonReg16_3(x.0 ^ 0x5).truth_swap().union(HorizonReg16_3(x.0 & 0x4))
    };
    let clock = HorizonOrbitClock::certify(HorizonReg16_3::EMPTY, step);
    assert_eq!(clock.tau, 3);
    assert_eq!(clock.period, 4);
    assert_eq!(clock.read(1_000_000_000), HorizonReg16_3::L_T);
}

#[test]
fn test_dual_frame_reconstruction_d2() {
    let s3 = newton_sqrt_f64(3.0, 1.7);
    let probs = [0.25, 0.25, 0.25 + s3 / 12.0, 0.25 - s3 / 12.0];
    let rec = d2_tetrahedral_recover(probs);
    let expected = [0.75, 0.0, 0.25, 0.25];
    for i in 0..4 {
        let diff = rec[i] - expected[i];
        assert!(diff > -1e-12 && diff < 1e-12);
    }
}
