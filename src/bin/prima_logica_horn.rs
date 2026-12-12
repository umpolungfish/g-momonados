//! CLI for the Prima Logica Horn Toroidal Factorizer.
//! Input boundary: N alone (decimal numeral or canonical N/T/F/B word).
//! --production: invoke the production factorizer (FactorSynthesis/ResidentGlut) directly.
//! --braid-loop: invoke the Gödel toroidal braid-loop factorizer directly.

use g_momonados::{
    prima_logica_horn::{factorize, invoke_production, State},
    braid_loop_factor::{braid_loop_factor},
};
use g_momonados::godel_calculus::Nat as NatType;
use num_bigint::BigUint;
use serde_json::{json, Map, Value};
use std::str::FromStr;
use std::ops::Div;

fn biguint_to_nat(b: &BigUint) -> NatType {
    let s = b.to_string();
    NatType::from_decimal(&s).unwrap_or_else(|| {
        eprintln!("failed to convert BigUint to Nat");
        std::process::exit(2);
    })
}

fn nat_to_string(n: &NatType) -> String {
    n.decimal_string()
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let mut source: Option<String> = None;
    let mut steps = 64usize;
    let mut eta = 16u64;
    let mut bound_geometry = false;
    let mut production = false;
    let mut braid_loop = false;
    let mut i = 0;
    while i < args.len() {
        match args[i].as_str() {
            "--steps" => {
                i += 1;
                steps = args.get(i).and_then(|v| v.parse().ok())
                    .unwrap_or_else(|| fail("invalid --steps"));
            }
            "--eta" => {
                i += 1;
                eta = args.get(i).and_then(|v| v.parse().ok())
                    .unwrap_or_else(|| fail("invalid --eta"));
            }
            "--bind-geometry" => bound_geometry = true,
            "--production" => production = true,
            "--braid-loop" => braid_loop = true,
            "--out" => {
                i += 1;
            }
            arg if arg.starts_with('-') => fail("unknown option"),
            arg => source = Some(arg.to_string()),
        }
        i += 1;
    }
    let raw = source.unwrap_or_else(|| fail("expected N alone"));
    let n = BigUint::parse_bytes(raw.trim().as_bytes(), 10).unwrap_or_else(|| {
        let state = State::from_str(raw.trim()).unwrap_or_else(|_| fail("malformed N-only source"));
        let bits = state.bits();
        let word = format!("{}{}{}{}", u8::from(bits[0]), u8::from(bits[1]),
            u8::from(bits[2]), u8::from(bits[3]));
        BigUint::parse_bytes(word.as_bytes(), 2).unwrap_or_else(|| fail("malformed canonical word"))
    });
    let nat_n = biguint_to_nat(&n);
    let receipt: Value = if braid_loop {
        let factor = braid_loop_factor(&nat_n, steps)
            .unwrap_or_else(|error| fail(&error));
        match factor {
            Some(divisor) => {
                let divisor_str = nat_to_string(&divisor);
                let divisor_biguint = BigUint::parse_bytes(divisor_str.as_bytes(), 10).unwrap();
                let quotient = n.clone().div(&divisor_biguint);
                let product = &divisor_biguint * &quotient;
                let product_closed = product == n;

                let mut obj = Map::new();
                obj.insert("schema".into(), json!("prima-logica-horn-braid-loop-v1"));
                obj.insert("source".into(), json!(n.to_string()));
                obj.insert("method".into(), json!("braid-loop"));
                obj.insert("divisor".into(), json!(divisor_str));
                obj.insert("quotient".into(), json!(quotient.to_string()));
                obj.insert("product_closed".into(), json!(product_closed));
                serde_json::Value::Object(obj)
            }
            None => {
                let mut obj = Map::new();
                obj.insert("schema".into(), json!("prima-logica-horn-braid-loop-v1"));
                obj.insert("source".into(), json!(n.to_string()));
                obj.insert("method".into(), json!("braid-loop"));
                obj.insert("divisor".into(), json!(Value::Null));
                obj.insert("quotient".into(), json!(Value::Null));
                obj.insert("product_closed".into(), json!(false));
                serde_json::Value::Object(obj)
            }
        }
    } else if production {
        let prod = invoke_production(&n)
            .unwrap_or_else(|error| fail(&error));
        let mut obj = Map::new();
        obj.insert("schema".into(), json!("prima-logica-horn-production-v1"));
        obj.insert("source".into(), json!(n.to_string()));
        obj.insert("producer".into(), json!(prod.producer));
        obj.insert("divisor".into(), json!(prod.divisor.to_string()));
        obj.insert("quotient".into(), json!(prod.quotient.to_string()));
        obj.insert("product_closed".into(), json!(prod.product_closed));
        obj.insert("gamma_delta_closed".into(), json!(prod.gamma_delta_closed));
        obj.insert("sic_masses".into(), json!(prod.sic_masses.iter().map(|m| m.to_string()).collect::<Vec<_>>()));
        obj.insert("sic_reconstruction".into(), json!({
            "maximum_residual": prod.sic_reconstruction.maximum_residual.to_string(),
            "tolerance": prod.sic_reconstruction.tolerance.to_string(),
            "recovered": prod.sic_reconstruction.recovered.iter().map(|(re,im)| [re.to_string(), im.to_string()]).collect::<Vec<_>>(),
        }));
        obj.insert("sic_signed_residuals".into(), json!(prod.sic_signed_residuals.iter().map(|(re,im)| [re.to_string(), im.to_string()]).collect::<Vec<_>>()));
        obj.insert("boundary_word".into(), json!(prod.boundary_word));
        serde_json::Value::Object(obj)
    } else {
        let receipt_str = factorize(&n, steps, eta, bound_geometry)
            .unwrap_or_else(|error| fail(&error));
        serde_json::from_str(&receipt_str).unwrap_or_else(|error| fail(&format!("invalid JSON from factorize: {error}")))
    };
    println!("{receipt}");
}

fn fail(message: &str) -> ! {
    eprintln!("{message}");
    std::process::exit(2);
}