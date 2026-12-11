#!/bin/bash
# Supersedes supp03/run_check.sh for runs from 2026-11-23 on (audit findings W15 / F01); the old file stays unchanged.
# Why, written before use: the old runner exited with cat's status, so a failed check looked successful to its caller;
# it also recorded rc 0 for a suffix it did not run.  Changes: exit with the check's own rc; refuse other suffixes and
# output names with a path; fail (97) if the script's digest changed while it ran.  Nothing compared is reduced.
#   run_check2.sh OUTPUT_NAME SCRIPT [args...]      paths relative to resume01/
set -u -C
cd "$(dirname "$0")" || exit 96
NAME=$1; SCRIPT=$2; shift 2
case "$NAME" in *[!A-Za-z0-9_.-]*|.*) echo "STOP: bad output name"; exit 96;; esac
case "$SCRIPT" in *.py|*.sh) : ;; *) echo "STOP: suffix"; exit 96;; esac
[ -f "$SCRIPT" ] || { echo "STOP: no script"; exit 96; }
OUT=../records/$NAME
[ -e "$OUT" ] && { echo "STOP: output exists: $OUT"; exit 96; }
B=$(sha256sum "$SCRIPT" | cut -c1-64)
exec 3> "$OUT" || { echo "STOP: cannot create $OUT"; exit 96; }
{
  echo "script $SCRIPT sha256 before $B"
  echo "runner run_check2.sh sha256 $(sha256sum run_check2.sh | cut -c1-64)"
  echo "start $(date '+%F %T %z')"
  echo "===== output"
  case "$SCRIPT" in
    *.py) PYTHONIOENCODING=utf-8 python -B "$SCRIPT" "$@";;
    *.sh) bash "$SCRIPT" "$@";;
  esac
  RC=$?
  echo "===== end rc $RC $(date '+%F %T %z')"
  A=$(sha256sum "$SCRIPT" | cut -c1-64)
  echo "script sha256 after $A"
} >&3 2>&1
exec 3>&-
cat "$OUT"
[ "$A" = "$B" ] || exit 97
exit "$RC"
