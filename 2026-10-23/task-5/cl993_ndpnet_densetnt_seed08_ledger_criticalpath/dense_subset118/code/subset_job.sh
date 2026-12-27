# CL1187 section 2 item 6, host 118: the DenseTNT reading subset at 0.1 m (arms N1 0.1, N1b 0.1, N2 0.01, N2 0.1), seeds 06, 07, 08 one after the other on both cards, 96 shards a seed, two processes a card. No labels. CANDIDATE.
# A shard's results live in memory, are checked there, go to the lab drive in one go, are read back and compared, and only then count as done (run_shard.py). Nothing but logs, specs and records on /. Deletes nothing; signals nothing.
# Usage: bash subset_job.sh       waits for its three conditions and the cards, then works       bash subset_job.sh check   prints the conditions, starts nothing
#   Conditions: (1) the zero N2 job ended well with all 36 shards; (2) gate V: every row of the three seeds bitwise equal; (3) the owner's choice of the baseline stands in J/BASELINE, one of: main118, reader133 (recorded with every shard, changes no forward).
#   May be started again after a stop: shards with a file in done/ are skipped; each start has its own session, run folders and file names.
# When the conditions hold J/WANTS_CARDS appears: a filler job of ours on the cards leaves at its next shard end. A shard starts on a card that has 4,000 MiB free, whoever else is on it; each card is judged for itself. A YIELD file: no new shard is started. A shard starts only with 30 GB free on / and 16 GB of free memory.
# Each card first runs the two trial windows through the whole path; the four digests must be those of the approved trial, or the job stops there.
set -u
J=/home/thsxw/dense_subset118_20261214; V=/home/thsxw/dense_n2zero118_20261214; Z=/home/thsxw/dense_n1zero118_20261213
P=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_subset118
PY=/home/thsxw/cl820/cl823/venv/bin/python; D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202
N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
GPU0=GPU-24d17003-cd42-7adc-fa80-2da689e6f151; GPU1=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
TABLE=7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90; LINE=30000000000; RAM=16000000; LIMIT=21600; NEED=4000
CAP=$(date -d '2026-12-20T00:00:00+08:00' +%s)
log() { echo "$(date -Is) $*"; }
free_bytes() { df -B1 --output=avail / | tail -1 | tr -d ' '; }
free_ram() { awk '/^MemAvailable/ {print $2}' /proc/meminfo; }
n2_over() { [ -e "$V/FINISHED_36" ] && awk '/ JOB_START session /{s=""} {s=s $0 "\n"} END{printf "%s", s}' "$V/job.log" | grep -q " JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0 "; }
gate_v() { local t; t=$(ls -d "$V"/sessions/*/TOTAL.json 2>/dev/null | tail -1); [ -n "$t" ] && [ "$(grep -c '"rows_not_equal": 0,' "$t")" = 3 ] && [ "$(grep -c '"bitwise_equal": 3150786,' "$t")" = 3 ] && grep -q '"exit": 0' "$t"; }
baseline() { case "$(cat "$J/BASELINE" 2>/dev/null)" in main118|reader133) return 0 ;; *) return 1 ;; esac; }
card_free() { local m; m=$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits 2>/dev/null | head -1 | tr -d " \r"); case "$m" in ""|*[!0-9]*) echo 0 ;; *) echo "$m" ;; esac; }  # MiB; a failed query counts as 0
foreign() {  # for the log: processes on the card that are not of this job
  local t p; t=$(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader) || { echo query_failed; return; }
  for p in $(echo "$t" | awk -F', ' -v g="$1" '$1 == g {print $2}'); do tr '\0' ' ' < "/proc/$p/cmdline" 2>/dev/null | grep -qF "$J/" || echo "$p"; done
}
code_ok() { (cd "$J" && sha256sum -c --quiet SUMS) > /dev/null 2>&1; }
missing() { local c o=""; for c in n2_over gate_v baseline; do $c || o="$o $c"; done; echo "$o"; }
if [ "${1:-}" = check ]; then
  log CHECK_ONLY; for c in n2_over gate_v baseline code_ok; do if $c; then echo "  $c: yes"; else echo "  $c: no"; fi; done
  echo "  others on card 0: [$(foreign $GPU0 | tr '\n' ' ')] card 1: [$(foreign $GPU1 | tr '\n' ' ')]; free / $(free_bytes) memory $(free_ram) kB; lab drive [$(grep -c " /home/thsxw/labdrive_home fuse.sshfs " /proc/self/mounts)]; done $(ls "$J/done" 2>/dev/null | grep -c _t)"; exit 0
fi
SID=$(date +%Y%m%dT%H%M%S); S="$J/sessions/$SID"; mkdir -p "$J/tmp" "$J/runs" "$J/done" "$J/records" "$J/specs" "$S"
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY="$Z/entry" N0_SOURCES="$Z/sources"
seed_vars() {
  case $1 in
    20261006) ck=$D/serial_20261006_20261007/formal_20261006/last.pt; weight=3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce ;;
    20261007) ck=$D/serial_20261006_20261007/formal_20261007/last.pt; weight=9835d5fcee321f277b0b3d1989c724b3bb51f1bb28b5fc961be7edc52178a156 ;;
    20261008) ck=$D/formal_20261008_gpu0/formal_20261008/last.pt; weight=205d819a7d18e8fcd91ff32821af4c37b4dac5b77dd66573f994086072293d0d ;;
  esac
}
halted() { [ -e "$J/YIELD" ] && { log "YIELD $1"; return 0; }; [ -e "$S/STOPPED" ] && { log "STOPPED_SEEN $1"; return 0; }; return 1; }
run() {  # tag seed card|- windows folder-on-the-lab-drive : one shard from the forwards to the lab drive
  local tag=$1 seed=$2 g=$3 w=$4 out=$5 ck weight rc dev=cuda:0; seed_vars "$seed"; [ "$g" = - ] && { g=""; dev=cpu; }
  printf '{"entry_dir": "%s", "acts_dir": "%s", "seed": %s, "checkpoint": "%s", "weight": "%s", "inputs": "%s", "windows": "%s", "device": "%s", "run": "%s", "final": "%s", "record": "%s", "entry_limit_s": %s, "table": "%s", "baseline": "%s"}\n' \
    "$J/code" "$Z/entry" "$seed" "$ck" "$weight" "$N" "$w" "$dev" "$J/runs/$tag" "$out/$tag" "$J/records/$tag.json" "$LIMIT" "$TABLE" "$(cat "$J/BASELINE" 2>/dev/null)" > "$J/specs/$tag.json"
  log "SHARD_START $tag card [$g] others [$(foreign "${g:-none}" | tr '\n' ' ')] free $(free_bytes) memory $(free_ram) load $(cut -d' ' -f1-3 /proc/loadavg)"
  env CUDA_VISIBLE_DEVICES="$g" "$PY" -B "$J/code/run_shard.py" "$J/specs/$tag.json" > "$J/runs/$tag.log" 2>&1
  rc=$?; log "SHARD_RC $tag rc=$rc $(tail -1 "$J/runs/$tag.log" | cut -c1-300)"; [ "$rc" -gt 128 ] && rc=100; return "$rc"
}
take_card() {  # card: until it has NEED MiB free; 0 free, 10 full for 12 h, 9 halted
  local i=0; until [ "$(card_free "$1")" -ge "$NEED" ]; do halted "waiting for $1" && return 9; [ $((i % 30)) = 0 ] && log "WAIT_CARD $1 free $(card_free "$1") MiB others [$(foreign "$1" | tr '\n' ' ')]"; i=$((i + 1)); [ "$i" -ge 720 ] && return 10; sleep 60; done
}
take_room() {  # shard: until / has the line and the host 16 GB of memory; 0 enough, 8 short for 12 h, 9 halted
  local i=0; until [ "$(free_bytes)" -ge "$LINE" ] && [ "$(free_ram)" -ge "$RAM" ]; do halted "no room before $1" && return 9; [ $((i % 30)) = 0 ] && log "LOW_ROOM / $(free_bytes) memory $(free_ram) before $1"; i=$((i + 1)); [ "$i" -ge 720 ] && return 8; sleep 60; done
}
seed_total() {  # seed: once, when its 96 shards are done: records complete, every file on the lab drive read again
  local rc; [ "$(ls "$J/done" | grep -c "^$1_t")" = 96 ] && [ ! -e "$J/done/total_$1" ] && mkdir "$S/claim_total_$1" 2>/dev/null || return 0
  ( env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/total_subset.py" "$J" "$J/lists" "$N/windows.jsonl" "$1" "$S/TOTAL_$1.json" > "$S/total_$1.log" 2>&1; rc=$?; log "SEED_TOTAL $1 rc=$rc $(tail -1 "$S/total_$1.log" | cut -c1-900)"; if [ "$rc" = 0 ]; then echo "$(date -Is) $S/TOTAL_$1.json" > "$J/done/total_$1"; else echo "total $1 rc=$rc" > "$S/STOPPED"; fi ) &
}
worker() {  # card number
  local g=$1 n=$2 seed k tag a f m rc
  for seed in 20261006 20261007 20261008; do for k in $(seq -w 0 95); do
    tag="${seed}_t$k"; [ -e "$J/done/$tag" ] && continue; mkdir "$S/claim_$tag" 2>/dev/null || continue
    a=0; f=0; m=0; while :; do a=$((a + 1))
      halted "before $tag" && { wait; return 9; }; take_card "$g" || { rc=$?; log "CARD $g rc=$rc before $tag"; wait; return "$rc"; }
      take_room "$tag" || { rc=$?; log "ROOM rc=$rc before $tag"; wait; return "$rc"; }
      run "${tag}_${SID}_a$a" "$seed" "$g" "$J/lists/t$k.txt" "$P/$seed"; rc=$?
      [ "$rc" = 0 ] && { echo "$(date -Is) $J/records/${tag}_${SID}_a$a.json" > "$J/done/$tag"; seed_total "$seed"; break; }
      [ "$rc" = 101 ] && [ "$m" -lt 10 ] && { m=$((m + 1)); log "OUT_OF_CARD_MEMORY $tag time $m free $(card_free "$g") MiB"; sleep 60; continue; }
      [ "$rc" = 100 ] && [ "$f" = 0 ] && { f=1; log "RETRY $tag"; continue; }
      echo "$tag rc=$rc" > "$S/STOPPED"; wait; return "$rc"
    done
  done; done
  wait; log "WORKER_END card $g worker $n no shard left"
}
lane() {  # name card
  local rc a b
  take_card "$2" || return $?
  if [ ! -e "$J/done/card_$1" ]; then run "card_$1_$SID" 20261006 "$2" "$J/lists/two.txt" "$P/start"; rc=$?; [ "$rc" = 0 ] && { "$PY" -B "$J/code/same_as_trial.py" "$J/records/card_$1_$SID.json" "$J/code/TRIAL.json" > "$S/same_$1.log" 2>&1; rc=$?; log "START_CHECK $1 rc=$rc $(tail -1 "$S/same_$1.log" | cut -c1-300)"; }; [ "$rc" = 0 ] || { echo "start check $1 rc=$rc" > "$S/STOPPED"; return "$rc"; }; date -Is > "$J/done/card_$1"; fi
  worker "$2" 1 & a=$!; worker "$2" 2 & b=$!; wait "$a"; rc=$?; wait "$b" || rc=$?; return "$rc"
}
log "JOB_START session $SID pid $$"
code_ok || { log "JOB_END code differs from the approved digests"; exit 25; }
i=0; while m=$(missing); [ -n "$m" ]; do halted conditions && { log "JOB_END rc 9 before the conditions"; exit 9; }; [ "$(date +%s)" -ge "$CAP" ] && { log "JOB_END wait cap reached, missing:$m"; exit 23; }; [ $((i % 30)) = 0 ] && log "WAIT_CONDITIONS missing:$m"; i=$((i + 1)); sleep 60; done
log "CONDITIONS_MET baseline $(cat "$J/BASELINE")"; date -Is >> "$J/WANTS_CARDS"; mkdir -p "$P" "$P/start" "$P/20261006" "$P/20261007" "$P/20261008" || { log "JOB_END the lab drive does not take folders"; exit 26; }
( lane gpu0 "$GPU0"; r=$?; log "LANE_END gpu0 rc=$r"; exit "$r" ) & p0=$!; ( lane gpu1 "$GPU1"; r=$?; log "LANE_END gpu1 rc=$r"; exit "$r" ) & p1=$!; wait "$p0"; r0=$?; wait "$p1"; r1=$?
for s in 20261006 20261007 20261008; do seed_total "$s"; done; wait
n=$(ls "$J/done" | grep -c _t); t=$(ls "$J/done" | grep -c ^total_); [ "$n" = 288 ] && [ "$t" = 3 ] && date -Is > "$J/FINISHED_288"
log "JOB_END lanes rc $r0 $r1 shards done $n of 288 seeds read again $t of 3 free $(free_bytes) $(cat "$S/STOPPED" 2>/dev/null); nothing else is started"
