# CL1175 section 3 item 4, next job for 118 after the DenseTNT main ledger: the zero-amplitude N2 arm (gate V; S0, D, R; O is left out), three seeds, 3,150,786 forwards each, CANDIDATE. No labels, zero amplitude only.
# Entry r6 compares every row with the 118 main-ledger row as it is made and stores only rows that are not bitwise equal, so the disk takes next to nothing.
# Two processes per card, the main ledger's shards (12 per seed), seed 06 first, then 07, 08. Deletes nothing; signals nothing but its own timeout. Writes only under J.
# Usage: bash n2zero_job.sh       waits for each card's lane of the main ledger, then works       bash n2zero_job.sh check   prints the conditions, starts nothing
#   May be started again after a stop: shards with a file in done/ are skipped; each start has its own session and run folders.
# A card is taken when: the main job's log has, after its last JOB_START, "LANE_END <card> rc=0"; no process of anyone else on the card; no YIELD file. A shard starts only when the main ledger's shard is done and 30 GB are free on /,
#   the line of the main ledger (worst case, no row equal: 0.9 GB a shard, 3.6 GB for the four at work). Two windows on each card first: every row must be bitwise equal, or the job stops there.
set -u
J=/home/thsxw/dense_n2zero118_20261214; M=/home/thsxw/dense_main118_20261214; Z=/home/thsxw/dense_n1zero118_20261213;
PY=/home/thsxw/cl820/cl823/venv/bin/python; D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202
N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
GPU0=GPU-24d17003-cd42-7adc-fa80-2da689e6f151; GPU1=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
R4=b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461; R6=48bd192fa1072181bb70ec4ede916c0228ef768810e05c067a80ab73d317f60a; LINE=30000000000; LIMIT=21600
CAP=$(date -d '2026-12-16T12:00:00+08:00' +%s)
log() { echo "$(date -Is) $*"; }
free_bytes() { df -B1 --output=avail / | tail -1 | tr -d ' '; }
lane_over() { awk '/ JOB_START session /{on=1; s=""} on{s=s $0 "\n"} END{printf "%s", s}' "$M/job.log" | grep -q " LANE_END $1 rc=0$"; }
foreign() {  # processes on the card that are not of this job; a failed query counts as one
  local t p; t=$(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader) || { echo query_failed; return; }
  for p in $(echo "$t" | awk -F', ' -v g="$1" '$1 == g {print $2}'); do tr '\0' ' ' < "/proc/$p/cmdline" 2>/dev/null | grep -qF "$J/" || echo "$p"; done
}
code_ok() { (cd "$J" && sha256sum -c --quiet SUMS) > /dev/null 2>&1; }
if [ "${1:-}" = check ]; then
  log CHECK_ONLY; for c in "lane_over gpu0" "lane_over gpu1" code_ok; do if $c; then echo "  $c: yes"; else echo "  $c: no"; fi; done
  echo "  others on card 0: [$(foreign $GPU0 | tr '\n' ' ')] card 1: [$(foreign $GPU1 | tr '\n' ' ')]; free / $(free_bytes); done $(ls "$J/done" 2>/dev/null | grep -c _s)"; exit 0
fi
SID=$(date +%Y%m%dT%H%M%S); S="$J/sessions/$SID"; mkdir -p "$J/tmp" "$J/runs" "$J/done" "$J/checks" "$S"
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
run() {  # tag seed card|- windows main-run-folder : one program start and its check; result codes of the program (1xx) or of the check
  local tag=$1 seed=$2 g=$3 w=$4 b=$5 ck weight rc dev=cuda:0 o="$J/runs/$1"; seed_vars "$seed"; [ "$g" = - ] && { g=""; dev=cpu; }
  log "SHARD_START $tag card [$g] others [$(foreign "${g:-none}" | tr '\n' ' ')] free $(free_bytes) load $(cut -d' ' -f1-3 /proc/loadavg)"
  env CUDA_VISIBLE_DEVICES="$g" timeout --signal=TERM "$LIMIT" "$PY" -B "$J/code/n0_ledger_r6.py" --model densetnt --seed "$seed" --checkpoint "$ck" --inputs "$N" --output "$o" --arms N2:0 --equal-to "$b/main_0.sqlite" --windows "$w" --device "$dev" > "$o.log" 2>&1
  rc=$?; log "SHARD_RC $tag rc=$rc $(tail -1 "$o.log" | cut -c1-260)"; [ "$rc" = 0 ] || return 100
  env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/check_n2.py" "$seed" "$o" "$w" "$b" "$N/windows.jsonl" "$Z/entry" "$R6" "$R4" "$weight" "$J/checks/$tag.json" > "$J/checks/$tag.txt" 2>&1
  rc=$?; log "SHARD_CHECK $tag rc=$rc $(tail -1 "$J/checks/$tag.txt" | cut -c1-900)"
  grep -q '"rows_not_equal": 0,' "$J/checks/$tag.json" 2>/dev/null || log "GATE_V_HIT $tag rows not bitwise equal, see checks/$tag.json"; return "$rc"
}
take_card() {  # card: until nobody else is on it; 0 free, 10 busy for 12 h, 9 halted
  local i=0; until [ -z "$(foreign "$1")" ]; do halted "waiting for $1" && return 9; [ $((i % 30)) = 0 ] && log "WAIT_CARD $1 others [$(foreign "$1" | tr '\n' ' ')]"; i=$((i + 1)); [ "$i" -ge 720 ] && return 10; sleep 60; done
}
take_space() {  # shard: until / has the line; 0 enough, 8 short for 12 h, 9 halted
  local i=0; until [ "$(free_bytes)" -ge "$LINE" ]; do halted "low space before $1" && return 9; [ $((i % 30)) = 0 ] && log "LOW_SPACE $(free_bytes) before $1"; i=$((i + 1)); [ "$i" -ge 720 ] && return 8; sleep 60; done
}
take_main() {  # seed_sNN: until the main ledger has that shard; 0 there, 7 not in 12 h, 9 halted
  local i=0; until [ -e "$M/done/$1" ]; do halted "main shard $1" && return 9; [ $((i % 30)) = 0 ] && log "WAIT_MAIN $1"; i=$((i + 1)); [ "$i" -ge 720 ] && return 7; sleep 60; done
}
worker() {  # card number
  local g=$1 n=$2 seed k tag a rc
  for seed in 20261006 20261007 20261008; do for k in 00 01 02 03 04 05 06 07 08 09 10 11; do
    tag="${seed}_s$k"; [ -e "$J/done/$tag" ] && continue; mkdir "$S/claim_$tag" 2>/dev/null || continue
    for a in 1 2; do
      halted "before $tag" && return 9; take_card "$g" || { rc=$?; log "CARD $g rc=$rc before $tag"; return "$rc"; }
      take_main "$tag"; rc=$?; [ "$rc" = 0 ] || { log "MAIN rc=$rc before $tag"; return "$rc"; }
      take_space "$tag"; rc=$?; [ "$rc" = 0 ] || { log "SPACE rc=$rc before $tag"; return "$rc"; }
      run "${tag}_${SID}_a$a" "$seed" "$g" "$Z/shards/s$k.txt" "$(cut -d' ' -f2 "$M/done/$tag")"; rc=$?
      [ "$rc" = 0 ] && { echo "$(date -Is) $J/runs/${tag}_${SID}_a$a" > "$J/done/$tag"; break; }
      [ "$rc" = 100 ] && [ "$a" = 1 ] && { log "RETRY $tag"; continue; }
      echo "$tag rc=$rc" > "$S/STOPPED"; return "$rc"
    done
  done; done
  log "WORKER_END card $g worker $n no shard left"
}
lane() {  # name card
  local rc a b
  until lane_over "$1"; do halted "lane $1" && return 9; [ "$(date +%s)" -ge "$CAP" ] && { log "LANE $1 wait cap reached"; return 23; }; sleep 60; done
  take_card "$2" || return $?
  if [ ! -e "$J/done/card_$1" ]; then run "card_$1_$SID" 20261006 "$2" "$Z/shards/cpu_two.txt" "$(ls -d "$M"/runs/card_$1_*/ | tail -1 | sed 's#/$##')"; rc=$?; [ "$rc" = 0 ] && ! grep -q '"rows_not_equal": 0,' "$J/checks/card_$1_$SID.json" && rc=6; [ "$rc" = 0 ] || { echo "start check $1 rc=$rc" > "$S/STOPPED"; return "$rc"; }; date -Is > "$J/done/card_$1"; log "START_CHECK_OK $1"; fi
  worker "$2" 1 & a=$!; worker "$2" 2 & b=$!; wait "$a"; rc=$?; wait "$b" || rc=$?; return "$rc"
}
log "JOB_START session $SID pid $$"
code_ok || { log "JOB_END code differs from the approved digests"; exit 25; }
if [ ! -e "$J/done/dry" ]; then
  seed_vars 20261006; CUDA_VISIBLE_DEVICES= "$PY" -B "$J/code/n0_ledger_r4.py" --model densetnt --seed 20261006 --checkpoint "$ck" --inputs "$N" --output "$J/runs/drymain_$SID" --arms main:0 --windows "$Z/shards/cpu_two.txt" --device cpu > "$J/runs/drymain_$SID.log" 2>&1; log "DRY_MAIN rc=$?"
  run "dry_$SID" 20261006 - "$Z/shards/cpu_two.txt" "$J/runs/drymain_$SID"; rc=$?
  case $rc in 0) date -Is > "$J/done/dry"; log "DRY_OK" ;; *) log "JOB_END dry run rc=$rc"; exit "$rc" ;; esac
fi
lane gpu0 "$GPU0" & p0=$!; lane gpu1 "$GPU1" & p1=$!; wait "$p0"; r0=$?; log "LANE_END gpu0 rc=$r0"; wait "$p1"; r1=$?; log "LANE_END gpu1 rc=$r1"
n=$(ls "$J/done" | grep -c _s); rt=not_run
if [ "$n" = 36 ]; then env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/total_n2.py" "$J" "$Z/shards" "$N/windows.jsonl" "$S/TOTAL.json"; rt=$?; [ "$rt" = 0 ] && date -Is > "$J/FINISHED_36"; fi
log "JOB_END lanes rc $r0 $r1 shards done $n of 36 total rc=$rt free $(free_bytes) $(cat "$S/STOPPED" 2>/dev/null); nothing else is started"
