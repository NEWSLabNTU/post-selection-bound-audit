# CL1187 section 3, host 118: the NDPNet zero-amplitude arm N1 of seed 07, 48 shards, so that the two cards are not idle between the zero N2 job and the 0.1 m subset. No labels, amplitude 0. CANDIDATE.
# A shard's results live in memory, are checked there, go to the lab drive, are read back and compared, and only then count as done (run_ndp.py). Nothing but logs, specs, records and per-row differences on /. Deletes nothing; signals nothing.
# Usage: bash ndp_job.sh       waits for the end of the zero N2 job, then works       bash ndp_job.sh check   prints the conditions, starts nothing
#   Gives way by itself: while the subset job wants the cards (its file WANTS_CARDS stands and its last session has not ended) no new shard is started; what runs is finished; afterwards it goes on.
#   A YIELD file: no new shard, the job ends with 9. May be started again: shards with a file in done/ are skipped; each start has its own session, run folders and file names.
# PROCS holds the number of processes per card: one number for both, or two numbers, card 0 and card 1. A shard starts on a card that has 4,000 MiB free, with 30 GB free on / and 16 GB of free memory. Each card first runs two windows through the whole path and goes on only without a reading over the limits of gate R.
set -u
J=/home/thsxw/ndp_n1zero118_20261214; V=/home/thsxw/dense_n2zero118_20261214; B=/home/thsxw/dense_subset118_20261214; H=/home/thsxw/ndp_hours118_20261211
P=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_ndp_n1zero118
PY=/home/thsxw/cl820/cl823/venv/bin/python; R=/home/thsxw/ndpnet_womd_prep_20261202; OWN=/home/thsxw/cl1147_118_abd/runs
N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
GPU0=GPU-24d17003-cd42-7adc-fa80-2da689e6f151; GPU1=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
TABLE=7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90; LINE=30000000000; RAM=16000000; LIMIT=21600; NEED=4000; SEEDS=20261007
CAP=$(date -d '2026-12-20T00:00:00+08:00' +%s)
log() { echo "$(date -Is) $*"; }
free_bytes() { df -B1 --output=avail / | tail -1 | tr -d ' '; }
free_ram() { awk '/^MemAvailable/ {print $2}' /proc/meminfo; }
last_session() { awk '/ JOB_START session /{s=""} {s=s $0 "\n"} END{printf "%s", s}' "$1" 2>/dev/null; }
n2_over() { [ -e "$V/FINISHED_36" ] && last_session "$V/job.log" | grep -q " JOB_END lanes rc 0 0 shards done 36 of 36 total rc=0 "; }
wanted() { [ -e "$B/WANTS_CARDS" ] && ! last_session "$B/job.log" | grep -q " JOB_END "; }  # the subset job is at work, or about to be
procs() {  # card 0 or 1
  local a="" b="" r=""; [ -e "$J/PROCS" ] || return 1; read -r a b r < "$J/PROCS"; b=${b:-$a}; case "$a/$b/$r" in [123]/[123]/) if [ "${1:-0}" = 1 ]; then echo "$b"; else echo "$a"; fi ;; *) return 1 ;; esac
}
card_free() { local m; m=$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits 2>/dev/null | head -1 | tr -d " \r"); case "$m" in ""|*[!0-9]*) echo 0 ;; *) echo "$m" ;; esac; }  # MiB; a failed query counts as 0
foreign() {  # for the log: processes on the card that are not of this job
  local t p; t=$(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader) || { echo query_failed; return; }
  for p in $(echo "$t" | awk -F', ' -v g="$1" '$1 == g {print $2}'); do tr '\0' ' ' < "/proc/$p/cmdline" 2>/dev/null | grep -qF "$J/" || echo "$p"; done
}
code_ok() { (cd "$J" && sha256sum -c --quiet SUMS) > /dev/null 2>&1; }
if [ "${1:-}" = check ]; then
  log CHECK_ONLY; for c in n2_over wanted code_ok procs; do if $c > /dev/null; then echo "  $c: yes"; else echo "  $c: no"; fi; done
  echo "  others on card 0: [$(foreign $GPU0 | tr '\n' ' ')] card 1: [$(foreign $GPU1 | tr '\n' ' ')]; free / $(free_bytes) memory $(free_ram) kB; lab drive [$(grep -c " /home/thsxw/labdrive_home fuse.sshfs " /proc/self/mounts)]; done $(ls "$J/done" 2>/dev/null | grep -c _s)"; exit 0
fi
SID=$(date +%Y%m%dT%H%M%S); S="$J/sessions/$SID"; mkdir -p "$J/tmp" "$J/runs" "$J/done" "$J/records" "$J/specs" "$S"
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY="$H/entry" N0_SOURCES="$H/sources"
seed_vars() {
  case $1 in
    20261007) ck=$R/formal_06_07/20261007/epoch32.ckpt; weight=6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e ;;
    *) return 1 ;;
  esac
}
halted() { [ -e "$J/YIELD" ] && { log "YIELD $1"; return 0; }; [ -e "$S/STOPPED" ] && { log "STOPPED_SEEN $1"; return 0; }; return 1; }
run() {  # tag seed card|- windows folder-on-the-lab-drive : one shard from the forwards to the lab drive
  local tag=$1 seed=$2 g=$3 w=$4 out=$5 ck weight rc dev=cuda:0; seed_vars "$seed" || return 24; [ "$g" = - ] && { g=""; dev=cpu; }
  printf '{"entry_dir": "%s", "seed": %s, "checkpoint": "%s", "weight": "%s", "inputs": "%s", "windows": "%s", "device": "%s", "run": "%s", "final": "%s", "record": "%s", "entry_limit_s": %s, "table": "%s", "formal": "%s", "own": "%s"}\n' \
    "$J/code" "$seed" "$ck" "$weight" "$N" "$w" "$dev" "$J/runs/$tag" "$out/$tag" "$J/records/$tag.json" "$LIMIT" "$TABLE" "$J/s0/formal_s0_$seed.npz" "$OWN/a_${seed}_p1/S0_0.sqlite" > "$J/specs/$tag.json"
  log "SHARD_START $tag card [$g] others [$(foreign "${g:-none}" | tr '\n' ' ')] free $(free_bytes) memory $(free_ram) load $(cut -d' ' -f1-3 /proc/loadavg)"
  env CUDA_VISIBLE_DEVICES="$g" "$PY" -B "$J/code/run_ndp.py" "$J/specs/$tag.json" > "$J/runs/$tag.log" 2>&1
  rc=$?; grep " GATE_R_HIT " "$J/runs/$tag.log" | while read -r x; do log "GATE_R_HIT $tag ${x#* GATE_R_HIT }"; done
  log "SHARD_RC $tag rc=$rc $(tail -1 "$J/runs/$tag.log" | cut -c1-300)"; [ "$rc" -gt 128 ] && rc=100; return "$rc"
}
give_way() {  # shard: while the subset job wants the cards; 0 go on, 8 for longer than five days, 9 halted
  local i=0; while wanted; do halted "giving way before $1" && return 9; [ $((i % 60)) = 0 ] && log "GIVES_WAY before $1"; i=$((i + 1)); [ "$i" -ge 7200 ] && return 8; sleep 60; done; [ "$i" = 0 ] || log "GOES_ON with $1"; return 0
}
take_card() {  # card: until it has NEED MiB free; 0 free, 10 full for 12 h, 9 halted
  local i=0; until [ "$(card_free "$1")" -ge "$NEED" ]; do halted "waiting for $1" && return 9; [ $((i % 30)) = 0 ] && log "WAIT_CARD $1 free $(card_free "$1") MiB others [$(foreign "$1" | tr '\n' ' ')]"; i=$((i + 1)); [ "$i" -ge 720 ] && return 10; sleep 60; done
}
take_room() {  # shard: until / has the line and the host 16 GB of memory; 0 enough, 8 short for 12 h, 9 halted
  local i=0; until [ "$(free_bytes)" -ge "$LINE" ] && [ "$(free_ram)" -ge "$RAM" ]; do halted "no room before $1" && return 9; [ $((i % 30)) = 0 ] && log "LOW_ROOM / $(free_bytes) memory $(free_ram) before $1"; i=$((i + 1)); [ "$i" -ge 720 ] && return 8; sleep 60; done
}
seed_total() {  # seed: once, when its 48 shards are done: records complete, every file on the lab drive read again
  local rc; [ "$(ls "$J/done" | grep -c "^$1_s")" = 48 ] && [ ! -e "$J/done/total_$1" ] && mkdir "$S/claim_total_$1" 2>/dev/null || return 0
  env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/total_ndp.py" "$J" "$J/lists" "$N/windows.jsonl" "$1" "$S/TOTAL_$1.json" > "$S/total_$1.log" 2>&1; rc=$?; log "SEED_TOTAL $1 rc=$rc $(tail -1 "$S/total_$1.log" | cut -c1-1200)"; if [ "$rc" = 0 ]; then echo "$(date -Is) $S/TOTAL_$1.json" > "$J/done/total_$1"; else echo "total $1 rc=$rc" > "$S/STOPPED"; fi
}
worker() {  # card number
  local g=$1 n=$2 seed k tag a f m rc
  for seed in $SEEDS; do for k in $(seq -w 0 47); do
    tag="${seed}_s$k"; [ -e "$J/done/$tag" ] && continue; give_way "$tag" || { rc=$?; log "GIVE_WAY rc=$rc before $tag"; return "$rc"; }; mkdir "$S/claim_$tag" 2>/dev/null || continue
    a=0; f=0; m=0; while :; do a=$((a + 1))
      halted "before $tag" && return 9; take_card "$g" || { rc=$?; log "CARD $g rc=$rc before $tag"; return "$rc"; }
      take_room "$tag" || { rc=$?; log "ROOM rc=$rc before $tag"; return "$rc"; }
      run "${tag}_${SID}_a$a" "$seed" "$g" "$J/lists/s$k.txt" "$P/$seed"; rc=$?
      [ "$rc" = 0 ] && { echo "$(date -Is) $J/records/${tag}_${SID}_a$a.json" > "$J/done/$tag"; break; }
      [ "$rc" = 101 ] && [ "$m" -lt 10 ] && { m=$((m + 1)); log "OUT_OF_CARD_MEMORY $tag time $m free $(card_free "$g") MiB"; sleep 60; continue; }
      [ "$rc" = 100 ] && [ "$f" = 0 ] && { f=1; log "RETRY $tag"; continue; }
      echo "$tag rc=$rc" > "$S/STOPPED"; return "$rc"
    done
  done; done
  log "WORKER_END card $g worker $n no shard left"
}
lane() {  # name card
  local rc=0 i p
  give_way "the start check" || return $?; take_card "$2" || return $?
  if [ ! -e "$J/done/card_$1" ]; then run "card_$1_$SID" "${SEEDS%% *}" "$2" "$J/lists/two.txt" "$P/start"; rc=$?; [ "$rc" = 0 ] && grep -q " GATE_R_HIT " "$J/runs/card_$1_$SID.log" && rc=40; log "START_CHECK $1 rc=$rc"; [ "$rc" = 0 ] || { echo "start check $1 rc=$rc" > "$S/STOPPED"; return "$rc"; }; date -Is > "$J/done/card_$1"; fi
  p=""; for i in $(seq "$(procs "${1#gpu}")"); do worker "$2" "$i" & p="$p $!"; done; rc=0; for i in $p; do wait "$i" || rc=$?; done; return "$rc"
}
log "JOB_START session $SID pid $$ processes on card 0 $(procs 0) on card 1 $(procs 1)"
code_ok && procs > /dev/null || { log "JOB_END code differs from the approved digests or PROCS does not hold 1, 2 or 3 for each card"; exit 25; }
i=0; until n2_over; do halted conditions && { log "JOB_END rc 9 before the conditions"; exit 9; }; [ "$(date +%s)" -ge "$CAP" ] && { log "JOB_END wait cap reached"; exit 23; }; [ $((i % 30)) = 0 ] && log "WAIT_CONDITIONS missing: n2_over"; i=$((i + 1)); sleep 60; done
log CONDITIONS_MET; mkdir -p "$P" "$P/start" || { log "JOB_END the lab drive does not take folders"; exit 26; }; for s in $SEEDS; do mkdir -p "$P/$s" || { log "JOB_END the lab drive does not take folders"; exit 26; }; done
( lane gpu0 "$GPU0"; r=$?; log "LANE_END gpu0 rc=$r"; exit "$r" ) & p0=$!; ( lane gpu1 "$GPU1"; r=$?; log "LANE_END gpu1 rc=$r"; exit "$r" ) & p1=$!; wait "$p0"; r0=$?; wait "$p1"; r1=$?
for s in $SEEDS; do seed_total "$s"; done
n=$(ls "$J/done" | grep -c _s); t=$(ls "$J/done" | grep -c ^total_); w=$(echo $SEEDS | wc -w); [ "$n" = $((48 * w)) ] && [ "$t" = "$w" ] && date -Is > "$J/FINISHED_$n"
log "JOB_END lanes rc $r0 $r1 shards done $n of $((48 * w)) seeds read again $t of $w free $(free_bytes) $(cat "$S/STOPPED" 2>/dev/null); nothing else is started"
