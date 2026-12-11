#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 4 ]]; then
  echo "usage: action_k_filter_synthetic_v2.sh ENTRY SPEC SPEC_SHA256 DEPENDENCY_PATH" >&2
  exit 64
fi
PYTHON_BIN="${PYTHON_BIN:-python3}"
ulimit -t 180
ulimit -v 4194304
export PYTHONPATH="$4"
exec timeout --signal=TERM --kill-after=5s 180s \
  "$PYTHON_BIN" -B "$1" synthetic-filter --spec "$2" --spec-sha256 "$3"


