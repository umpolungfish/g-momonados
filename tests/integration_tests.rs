use g_momonados::crystal::{CrystalCoords, CrystalFs, CRYSTAL_SIZE};
use g_momonados::imasm::{
    analyze_banking, braid_to_imasm, canonical_program, cycle_orbit, imasm_add, imasm_divmod,
    imasm_gcd, imasm_mul, imasm_powmod, parse_word, read_tangle, repair_insert, BraidGen, ImasmVm,
    Token,
};
use g_momonados::oneshot::{doubly_nested_oneshot, nested_oneshot, oneshot_prime_winder};
use g_momonados::organism::{
    all_diaschizic_compounds, simulate_order_dependent_holonomy, AuroraBGauge, ClinkLayer,
};
use g_momonados::quantum::{ExactQ, FibQc, Mat2Fib, PrimalSheafGlue, SicAutomaton, YangMillsWeld};
use g_momonados::trilattice::{hadamard4, l_13, l_filt, BatchedReg16Engine, Belnap4, BelnapC4, Reg16_3};

#[test]
fn system_constraints_trilattice_m_and_belnap_c4() {
    // 1. Distinction & Fixed Point & Non-Commutative Re-entry
    assert_ne!(Reg16_3::VOID.inc(), Reg16_3::VOID);
    assert_ne!(Reg16_3::VOID.inc().inc(), Reg16_3::VOID);
    assert_eq!(Reg16_3::GLUT_B.inc(), Reg16_3::GLUT_B);
    assert_eq!(Reg16_3::TOTAL_A.inc(), Reg16_3::TOTAL_A);
    assert_ne!(
        Reg16_3::inc_seq(Reg16_3::T_ATOM, Reg16_3::F_ATOM),
        Reg16_3::inc_seq(Reg16_3::F_ATOM, Reg16_3::T_ATOM)
    );

    // 2. Belnap C4: (N + B i)^2 -> B
    let z = BelnapC4::new(Belnap4::T, Belnap4::F);
    let sq = z.mul(z);
    assert!(sq.re.has_truth() || sq.im.has_falsity());

    // 3. Hadamard (1,3) Lorentzian signature congruence
    let x = [5.0, 2.0, -1.0, 3.0];
    assert!((l_filt(hadamard4(x)) - l_13(x)).abs() < 1e-12);
}

#[test]
fn crystal_bijection_and_address_navigation() {
    assert_eq!(CRYSTAL_SIZE, 17_280_000);
    for &addr in &[0u32, 1, 144, 1728, 864_000, 17_279_999] {
        let coords = CrystalCoords::decode(addr).unwrap();
        assert_eq!(coords.encode(), addr);
    }
    let a = 123_456;
    let b = 654_321;
    let meet = CrystalFs::meet_addr(a, b).unwrap();
    let join = CrystalFs::join_addr(a, b).unwrap();
    let tens = CrystalFs::tensor_addr(a, b).unwrap();
    assert!(meet < CRYSTAL_SIZE && join < CRYSTAL_SIZE && tens < CRYSTAL_SIZE);
}

#[test]
fn imasm_vm_braids_and_membranes() {
    // Inverse braid compiler
    let w = [
        BraidGen::Sigma1,
        BraidGen::Sigma2,
        BraidGen::Sigma1Inv,
        BraidGen::Sigma2Inv,
        BraidGen::Sigma1,
    ];
    let tokens = braid_to_imasm(&w);
    assert_eq!(read_tangle(&tokens).unwrap(), w);

    // Canonical Frobenius loop & 4-strand FFUSE3 closure
    let ffuse3 = parse_word(canonical_program("III").unwrap()).unwrap();
    assert_eq!(analyze_banking(&ffuse3).max_depth, 4);

    // Cyclic orbit and single-token repair
    let broken = parse_word("⊢≻≺⊥⊣").unwrap();
    assert!(!analyze_banking(&broken).banked);
    let (_, _, fixed) = repair_insert(&broken).unwrap();
    assert!(analyze_banking(&fixed).banked);
    assert_eq!(cycle_orbit(&ffuse3).len(), ffuse3.len());

    // VM paradox interrupt handling & Frobenius preservation
    let mut vm = ImasmVm::new();
    vm.write_reg(2, Reg16_3::GLUT_B);
    assert_eq!(vm.paradox_interrupts.len(), 1);
    assert!(vm.paradox_interrupts[0].resolved_via_engagr);
    vm.run(&ffuse3);
    assert_eq!(vm.frobenius_violations, 0);

    // Arithmetic membranes
    let sum_tape = imasm_add(&[Token::Evalf, Token::Evalt], &[Token::Evalf]);
    assert_eq!(g_momonados::imasm::decode_lsb_imasm(&sum_tape), 2);
    assert_eq!(imasm_mul(12, 144).0, 1728);
    assert_eq!(imasm_divmod(17_280_000, 1728), Some((10_000, 0)));
    assert_eq!(imasm_gcd(2048, 12), 4);
    assert_eq!(imasm_powmod(3, 5, 13), 9);
}

#[test]
fn quantum_sheaf_ym_and_organism_closure() {
    // Exact k=3 Fibonacci braid group relation
    assert_eq!(
        FibQc::eval_braid(&[BraidGen::Sigma1, BraidGen::Sigma2, BraidGen::Sigma1]),
        FibQc::eval_braid(&[BraidGen::Sigma2, BraidGen::Sigma1, BraidGen::Sigma2])
    );
    assert_eq!(
        FibQc::eval_braid(&[BraidGen::Sigma1, BraidGen::Sigma1Inv]),
        Mat2Fib::ID
    );

    // Exact SIC-POVM residue cancellation at d=2, 4
    for d in [2, 4] {
        let sic = SicAutomaton::new(d);
        assert!(sic.verify_residue_cancellation());
        let rhs = vec![ExactQ::new(1, (d * d) as i128); d * d];
        let sol = sic.exact_gram_from_masses(&rhs).unwrap();
        assert_eq!(sol.len(), d * d);
    }

    // Primal Sheaf Glue
    assert_eq!(PrimalSheafGlue::glue(true, true), Some((true, true, true)));
    assert_eq!(PrimalSheafGlue::glue(true, false), None);
    assert_eq!(PrimalSheafGlue::frame_gain(Belnap4::B), 3);

    // Yang-Mills Feshbach & temporal weld
    let (s_fs, pos) = YangMillsWeld::feshbach_2x2(4.0, 1.5, 2.0).unwrap();
    assert!(pos && (s_fs - 2.875).abs() < 1e-12);
    assert!(YangMillsWeld::welded_gap(0.01) > YangMillsWeld::sharp_lower(0.01));

    // One-shot prime winder & Brent factorization
    assert_eq!(oneshot_prime_winder(2039).verdict, Belnap4::T);
    assert_eq!(oneshot_prime_winder(341).verdict, Belnap4::B);
    assert_eq!(nested_oneshot(221).1, Some((13, 17)));
    assert_eq!(doubly_nested_oneshot(5184).1.iter().product::<u64>(), 5184);

    // Organism CLINK, Aurora-B, and non-Abelian morphogen holonomy
    assert_eq!(ClinkLayer::Quark.up().up().up().up(), ClinkLayer::Cell);
    assert_eq!(all_diaschizic_compounds().len(), 11);
    let g = AuroraBGauge::new(0.0, 0.8, 1.0, 0.25);
    assert!((g.wilson_line(-0.5, 0.5) - 1.0).abs() < 1e-12);
    let (_, _, dw) = simulate_order_dependent_holonomy(0.05, 0.08, 0.15);
    assert!(dw > 1e-4);

    // Batched 16_3 tensor parity
    let eng = BatchedReg16Engine::new_patterned(2048);
    assert!(eng.verify_all_12_gates());
}