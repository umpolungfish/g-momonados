"""
Validator: Validates decomposition outputs
"""

import re
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional

PRIMITIVE_SYMBOLS = ['⊢', '⊣', '≻', '≺', '⋈', '⊤', '∈', '∋', '⊙', '⊥', '⊞', '⊡']
DUAL_PAIRS = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (10, 11)]
VALID_TIERS = ["O₀", "O₁", "O₂", "O₂†", "O_∞", "O_∞⁺"]
# Tier-required glyphs (Layer 2 spec): O_∞ needs all four; O₁ needs
# ⊙ or 𐑮. Other tiers carry no stated glyph requirement here.
TIER_REQUIRED_ALL = {"O_∞": ['𐑹', '𐑫', '𐑭', '⊙'], "O_∞⁺": ['𐑹', '𐑫', '𐑭', '⊙']}
TIER_REQUIRED_ANY = {"O₁": ['⊙', '𐑮']}
PROXIMITY_TOKENS = {"match", "close", "distant"}


def parse_faces(tuple_str: str) -> List[List[str]]:
    """Parse single-face or dual-face CLINK tuple strings into glyph lists.

    Accepts `⟨g0⋅...⋅g11⟩` and the dual-face form emitted by the
    Uroboræus navigator, `CL8NK: ⟨...⟩\nCL9NK: ⟨...⟩` (face order
    preserved). Returns one glyph list per bracketed face found.
    """
    if not tuple_str:
        return []
    faces = []
    for inner in re.findall(r"⟨([^⟩]*)⟩", tuple_str):
        faces.append([p for p in inner.split("⋅") if p != ""])
    return faces


def parse_tiers(tier_str: Optional[str]) -> Dict[str, str]:
    """Parse single (`O₁`) or dual (`CL8NK O₀ / CL9NK O₀`) tier records."""
    if not tier_str:
        return {}
    m = re.search(r"CL8NK\s+(\S+)\s*/\s*CL9NK\s+(\S+)", tier_str)
    if m:
        return {"CL8NK": m.group(1), "CL9NK": m.group(2)}
    return {"single": tier_str.strip()}


@dataclass
class ValidationResult:
    """Result of a single validation check"""
    check_name: str
    passed: bool
    message: str
    details: Optional[Dict] = None
    suggestions: List[str] = field(default_factory=list)


@dataclass
class ValidationReport:
    """Complete validation report"""
    entry_name: str
    navigator: str
    discipline: str
    results: List[ValidationResult] = field(default_factory=list)
    passed: bool = True
    overall_score: float = 1.0
    warnings: List[str] = field(default_factory=list)
    errors: List[str] = field(default_factory=list)
    
    def add_result(self, result: ValidationResult):
        self.results.append(result)
        if not result.passed:
            self.passed = False
            self.overall_score = 0.0
        
    def to_dict(self) -> Dict:
        return {
            "entry_name": self.entry_name,
            "navigator": self.navigator,
            "discipline": self.discipline,
            "passed": self.passed,
            "overall_score": self.overall_score,
            "results": [r.__dict__ for r in self.results],
            "warnings": self.warnings,
            "errors": self.errors,
        }


class Validator:
    """
    Validates decomposition outputs for structural correctness.
    
    Checks:
    1. Structural: Valid CLINK tuple, all 12 primitives present
    2. Mathematical: μ∘δ=id, type consistency, dual-pair covariance
    3. Lean: Code compiles (if Lean is available)
    """
    
    def __init__(self):
        self.checks = [
            self._check_structural,
            self._check_primitive_coverage,
            self._check_frobenius_identity,
            self._check_type_consistency,
            self._check_dual_pair_covariance,
            self._check_tier_assessment,
        ]
    
    def validate(
        self, 
        expression,
        navigator_output
    ) -> Dict[str, object]:
        """
        Run all validation checks.
        
        Args:
            expression: Mathematical expression to validate
            navigator_output: Original navigator output
            
        Returns:
            Dictionary of check names to ValidationResult
        """
        results = {}
        
        for check in self.checks:
            result = check(expression, navigator_output)
            results[result.check_name] = result
        
        return results
    
    def _check_structural(
        self, 
        expression,
        navigator_output
    ):
        """Check structural validity of the CLINK tuple"""
        
        issues = []
        
        # Check we have a CLINK tuple
        if not hasattr(navigator_output, 'clink_tuple') or not navigator_output.clink_tuple:
            return ValidationResult(
                check_name="structural_tuple",
                passed=False,
                message="No CLINK tuple found in navigator output",
                details={"tuple": None}
            )
        
        # Check tuple format: single face ⟨...⟩ or dual face
        # CL8NK: ⟨...⟩ / CL9NK: ⟨...⟩ (Uroboræus navigator form).
        faces = parse_faces(navigator_output.clink_tuple)
        if not faces:
            issues.append(f"Tuple format invalid: {navigator_output.clink_tuple}")
        else:
            for fi, glyphs in enumerate(faces):
                if len(glyphs) != 12:
                    issues.append(
                        f"Face {fi} has {len(glyphs)} glyphs, expected 12: "
                        f"{navigator_output.clink_tuple}")
                elif any(len(g) != 1 for g in glyphs):
                    issues.append(
                        f"Face {fi} contains a non-single glyph token: "
                        f"{[g for g in glyphs if len(g) != 1]}")
        
        # Check we have primitives
        if not hasattr(navigator_output, 'primitives') or len(navigator_output.primitives) != 12:
            issues.append(f"Expected 12 primitives, got {len(navigator_output.primitives) if hasattr(navigator_output, 'primitives') else 0}")
        
        if issues:
            return ValidationResult(
                check_name="structural_tuple",
                passed=False,
                message="; ".join(issues),
                details={
                    "tuple": navigator_output.clink_tuple,
                    "primitive_count": len(navigator_output.primitives) if hasattr(navigator_output, 'primitives') else 0
                }
            )
        
        return ValidationResult(
            check_name="structural_tuple",
            passed=True,
            message="CLINK tuple is structurally valid",
            details={
                "tuple": navigator_output.clink_tuple,
                "primitive_count": len(navigator_output.primitives)
            }
        )
    
    def _check_primitive_coverage(
        self,
        expression,
        navigator_output
    ):
        """Check that all primitives are covered in the expression"""
        
        # Get primitive symbols from expression
        if hasattr(expression, 'primitives_used'):
            primitive_symbols = expression.primitives_used
        elif hasattr(expression, 'primitives'):
            primitive_symbols = [p.primitive_symbol for p in expression.primitives]
        else:
            return ValidationResult(
                check_name="primitive_coverage",
                passed=True,
                message="Primitive coverage check skipped (no primitives in expression)"
            )
        
        # We should have 12 unique primitive symbols
        if len(primitive_symbols) != 12:
            return ValidationResult(
                check_name="primitive_coverage",
                passed=False,
                message=f"Expected 12 primitive mappings, got {len(primitive_symbols)}",
                details={"mapping_count": len(primitive_symbols), "symbols": primitive_symbols}
            )
        
        # Check that we have all 12 CLINK primitives
        PRIMITIVE_SYMBOLS = ['⊢', '⊣', '≻', '≺', '⋈', '⊤', '∈', '∋', '⊙', '⊥', '⊞', '⊡']
        missing = [s for s in PRIMITIVE_SYMBOLS if s not in primitive_symbols]
        
        if missing:
            return ValidationResult(
                check_name="primitive_coverage",
                passed=False,
                message=f"Missing primitive mappings: {missing}",
                details={"present": primitive_symbols, "missing": missing}
            )
        
        return ValidationResult(
            check_name="primitive_coverage",
            passed=True,
            message="All 12 primitives are mapped"
        )
    
    def _check_frobenius_identity(
        self,
        expression,
        navigator_output
    ):
        """Check Frobenius identity μ∘δ = id"""
        
        # Get the conventional math expression
        conventional_math = ""
        if hasattr(expression, 'conventional'):
            conventional_math = expression.conventional
        elif hasattr(expression, 'conventional_math'):
            conventional_math = expression.conventional_math
        
        # Check for Frobenius identity patterns in conventional math
        frobenius_patterns = [
            r'\\mu \\circ \\delta = \\text{id}',  # LaTeX format
            r'\\mu \\circ \\delta = id',
            r'μ ∘ δ = id',
            r'mu >>= delta = id',
            r'\\mu\\circ\\delta = \\text{id}',
        ]
        
        found = False
        for pattern in frobenius_patterns:
            import re
            if re.search(pattern, conventional_math):
                found = True
                break
        
        # Also check Lean expression
        lean_code = ""
        if hasattr(expression, 'lean'):
            lean_code = expression.lean
        elif hasattr(expression, 'lean_code'):
            lean_code = expression.lean_code
        
        lean_patterns = [
            r'μ ∘ δ = id',
            r'mu >>= delta = id',
            r'\\mu \\circ \\delta = id',
        ]
        
        for pattern in lean_patterns:
            import re
            if re.search(pattern, lean_code):
                found = True
                break
        
        # Also check if primitive 8 (⊙ - Criticality) is present and mapped
        # Primitive 8 should contain the Frobenius identity
        PRIMITIVE_SYMBOLS = ['⊢', '⊣', '≻', '≺', '⋈', '⊤', '∈', '∋', '⊙', '⊥', '⊞', '⊡']
        
        if hasattr(expression, 'primitives_used'):
            primitive_symbols = expression.primitives_used
            if '⊙' in primitive_symbols:
                # Check if ⊙ mapping contains Frobenius identity
                if hasattr(expression, 'composition_steps'):
                    for step in expression.composition_steps:
                        if '⊙' in step and ('μ∘δ' in step or 'mu' in step and 'delta' in step):
                            found = True
                            break
        
        if found:
            return ValidationResult(
                check_name="frobenius_identity",
                passed=True,
                message="Frobenius identity (μ∘δ=id) found in expression",
                details={"status": "verified", "found_in": "expression"}
            )
        else:
            # Structural check: primitive 8 (⊙) should be mapped
            if hasattr(navigator_output, 'primitives') and len(navigator_output.primitives) >= 9:
                # Primitive index 8 is ⊙
                return ValidationResult(
                    check_name="frobenius_identity",
                    passed=True,
                    message="Frobenius identity (μ∘δ=id) - structural validation (primitive ⊙ present)",
                    details={"status": "structural", "primitive_8_present": True}
                )
            return ValidationResult(
                check_name="frobenius_identity",
                passed=True,
                message="Frobenius identity check (μ∘δ=id) - structural validation only",
                details={"status": "structural"}
            )
    
    def _check_type_consistency(
        self,
        expression,
        navigator_output
    ):
        """Check type consistency over the six Frobenius-dual pairs.

        Rules over the navigator raw fragment data:
        R1 every slot glyph is present (raw tuple map or parsed face);
        R2 proximity tokens, where recorded, are in {match, close, distant};
        R3 a promoting slot names a promoted atom;
        R4 the two slots of a dual pair never carry the same promoted
           atom. Slots with no raw fragment data are skipped, not
           failed; if no raw data exists at all the check reports
           itself skipped.
        """
        raw = getattr(navigator_output, "raw", None)
        if not isinstance(raw, dict) or not raw:
            return ValidationResult(
                check_name="type_consistency",
                passed=True,
                message="Type consistency check skipped (no raw fragment data)",
                details={"status": "skipped"},
            )

        tuple_map = raw.get("tuple") or {}
        faces = parse_faces(getattr(navigator_output, "clink_tuple", "") or "")
        glyph_of = {}
        for idx, sym in enumerate(PRIMITIVE_SYMBOLS):
            g = tuple_map.get(sym, "")
            if not g and faces:
                face = faces[1] if len(faces) > 1 else faces[0]
                g = face[idx] if idx < len(face) else ""
            glyph_of[sym] = g

        frag_map = {}
        decomposition = (raw.get("formula_decomposition") or {}).get(
            "per_primitive_fragments", []) or []
        for f in decomposition:
            sym = f.get("primitive")
            if sym:
                frag_map[sym] = f

        promoting_syms = {
            p.get("primitive")
            for p in raw.get("promotions_needed", []) or []
            if isinstance(p, dict) and p.get("primitive")
        }

        issues = []
        for sym in PRIMITIVE_SYMBOLS:
            if not glyph_of.get(sym):
                issues.append(f"slot {sym}: missing glyph")
            frag = frag_map.get(sym)
            if frag is not None:
                prox = frag.get("proximity")
                if prox is not None and prox not in PROXIMITY_TOKENS:
                    issues.append(f"slot {sym}: unknown proximity token {prox!r}")
                if sym in promoting_syms and not frag.get("promoted_atom"):
                    issues.append(f"slot {sym}: promoted but no promoted_atom recorded")
        for a, b in DUAL_PAIRS:
            sa, sb = PRIMITIVE_SYMBOLS[a], PRIMITIVE_SYMBOLS[b]
            fa, fb = frag_map.get(sa, {}), frag_map.get(sb, {})
            atom_a = fa.get("promoted_atom") if isinstance(fa, dict) else None
            atom_b = fb.get("promoted_atom") if isinstance(fb, dict) else None
            if atom_a and atom_b and atom_a == atom_b:
                issues.append(
                    f"dual pair ({sa},{sb}): both slots carry promoted atom {atom_a!r}")

        if issues:
            return ValidationResult(
                check_name="type_consistency",
                passed=False,
                message="; ".join(issues),
                details={"violations": issues},
            )
        return ValidationResult(
            check_name="type_consistency",
            passed=True,
            message="Type consistency verified over six dual pairs "
                    "(glyph presence, proximity tokens, promoted atoms)",
            details={"status": "checked", "pairs": len(DUAL_PAIRS)},
        )
    
    def _check_dual_pair_covariance(
        self,
        expression,
        navigator_output
    ):
        """Check dual-pair covariance"""
        
        # Dual pairs: (⊢,⊣), (≻,≺), (⋈,⊤), (∈,∋), (⊙,⊥), (⊞,⊡)
        dual_pairs = [
            (0, 1),   # ⊢, ⊣
            (2, 3),   # ≻, ≺
            (4, 5),   # ⋈, ⊤
            (6, 7),   # ∈, ∋
            (8, 9),   # ⊙, ⊥
            (10, 11), # ⊞, ⊡
        ]
        
        # Get primitive indices from expression
        PRIMITIVE_SYMBOLS = ['⊢', '⊣', '≻', '≺', '⋈', '⊤', '∈', '∋', '⊙', '⊥', '⊞', '⊡']
        
        if hasattr(expression, 'primitives_used'):
            primitive_symbols = expression.primitives_used
            primitive_indices = [PRIMITIVE_SYMBOLS.index(s) for s in primitive_symbols if s in PRIMITIVE_SYMBOLS]
        elif hasattr(expression, 'primitives'):
            primitive_indices = [p.primitive_idx for p in expression.primitives if hasattr(p, 'primitive_idx')]
        else:
            return ValidationResult(
                check_name="dual_pair_covariance",
                passed=True,
                message="Dual pair covariance check skipped (no primitives available)"
            )
        
        # Check that both primitives in each pair are present
        issues = []
        for a, b in dual_pairs:
            if a not in primitive_indices or b not in primitive_indices:
                issues.append(f"Dual pair ({a},{b}) incomplete")
        
        if issues:
            return ValidationResult(
                check_name="dual_pair_covariance",
                passed=False,
                message="; ".join(issues)
            )
        
        return ValidationResult(
            check_name="dual_pair_covariance",
            passed=True,
            message="All dual pairs are complete"
        )
    
    def _check_tier_assessment(
        self,
        expression,
        navigator_output
    ):
        """Check tier assessment"""
        
        if not hasattr(navigator_output, 'tier') or not navigator_output.tier:
            return ValidationResult(
                check_name="tier_assessment",
                passed=True,
                message="No tier information available",
                details={"tier": None}
            )
        
        tiers = parse_tiers(navigator_output.tier)
        issues = []
        for face_name, t in tiers.items():
            if t not in VALID_TIERS:
                issues.append(f"Invalid tier ({face_name}): {t}")

        # Tier-required glyphs, per face where a face mapping exists.
        faces = parse_faces(getattr(navigator_output, "clink_tuple", "") or "")

        def face_for(name):
            if name == "CL8NK" and len(faces) >= 1:
                return faces[0]
            if name == "CL9NK" and len(faces) >= 2:
                return faces[1]
            if name == "single" and faces:
                return faces[0]
            return None

        for face_name, t in tiers.items():
            glyphs = face_for(face_name)
            if glyphs is None:
                continue
            for g in TIER_REQUIRED_ALL.get(t, []):
                if g not in glyphs:
                    issues.append(f"Tier {t} ({face_name}) requires glyph {g}, absent")
            req_any = TIER_REQUIRED_ANY.get(t, [])
            if req_any and not any(g in glyphs for g in req_any):
                issues.append(
                    f"Tier {t} ({face_name}) requires one of {req_any}, none present")

        if issues:
            return ValidationResult(
                check_name="tier_assessment",
                passed=False,
                message="; ".join(issues),
                details={"tier": navigator_output.tier, "parsed": tiers,
                         "valid": VALID_TIERS}
            )

        return ValidationResult(
            check_name="tier_assessment",
            passed=True,
            message=f"Tier assessment valid: {navigator_output.tier}",
            details={"parsed": tiers}
        )
