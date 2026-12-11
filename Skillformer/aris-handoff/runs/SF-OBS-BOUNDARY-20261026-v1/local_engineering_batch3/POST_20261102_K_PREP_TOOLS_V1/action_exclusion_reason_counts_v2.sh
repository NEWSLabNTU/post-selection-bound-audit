#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 3 ]]; then
  echo "usage: action_exclusion_reason_counts_v2.sh TOOL SPEC SPEC_SHA256" >&2
  exit 64
fi
PYTHON_BIN="${PYTHON_BIN:-python3}"
ulimit -t 700
ulimit -v 2097152
exec timeout --signal=TERM --kill-after=5s 700s \
  "$PYTHON_BIN" -I -B "$1" --spec "$2" --spec-sha256 "$3"


