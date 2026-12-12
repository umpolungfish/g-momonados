#!/usr/bin/env python3
"""Parity tests comparing Python and Rust braid-loop factorization outputs."""

import subprocess
import sys
import json

def run_rust_factor(n_str, max_steps=100):
    """Run Rust braid_loop_factor on a number."""
    cmd = [
        "cargo", "run", "--bin", "prima_logica_horn",
        "--", n_str,
        "--steps", str(max_steps)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd="/home/mrnob0dy666/imsgct/G-mOMonadOS")
    if result.returncode != 0:
        print(f"Rust command failed: {result.stderr}")
        return None
    
    output = result.stdout
    lines = output.strip().split('\n')
    first_line = lines[0] if lines else ""
    try:
        receipt = json.loads(first_line)
        # Get factor from the receipt
        factors = receipt.get("factors", {})
        divisor = factors.get("p") or factors.get("divisor")
        if divisor:
            return int(divisor)
    except json.JSONDecodeError:
        pass
    
    print(f"Could not parse factor from Rust output:\n{output[:500]}...")
    return None

def run_python_factor(n_str):
    """Run Python prima_logica_horn.py on a number."""
    cmd = [
        "python3", "prima_logica_horn.py",
        n_str,
        "--steps", str(100)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd="/home/mrnob0dy666/imsgct/G-mOMonadOS/python")
    if result.returncode != 0:
        print(f"Python command failed: {result.stderr}")
        return None
    
    output = result.stdout
    lines = output.strip().split('\n')
    first_line = lines[0] if lines else ""
    try:
        receipt = json.loads(first_line)
        # Get factor from the receipt
        factors = receipt.get("factors", [])
        if factors:
            divisor = factors[0].get("p")
            if divisor:
                return int(divisor)
        # Also check top-level
        divisor = receipt.get("divisor")
        if divisor:
            return int(divisor)
    except json.JSONDecodeError:
        pass
    
    print(f"Could not parse factor from Python output:\n{output[:500]}...")
    return None

def test_91_bit():
    """Test 91-bit factorization parity."""
    print("Testing 91-bit factorization parity...")
    n_91 = "91"
    
    rust_factor = run_rust_factor(n_91, max_steps=100)
    python_factor = run_python_factor(n_91)
    
    print(f"91-bit test:")
    print(f"  Rust factor: {rust_factor}")
    print(f"  Python factor: {python_factor}")
    
    if rust_factor == python_factor:
        print("  ✓ PASS: Factors match")
        return True
    else:
        print("  ✗ FAIL: Factors differ")
        return False

def test_200_bit():
    """Test 200-bit factorization parity."""
    print("\nTesting 200-bit factorization parity...")
    n_200 = "816743743276918310793582313731744187826574877410944511486589"
    
    rust_factor = run_rust_factor(n_200, max_steps=1000)
    python_factor = run_python_factor(n_200)
    
    print(f"200-bit test:")
    print(f"  Rust factor: {rust_factor}")
    print(f"  Python factor: {python_factor}")
    
    if rust_factor == python_factor:
        print("  ✓ PASS: Factors match")
        return True
    else:
        print("  ✗ FAIL: Factors differ")
        return False

def main():
    """Run all parity tests."""
    print("Running parity tests between Python and Rust braid-loop factorization...")
    
    results = []
    results.append(test_91_bit())
    results.append(test_200_bit())
    
    if all(results):
        print("\n✓ All parity tests PASSED")
        sys.exit(0)
    else:
        print("\n✗ Some parity tests FAILED")
        sys.exit(1)

if __name__ == "__main__":
    main()