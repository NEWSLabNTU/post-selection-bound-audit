#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 3 ]]; then
  echo "usage: action_missing_ego_pose_count_v1.sh TOOL SPEC SPEC_SHA256" >&2
  exit 64
fi
PYTHON_BIN="${PYTHON_BIN:-python3}"
ulimit -t 3700
ulimit -v 4194304
exec timeout --signal=TERM --kill-after=5s 3700s \
  "$PYTHON_BIN" -I -B "$1" --spec "$2" --spec-sha256 "$3"
