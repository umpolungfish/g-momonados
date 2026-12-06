#!/usr/bin/env bash
# Execute one relation without entering the boot or REPL presentation layers.
set -euo pipefail
cd "$(dirname "$0")"

if ! command -v g-momonados >/dev/null 2>&1; then
    cargo install --path . --features hosted
fi

if [ "${1:-}" = "--stdin" ]; then
  shift
  exec g-momonados --selector-relation-stdin "$@"
fi
exec g-momonados --selector-relation "$@"