#!/bin/bash
# CL566 section 3 (2026-11-23): the review commands for one positive partition, saved and called with the partition's
# name.  Own tool (the ruling: not for review); its path and digest go into the next status record.
# Supersedes review_partition.sh, which is kept unchanged and was never run on a real partition (only its --window mode
# in a rehearsal).  Why, written before use, from the read-only review workflow wf_30f3d899-ea9 (findings the skeptics
# upheld are marked *):
#  * a. the CL557 s89 handling looked only for a DIFFERENT guard line; a check that crashed before the guard check left
#       none and read as clean.  Now: unless the guard line is PASS exactly once and DIFFERENT zero, the guard counts as
#       not shown clean and RAW.txt and the check output stay out of every delivery (counts only).  Also on rc 0.
#  * b. nothing tied the name to the partition that has ended; a wrong name would spend another partition's one fetch.
#       Now: run mode takes only the five remaining partitions, needs the previous one's status record, and needs a saved
#       watcher reading with 'rc pos_20261008_<P> 0' and its 'end rc=0' stage line before anything is sent.
#  * c. the run log was made before step 0 and blocked any rerun after a stop that sent nothing.  Now one log per
#       attempt (time in the name); only the one-shot outputs block a run.
#  * d. sha256sum -c without --strict passes a malformed line.  Now --strict, and each list must have its expected
#       number of lines, all OK.
#  * e. the step-1 stop cited CL539 for words that are CL541's.  Now it cites CL539 item 5.
#    f. (not upheld, done anyway) the running file is hashed by its own name; ssh/run_ssh.py is pinned through
#       WATCH_W2B_PRE_RUN.sha256; how to invoke it is written below.
# No checker, threshold, input or compared item changes; there is no mode that skips step 1 or reruns it.
#
# Steps, each through run_check2.sh (output in records/, refused there if the name exists); the first nonzero rc stops:
#   0  frozen lists, --strict: REVIEW_PARTITION_02_PRE_RUN (5), PARTITION_REVIEW_PRE_RUN (9),
#      HOLD_APPROVED_CL541_PRE_RUN (1), WATCH_W2B_PRE_RUN (4)
#   1  fetch_partition.py 20261008 METHOD A    the one logged read-only call; never re-sent
#   2  check_partition_02.py 20261008 METHOD A any DIFFERENT = stop (CL557 s89 rule as in a).  The hold line (CL541) is
#                                               never run here: once, by hand from its record, only before the seal
#   3  make_partition_status_02.py METHOD A
#   4  gpu0_headroom_02.py METHOD A FROM TO    FROM / TO from the stage's own start and end lines in this RAW.txt
# Nothing else (watcher state, scans, digest list, memory) is done here.
#
# usage: review_partition_02.sh METHOD A            N1b 1 | N1b 2 | N1b 3 | N2 0 | N2 1
#        review_partition_02.sh --window METHOD A   rehearsal, any reviewed partition: print FROM TO; sends and writes nothing
# Invoke directly, never through a pipe; Bash tool timeout 600000 ms; read the script's own exit code:
#   0 done; 10-14 stop at step 1-4; 92 stage end not seen; 93 previous partition not reviewed; 94 frozen list;
#   95 an output exists; 96 usage or environment.
set -u -C
W=$(cd "$(dirname "$0")/.." && pwd) || exit 96
ME=$(basename "$0")
[ "$ME" = review_partition_02.sh ] && [ "$(basename "$(cd "$(dirname "$0")" && pwd)")" = resume01 ] || {
  echo "STOP: run as resume01/review_partition_02.sh"; exit 96; }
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

case "$P" in N1b_1) PREV=N1b_0;; N1b_2) PREV=N1b_1;; N1b_3) PREV=N1b_2;; N2_0) PREV=N1b_3;; N2_1) PREV=N2_0;;
  *) echo "usage (run mode: N1b 1-3, N2 0-1)"; exit 96;; esac
cd "$W" || exit 96
LOG=records/REVIEW_PARTITION_${P}_RUN_LOG_$(date +%Y%m%d_%H%M%S).txt
exec 5> "$LOG" || { echo "STOP: cannot create $LOG"; exit 96; }
say() { echo "$*"; echo "$*" >&5; }
say "script resume01/$ME sha256 $(sha256sum "resume01/$ME" | cut -c1-64)"
say "partition $P start $(date '+%F %T %z') log $LOG"
for f in records/review_pos_20261008_$P records/PARTITION_REVIEW_${P}_FETCH_OUTPUT.txt \
         records/PARTITION_REVIEW_${P}_CHECK_OUTPUT.txt records/PARTITION_STATUS_${P}_MAKE_OUTPUT.txt \
         records/STATUS_W2_PARTITION_${P}.md records/GPU0_HEADROOM_${P}_OUTPUT.txt records/STATUS_W2_GPU0_HEADROOM_${P}.md; do
  [ -e "$f" ] && { say "STOP: exists: $f (nothing sent)"; exit 95; }
done
for spec in REVIEW_PARTITION_02_PRE_RUN.sha256:5 PARTITION_REVIEW_PRE_RUN.sha256:9 HOLD_APPROVED_CL541_PRE_RUN.sha256:1 \
            WATCH_W2B_PRE_RUN.sha256:4; do
  f=records/${spec%:*}; want=${spec##*:}
  [ -f "$f" ] || { say "STOP: no frozen list $f (nothing sent)"; exit 94; }
  out=$(sha256sum --strict -c "$f" 2>&1); rc=$?
  printf '%s\n' "$out" >&5
  lines=$(grep -c '' "$f"); ok=$(printf '%s\n' "$out" | grep -c ': OK$')
  if [ "$rc" != 0 ] || [ "$lines" != "$want" ] || [ "$ok" != "$want" ]; then
    say "STOP: frozen list $f: rc $rc, lines $lines, OK $ok, want $want (nothing sent)"; exit 94; fi
done
say "step 0 frozen lists OK"
[ -f "records/STATUS_W2_PARTITION_${PREV}.md" ] || { say "STOP: previous partition $PREV has no status record (nothing sent)"; exit 93; }
SEEN=""
for f in records/watch_w2b/W2B_WATCH_*.txt; do
  [ -f "$f" ] || continue
  t=$(tr -d '\r' < "$f")
  if printf '%s\n' "$t" | grep -q -x "rc pos_20261008_${P} 0" \
     && printf '%s\n' "$t" | grep -q -E "^stages [0-9T:,.+-]+ pos_20261008_${P} end rc=0$"; then SEEN=$f; break; fi
done
[ -n "$SEEN" ] || { say "STOP: no saved watcher reading shows pos_20261008_$P ended rc 0 (nothing sent)"; exit 92; }
say "previous $PREV reviewed; stage end seen in $SEEN sha256 $(sha256sum "$SEEN" | cut -c1-64)"

step() {
  local tag=$1 rc; shift
  say "step $tag start $(date '+%T')"
  bash resume01/run_check2.sh "$@"; rc=$?
  say "step $tag rc $rc $(date '+%T')"
  return $rc
}
guard_counts() {
  local c=records/PARTITION_REVIEW_${P}_CHECK_OUTPUT.txt
  GP=$(grep -c '^PASS guard: no unchecked tick since arming' "$c"); GD=$(grep -c '^DIFFERENT guard: no unchecked tick since arming' "$c")
  ND=$(grep -c '^DIFFERENT ' "$c"); TB=$(grep -c '^Traceback' "$c")
  say "check output: DIFFERENT lines $ND; guard line PASS $GP DIFFERENT $GD; Traceback lines $TB"
}

step 1-fetch PARTITION_REVIEW_${P}_FETCH_OUTPUT.txt fetch_partition.py 20261008 "$M" "$A" || {
  say "STOP: fetch did not end rc 0; not re-sent; on failure only counts, digests and error types (CL539 item 5)"; exit 10; }
if ! step 2-check PARTITION_REVIEW_${P}_CHECK_OUTPUT.txt check_partition_02.py 20261008 "$M" "$A"; then
  guard_counts
  [ "$GP" = 1 ] && [ "$GD" = 0 ] || say "s89 rule (CL557): guard not shown clean; RAW.txt and the check output out of every delivery list; counts only"
  say "STOP: the check did not pass.  The hold line (CL541) is not run here: once, by hand from its record, only before the seal"
  exit 11
fi
guard_counts
if [ "$GP" != 1 ] || [ "$GD" != 0 ] || [ "$ND" != 0 ] || [ "$TB" != 0 ]; then
  say "s89 rule (CL557): guard not shown clean; RAW.txt and the check output out of every delivery list; counts only"
  say "STOP: check rc 0 but its lines are not one clean pass"; exit 11
fi
step 3-status PARTITION_STATUS_${P}_MAKE_OUTPUT.txt make_partition_status_02.py "$M" "$A" || { say "STOP: status"; exit 12; }
window || { say "$WMSG"; exit 13; }
say "window $FROM $TO"
step 4-headroom GPU0_HEADROOM_${P}_OUTPUT.txt gpu0_headroom_02.py "$M" "$A" "$FROM" "$TO" || { say "STOP: headroom"; exit 14; }
say "partition $P all steps rc 0 $(date '+%F %T %z')"
exit 0
