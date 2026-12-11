#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 4 ]]; then
  echo "usage: action_batch_source_guard_synthetic_v1.sh TOOL SPEC SPEC_SHA256 SYNTHETIC_SOURCE_SHA256" >&2
  exit 64
fi
PYTHON_BIN="${PYTHON_BIN:-python3}"
ulimit -t 180
ulimit -v 2097152
exec timeout --signal=TERM --kill-after=5s 180s \
  "$PYTHON_BIN" -I -B "$1" synthetic-check --spec "$2" \
  --spec-sha256 "$3" --synthetic-expected-batch-sources-sha256 "$4"
