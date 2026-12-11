#!/bin/bash
# CL566 section 3 (2026-11-23): the review commands for one positive partition, saved and called with the partition's
# name, so that none of them is typed from memory.  Own tool (the ruling: not for review); its path and digest go into
# the next status record.  Written before use; it changes no checker, threshold or input.
#
# Steps, each through run_check2.sh (output in records/, refused there if the name exists); the first nonzero rc stops:
#   0  frozen lists: REVIEW_PARTITION_PRE_RUN.sha256 (this file and the status and headroom scripts),
#      PARTITION_REVIEW_PRE_RUN.sha256, HOLD_APPROVED_CL541_PRE_RUN.sha256
#   1  fetch_partition.py 20261008 METHOD A    the one logged read-only call; never re-sent (failed or unclear = stop,
#                                               CL539: only a read-only confirmation afterwards)
#   2  check_partition_02.py 20261008 METHOD A any DIFFERENT = stop.  If 'guard: no unchecked tick since arming' is among
#                                               them: CL557 s89 rule, RAW.txt and the check output stay out of every
#                                               delivery list (counts only).  The hold line (CL541) is never run here.
#   3  make_partition_status_02.py METHOD A
#   4  gpu0_headroom_02.py METHOD A FROM TO    FROM / TO from the stage's own start and end lines in this RAW.txt
# Nothing else (watcher state, scans, digest list, memory) is done here.
#
# usage: review_partition.sh METHOD A               e.g. N1b 1 ... N2 1
#        review_partition.sh --window METHOD A      rehearsal: print FROM TO from an existing RAW.txt; sends and writes nothing
set -u -C
W=$(cd "$(dirname "$0")/.." && pwd) || exit 96
MODE=run
if [ "${1:-}" = --window ]; then MODE=window; shift; fi
[ $# = 2 ] || { echo "usage"; exit 96; }
M=$1; A=$2
case "$M:$A" in N1:[0-3]|N1b:[0-3]|N2:[01]) : ;; *) echo "usage"; exit 96;; esac
P=${M}_${A}
RAW=$W/records/review_pos_20261008_$P/RAW.txt
START_RE="^STAGE [0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2},[0-9]+\+08:00 pos_20261008_${P} start mode="
END_RE="^STAGE [0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2},[0-9]+\+08:00 pos_20261008_${P} end rc=0$"

window() {
  local n1 n2 s e
  [ -f "$RAW" ] || { WMSG="STOP: no RAW.txt for $P"; return 1; }
  n1=$(tr -d '\r' < "$RAW" | grep -c -E "$START_RE")
  n2=$(tr -d '\r' < "$RAW" | grep -c -E "$END_RE")
  if [ "$n1" != 1 ] || [ "$n2" != 1 ]; then WMSG="STOP: stage lines start $n1 end $n2 (want 1 1)"; return 1; fi
  s=$(tr -d '\r' < "$RAW" | grep -E "$START_RE" | cut -d' ' -f2)
  e=$(tr -d '\r' < "$RAW" | grep -E "$END_RE" | cut -d' ' -f2)
  FROM=$(printf '%s' "${s:0:19}" | tr -d ':-' | tr T _)
  TO=$(printf '%s' "${e:0:19}" | tr -d ':-' | tr T _)
  [[ "$FROM" =~ ^[0-9]{8}_[0-9]{6}$ && "$TO" =~ ^[0-9]{8}_[0-9]{6}$ && "$FROM" < "$TO" ]] || {
    WMSG="STOP: window not well formed: '$FROM' '$TO'"; return 1; }
  return 0
}

if [ "$MODE" = window ]; then
  window || { echo "$WMSG"; exit 13; }
  echo "window $P $FROM $TO"
  exit 0
fi

cd "$W" || exit 96
LOG=records/REVIEW_PARTITION_${P}_RUN_LOG.txt
for f in "$LOG" records/review_pos_20261008_$P records/PARTITION_REVIEW_${P}_FETCH_OUTPUT.txt \
         records/PARTITION_REVIEW_${P}_CHECK_OUTPUT.txt records/PARTITION_STATUS_${P}_MAKE_OUTPUT.txt \
         records/STATUS_W2_PARTITION_${P}.md records/GPU0_HEADROOM_${P}_OUTPUT.txt records/STATUS_W2_GPU0_HEADROOM_${P}.md; do
  [ -e "$f" ] && { echo "STOP: exists: $f (nothing run)"; exit 95; }
done
exec 5> "$LOG" || { echo "STOP: cannot create $LOG"; exit 96; }
say() { echo "$*"; echo "$*" >&5; }
say "script resume01/review_partition.sh sha256 $(sha256sum resume01/review_partition.sh | cut -c1-64)"
say "partition $P start $(date '+%F %T %z')"
if ! sha256sum -c records/REVIEW_PARTITION_PRE_RUN.sha256 records/PARTITION_REVIEW_PRE_RUN.sha256 \
     records/HOLD_APPROVED_CL541_PRE_RUN.sha256 >&5 2>&1; then
  say "STOP: a frozen file changed (lines above in $LOG); nothing sent"; exit 94
fi
say "step 0 frozen lists OK"

step() {
  local tag=$1 rc; shift
  say "step $tag start $(date '+%T')"
  bash resume01/run_check2.sh "$@"; rc=$?
  say "step $tag rc $rc $(date '+%T')"
  return $rc
}

step 1-fetch PARTITION_REVIEW_${P}_FETCH_OUTPUT.txt fetch_partition.py 20261008 "$M" "$A" || {
  say "STOP: fetch did not end rc 0; not re-sent (CL539: read-only confirmation only)"; exit 10; }
step 2-check PARTITION_REVIEW_${P}_CHECK_OUTPUT.txt check_partition_02.py 20261008 "$M" "$A" || {
  g=$(grep -c '^DIFFERENT guard: no unchecked tick since arming' records/PARTITION_REVIEW_${P}_CHECK_OUTPUT.txt)
  say "STOP: the check did not pass; DIFFERENT lines $(grep -c '^DIFFERENT ' records/PARTITION_REVIEW_${P}_CHECK_OUTPUT.txt), of them unchecked-guard $g"
  [ "$g" = 0 ] || say "s89 rule (CL557): RAW.txt and the check output out of every delivery list; counts only"
  say "the hold line (CL541) is not run here: once, by hand from its record, only before the seal starts"
  exit 11; }
step 3-status PARTITION_STATUS_${P}_MAKE_OUTPUT.txt make_partition_status_02.py "$M" "$A" || { say "STOP: status"; exit 12; }
window || { say "$WMSG"; exit 13; }
say "window $FROM $TO"
step 4-headroom GPU0_HEADROOM_${P}_OUTPUT.txt gpu0_headroom_02.py "$M" "$A" "$FROM" "$TO" || { say "STOP: headroom"; exit 14; }
say "partition $P all steps rc 0 $(date '+%F %T %z')"
exit 0
