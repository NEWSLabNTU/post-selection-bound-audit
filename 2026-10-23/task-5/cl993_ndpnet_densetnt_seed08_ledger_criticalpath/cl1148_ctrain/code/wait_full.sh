# CL1148 on 118: after D (card 0) and after A and B (card 1) of CL1147, the full C-train forward, one model per card, then the tables.
# Usage: bash wait_full.sh            waits and starts, once          bash wait_full.sh resume   goes on after a stop or a yield
#        bash wait_full.sh check      prints each condition and ends; starts nothing, writes nothing
# A lane starts only when: CL1147's log has the end line of that card's lane; the card holds no compute process of any account; the code
# still has the approved digests (SUMS_FULL); no YIELD file. DenseTNT goes to card 0, NDPNet to card 1. The common arrays (CPU) are made once, before
# the first lane. Space lines are in the programs: 20,000,000,000 bytes to start, 15,000,000,000 before each root. Sends no signal. Deletes nothing.
set -u
J=/home/thsxw/cl1148_ctrain
A=/home/thsxw/cl1147_118_abd
CAP=$(date -d '2026-12-14T20:00:00+08:00' +%s)   # A, B and D are expected to end about 06:30; past this the approval is asked for again
GPU0=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
GPU1=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
MODE=${1:-first}
log() { echo "$(date -Is) $*"; }
refuse() { log "NOT_STARTED $1"; echo "$(date -Is) $1" > "$J/NOT_STARTED_FULL"; exit "$2"; }
lane_over() { grep -q " LANE_END $1 rc=" "$A/job.log" || grep -q " LANE_NOT_STARTED $1 " "$A/job.log"; }
batch_refused() { [ -e "$A/NOT_STARTED" ]; }
card_free() { a=$(nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader) || return 1; ! echo "$a" | grep -q "$1"; }  # a failed query counts as busy
code_ok() { (cd "$J" && sha256sum -c --quiet SUMS_FULL) > /dev/null 2>&1; }
yielding() { [ -e "$J/YIELD" ]; }
if [ "$MODE" = check ]; then
  log "CHECK_ONLY"; for c in "lane_over gpu0" "lane_over gpu1" batch_refused "card_free $GPU0" "card_free $GPU1" code_ok yielding; do if $c; then echo "  $c: yes"; else echo "  $c: no"; fi; done
  echo "  free $(df -B1 --output=avail /mnt/renegade | tail -1 | tr -d ' '); now $(date +%s) cap $CAP"; exit 0
fi
case $MODE in
  first) [ -e "$J/STARTED_FULL" ] && refuse "this run was started before; use resume" 10 ;;
  resume) [ -e "$J/STARTED_FULL" ] || refuse "nothing to resume" 11 ;;
  *) echo "unknown mode"; exit 2 ;;
esac
log "WAIT_START $MODE pid $$"
wait_lane() {  # lane: until CL1147's lane on that card is over
  until lane_over "$1"; do
    yielding && { log "LANE $1 YIELD file present"; return 20; }
    batch_refused && { log "LANE $1 CL1147 did not start: $(cat "$A/NOT_STARTED")"; return 21; }
    [ "$(date +%s)" -ge "$CAP" ] && { log "LANE $1 wait cap reached"; return 23; }
    sleep 60
  done
}
common_once() {  # whichever lane comes first makes the arrays, the other waits for it; lock and result belong to this start
  if mkdir "$J/common_$$" 2>/dev/null; then bash "$J/code/full_job.sh" common; echo $? > "$J/common_$$/rc"; fi
  until [ -s "$J/common_$$/rc" ]; do sleep 10; done
  return "$(cat "$J/common_$$/rc")"
}
lane() {  # lane model card
  local i=0 rc
  wait_lane "$1" || return $?
  code_ok || { log "LANE $1 code differs from the approved digests"; return 25; }
  date -Is >> "$J/STARTED_FULL"
  common_once; rc=$?; [ "$rc" = 0 ] || { log "LANE $1 common arrays rc=$rc"; return "$rc"; }
  until card_free "$3"; do
    i=$((i + 1)); yielding && return 20; [ "$i" -gt 30 ] && { log "LANE $1 card busy for 30 readings"; return 27; }
    sleep 60
  done
  log "LANE_START $1 $2"; bash "$J/code/full_job.sh" lane "$2" "$3"
}
lane gpu0 densetnt "$GPU0" & p0=$!
lane gpu1 ndpnet "$GPU1" & p1=$!
wait "$p0"; r0=$?; log "LANE_END gpu0 densetnt rc=$r0"
wait "$p1"; r1=$?; log "LANE_END gpu1 ndpnet rc=$r1"
rt=not_run
if [ "$r0" = 0 ] && [ "$r1" = 0 ]; then bash "$J/code/full_job.sh" tables; rt=$?; fi
log "ALL_END densetnt rc=$r0 ndpnet rc=$r1 tables rc=$rt; nothing else is started"
