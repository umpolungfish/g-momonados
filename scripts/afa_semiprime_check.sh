#!/usr/bin/env bash
# Verify the AFA hyperset / semiprime module with the real lakefile flags.
# The build vehicle is p4rakernel/p4ramill (same convention as
# scripts/abc_json_to_lean_certificate.py); this script always re-checks
# the canonical module there, never a binary.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VEHICLE="$ROOT/../p4rakernel/p4ramill"
exec lake env lean -DrelaxedAutoImplicit=false -DmaxSynthPendingDepth=3 \
  "$VEHICLE/Imscribing/Millennium/AczelAFASemiprime.lean"
