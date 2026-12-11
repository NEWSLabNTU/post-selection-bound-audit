#!/bin/bash
# Discipline v2, rules 2 and 10: run one saved check script and keep its output in records/, never overwriting.
#   run_check.sh OUTPUT_NAME SCRIPT [args...]
set -u -C
cd "$(dirname "$0")" || exit 3
NAME=$1; SCRIPT=$2; shift 2
OUT=../records/$NAME
if [ -e "$OUT" ]; then echo "STOP: output exists: $OUT"; exit 3; fi
B=$(sha256sum "$SCRIPT" | cut -c1-64)
{
  echo "script $SCRIPT sha256 before $B"
  echo "runner sha256 $(sha256sum run_check.sh | cut -c1-64)"
  echo "start $(date '+%F %T %z')"
  echo "===== output"
  case "$SCRIPT" in
    *.py) PYTHONIOENCODING=utf-8 python -B "$SCRIPT" "$@";;
    *.sh) bash "$SCRIPT" "$@";;
  esac
  RC=$?
  echo "===== end rc $RC $(date '+%F %T %z')"
  echo "script sha256 after $(sha256sum "$SCRIPT" | cut -c1-64)"
} > "$OUT" 2>&1
cat "$OUT"
