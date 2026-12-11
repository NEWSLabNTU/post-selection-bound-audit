#!/bin/bash
# Discipline v2 rules 2 and 10 (modelled on cl308 wave2/supp03/run_check.sh): run one saved check script, keep its output
# in s10/records/, never overwriting.
#   run_check.sh OUTPUT_NAME SCRIPT [args...]
set -u -C
cd "$(dirname "$0")" || exit 3
NAME=$1; SCRIPT=$2; shift 2
OUT=../records/$NAME
mkdir -p ../records
if [ -e "$OUT" ]; then echo "STOP: output exists: $OUT"; exit 3; fi
B=$(sha256sum "$SCRIPT" | cut -c1-64)
RC=0
{
  echo "script $SCRIPT sha256 before $B"
  echo "runner sha256 $(sha256sum run_check.sh | cut -c1-64)"
  echo "args $*"
  echo "start $(date '+%F %T %z')"
  echo "===== output"
  case "$SCRIPT" in
    *.py) PYTHONIOENCODING=utf-8 python -B "$SCRIPT" "$@"; RC=$?;;
    *.sh) bash "$SCRIPT" "$@"; RC=$?;;
    *) echo "unknown script type"; RC=9;;
  esac
  echo "===== end rc $RC $(date '+%F %T %z')"
  echo "script sha256 after $(sha256sum "$SCRIPT" | cut -c1-64)"
} > "$OUT" 2>&1
cat "$OUT"
exit $RC
