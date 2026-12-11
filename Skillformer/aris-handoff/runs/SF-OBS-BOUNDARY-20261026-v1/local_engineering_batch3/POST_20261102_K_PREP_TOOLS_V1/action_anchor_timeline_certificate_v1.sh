#!/usr/bin/env bash
set -euo pipefail
if [[ $# -ne 4 ]]; then
  echo "usage: action_anchor_timeline_certificate_v1.sh TOOL SPEC SPEC_SHA256 DEPENDENCY_PATH" >&2
  exit 64
fi
PYTHON_BIN="${PYTHON_BIN:-python3}"
MAX_SECONDS="$("$PYTHON_BIN" -I -B -c '
import hashlib,json,sys
from pathlib import Path
p=Path(sys.argv[1])
if not p.is_absolute() or not p.is_file() or p.is_symlink() or p.stat().st_size > (1 << 20):
    raise SystemExit(65)
d=p.read_bytes()
if hashlib.sha256(d).hexdigest() != sys.argv[2]:
    raise SystemExit(65)
v=json.loads(d)["limits"]["max_seconds"]
if type(v) is not int or not 1 <= v <= 600:
    raise SystemExit(65)
print(v)
' "$2" "$3")"
ulimit -t 700
ulimit -v 2097152
export PYTHONPATH="$4"
exec timeout --signal=TERM --kill-after=5s "${MAX_SECONDS}s" \
  "$PYTHON_BIN" -B "$1" --spec "$2" --spec-sha256 "$3"
