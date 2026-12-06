#!/usr/bin/env bash
# run.sh — build and run the G-mOMonadOS REPL.
# Uses installed g-momonados if available, otherwise builds.
set -euo pipefail
cd "$(dirname "$0")"

PROFILE="${1:-release}"
FEATURES="${2:-}"

if ! command -v g-momonados >/dev/null 2>&1; then
    cargo install --path . --features hosted
fi
exec g-momonados
