#!/usr/bin/env bash
# run_cmds.sh — feed REPL commands to the G-mOMonadOS binary, non-interactive.
#
# Usage: ./run_cmds.sh "sic d16" "weight ⊢∈⊤⊡⊣" ...
#
# Wrapped big integers inside one argv are rejoined by
# join_digit_continuations.awk — same hold rule as run_quit.sh and the REPL.
# Each argv is joined alone so holds never cross commands.
set -euo pipefail
cd "$(dirname "$0")"

PROFILE="${PROFILE:-release}"
# Use installed g-momonados
if ! command -v g-momonados >/dev/null 2>&1; then
    cargo install --path . --features hosted
fi
BIN="g-momonados"
JOIN_AWK="$(dirname "$0")/join_digit_continuations.awk"

{
  for c in "$@"; do
    printf '%s\n' "$c" | awk -f "$JOIN_AWK"
  done
  printf 'quit\n'
} | "$BIN"
