# CL1147 on 118: wait for the end of the zero-amplitude job, then start A then B on GPU1 and D on GPU0 (job.sh), once.
# Usage: bash waiter.sh          waits and starts (in its own tmux session cl1147_abd, started by arm118_abd_01.sh)
#        bash waiter.sh check    prints each condition once and ends; starts nothing and writes nothing
# Starts only when all of these hold:
#   1 the zero job wrote its own end marker DONE (its script writes it only when 36 of 36 shards passed), and done/ holds 36 shards
#   2 no process of this account names the zero job's folder any more
#   3 / has at least LINE bytes free = the zero job's own stop line (30,000,000,000) + what this batch writes (2,000,000,000)
#   4 the CPU dry run passes
#   5 per lane: the lane's card holds no compute process (of this or any other account)
# Anything else: nothing is started, the reason goes to the log and to NOT_STARTED. Sends no signal to any process. Deletes
# nothing. Writes only under J.
set -u
J=/home/thsxw/cl1147_118_abd
Z=/home/thsxw/dense_n1zero118_20261213
LINE=32000000000
CAP=$(date -d '2026-12-14T12:00:00+08:00' +%s)   # zero job expected to end 04:20-05:15; past noon the approval is asked for again
GPU0=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
GPU1=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
PY=/home/thsxw/cl820/cl823/venv/bin/python
log() { echo "$(date -Is) $*"; }
refuse() { log "NOT_STARTED $1"; echo "$(date -Is) $1" > "$J/NOT_STARTED"; exit "$2"; }
done36() { [ -e "$Z/DONE" ] && [ "$(ls "$Z/done" | grep -c '_s[0-9][0-9]$')" = 36 ]; }
ended() { e=$(ls -d "$Z"/sessions/*/ | tail -1); [ -e "${e}ENDED" ]; }
zero_procs() { pgrep -u "$(id -u)" -af "$Z"; }
free_bytes() { df -B1 --output=avail / | tail -1 | tr -d ' '; }
space_ok() { f=$(free_bytes); case $f in ''|*[!0-9]*) return 1 ;; esac; [ "$f" -ge "$LINE" ]; }
card_free() { a=$(nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader) || return 1; ! echo "$a" | grep -q "$1"; }
state() { for c in done36 ended space_ok "card_free $GPU0" "card_free $GPU1"; do if $c; then echo "  $c: yes"; else echo "  $c: no"; fi; done
          echo "  zero job processes: $(zero_procs | wc -l); free $(free_bytes); line $LINE; now $(date +%s) cap $CAP"; }
if [ "${1:-}" = check ]; then
  log "CHECK_ONLY"; state
  if done36 && [ "$(zero_procs | wc -l)" = 0 ] && space_ok; then echo "WOULD_GO_ON to the dry run"; else echo "WOULD_NOT_START"; fi
  exit 0
fi
[ -e "$J/STARTED" ] && refuse "this batch was started before" 10
log "WAIT_START pid $$"; state
gone=0
until done36; do
  [ -e "$J/YIELD" ] && refuse "YIELD file present" 20
  if ended; then done36 || refuse "the zero job ended without its DONE marker: $(grep JOB_END "$Z/job.log" | tail -1)" 21; break; fi
  if [ "$(zero_procs | wc -l)" = 0 ]; then gone=$((gone + 1)); else gone=0; fi
  [ "$gone" -ge 5 ] && { done36 || refuse "no process of the zero job for 5 readings and no DONE marker" 22; break; }
  [ "$(date +%s)" -ge "$CAP" ] && refuse "wait cap reached" 23
  sleep 60
done
log "ZERO_JOB_DONE $(cat "$Z/DONE") $(grep JOB_END "$Z/job.log" | tail -1)"
i=0   # the zero job writes DONE two lines before it exits; 30 readings leave room for one of my own read-only scripts (limit 900 s)
while [ "$(zero_procs | wc -l)" != 0 ]; do
  i=$((i + 1)); [ "$i" -gt 30 ] && refuse "processes of the zero job still present after 30 readings: $(zero_procs | cut -c1-120 | tr '\n' ';')" 24
  sleep 60
done
space_ok || refuse "free space $(free_bytes) below $LINE" 25
[ -e "$J/YIELD" ] && refuse "YIELD file present" 20
log "DRYRUN_START"; T="$J/tmp_dry"; mkdir -p "$J/tmp_dry"
env TMPDIR="$T" XDG_CACHE_HOME="$T" XDG_CONFIG_HOME="$T" MPLCONFIGDIR="$T" TORCH_HOME="$T" CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 "$PY" -B "$J/code/run_audited.py" - "$J/code/dryrun_abd.py"; rc=$?
[ "$rc" = 0 ] && { env TMPDIR="$T" XDG_CACHE_HOME="$T" XDG_CONFIG_HOME="$T" MPLCONFIGDIR="$T" TORCH_HOME="$T" CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 "$PY" -B "$J/code/run_audited.py" - "$J/code/dryrun_dense.py"; rc=$?; }
log "DRYRUN_EXIT $rc"; [ "$rc" = 0 ] || refuse "dry run exit $rc" 26
date -Is > "$J/STARTED"
lane() {  # name gpu : waits at most 30 readings for the card, then runs the lane
  local i lrc
  i=0
  until card_free "$2"; do
    i=$((i + 1)); [ "$i" -gt 30 ] && { log "LANE_NOT_STARTED $1 card busy: $(nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name --format=csv,noheader | grep "$2" | tr '\n' ';')"; echo "card busy" > "$J/NOT_STARTED_$1"; return 27; }
    sleep 60
  done
  log "LANE_START $1 $2"; bash "$J/code/job.sh" "$1" "$2"; lrc=$?; log "LANE_END $1 rc=$lrc"; return "$lrc"
}
lane gpu1 "$GPU1" & p1=$!
lane gpu0 "$GPU0" & p0=$!
wait "$p1"; r1=$?; wait "$p0"; r0=$?
"$PY" -B "$J/code/summary.py" "$J" > "$J/SUMMARY.txt" 2>&1; rs=$?
cat "$J/SUMMARY.txt"
log "ALL_END lanes gpu1 rc=$r1 gpu0 rc=$r0 summary rc=$rs; nothing else is started"
