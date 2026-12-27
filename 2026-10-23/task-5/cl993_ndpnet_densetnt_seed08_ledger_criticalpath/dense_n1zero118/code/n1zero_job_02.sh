# CL1077 on 118: DenseTNT zero-amplitude N1 by shards, entry r4. Usage: bash n1zero_job.sh <job dir> (in tmux; may be started
# again after a stop: shards with a file in done/ are skipped, every start has its own session folder and output folders).
# Order: dry run and a two-window CPU run; positive control (95 windows of seed 06, half on each card) against the 12-11 rows;
# then lane GPU0: seed 06, lane GPU1: seed 07, and seed 08 shared by whichever lane is free.
# Before each shard: no compute process on the card (else wait, 60 s steps, up to 12 h), / free >= 30 GB, no YIELD file in the
# session folder. After each shard: check_n1zero.py; a row not bitwise equal to the 118 S0 stops the seed and the lane.
# Signals no process but its own. Reads no labels. Deletes nothing. Writes under the job dir only.
set -u
J="$1"
PY=/home/thsxw/cl820/cl823/venv/bin/python
S0=/home/thsxw/dense_s0pre118_20261213/runs
OLD=/home/thsxw/dense_x118_20261211/run/N1_0.sqlite
N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202
GPU0=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
GPU1=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
ENTRY=b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
seed_vars() {
  case $1 in
    20261006) ck=$D/serial_20261006_20261007/formal_20261006/last.pt; s0=$S0/s0_06a ;;
    20261007) ck=$D/serial_20261006_20261007/formal_20261007/last.pt; s0=$S0/s0_07 ;;
    20261008) ck=$D/formal_20261008_gpu0/formal_20261008/last.pt; s0=$S0/s0_08 ;;
  esac
  weight=$(awk -v s="$1" '$1==s {print $2}' "$J/code/weights.txt")
}
SID=$(date +%Y%m%dT%H%M%S)
S="$J/sessions/$SID"
mkdir -p "$J/tmp" "$J/runs" "$J/done" "$J/checks" "$S"
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export N0_MAIN_ENTRY="$J/entry" N0_SOURCES="$J/sources"
log() { echo "$(date -Is) $*"; }
stop() { log "JOB_STOP $1"; echo "$1" > "$S/STOPPED"; exit "$2"; }
apps() { nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader | grep "$1" | tr '\n' ';'; }
free_bytes() { df -B1 --output=avail / | tail -1 | tr -d ' '; }
wait_card() {
  i=0
  while [ -n "$(apps "$1")" ]; do
    [ $((i % 30)) = 0 ] && log "WAIT_CARD $1 $(apps "$1")"
    i=$((i + 1)); [ "$i" -ge 720 ] && return 1
    [ -e "$S/YIELD" ] && return 0
    sleep 60
  done
}
record() {  # moment tag gpu
  log "$1 $2 card $(nvidia-smi -i "$3" --query-gpu=name,uuid,driver_version,memory.used,utilization.gpu --format=csv,noheader) apps [$(apps "$3")] free $(free_bytes)"
}
forward() {  # tag seed checkpoint gpu windows output
  record SHARD_START "$1" "$4"
  log "VERSIONS $1 $(env CUDA_VISIBLE_DEVICES= "$PY" -B "$J/code/versions.py")"
  env CUDA_VISIBLE_DEVICES="$4" timeout --signal=TERM 10800 "$PY" -B "$J/code/n0_ledger_r4.py" --model densetnt --seed "$2" --checkpoint "$3" \
    --inputs "$N" --output "$6" --arms N1:0 --windows "$5" --device cuda:0 > "$6.log" 2>&1 &
  child=$!
  sleep 30; record SHARD_RUNNING "$1" "$4"
  wait "$child"; frc=$?
  record SHARD_END "$1" "$4"
  log "SHARD_RC $1 rc=$frc $(tail -1 "$6.log" | cut -c1-260)"
  return "$frc"
}
shard() {  # seed shard gpu -> 0 done or held by the other lane, 9 yield, other values stop the lane
  tag="$1_$2"
  [ -e "$J/done/$tag" ] && return 0
  mkdir "$S/claim_$tag" 2>/dev/null || return 0
  seed_vars "$1"
  for a in 1 2; do
    [ -e "$S/YIELD" ] && { log "YIELD_BEFORE $tag"; return 9; }
    wait_card "$3" || { log "CARD_BUSY_12H $tag"; return 10; }
    [ -e "$S/YIELD" ] && { log "YIELD_BEFORE $tag"; return 9; }
    [ "$(free_bytes)" -ge 30000000000 ] || { log "LOW_SPACE $tag $(free_bytes)"; echo "low space before $tag" > "$S/STOPPED_$1"; return 8; }
    out="$J/runs/${tag}_${SID}_a$a"
    forward "$tag" "$1" "$ck" "$3" "$J/shards/$2.txt" "$out" || { log "RETRY_OR_STOP $tag attempt $a"; continue; }
    env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/check_n1zero.py" shard "$1" "$out" "$J/shards/$2.txt" "$s0/S0_0.sqlite" "$J/rows/s0_rows_$1.gz" \
      "$N/windows.jsonl" "$ENTRY" "$weight" "$J/checks/${tag}_${SID}_a$a.json" > "$J/checks/${tag}_${SID}_a$a.txt" 2>&1
    crc=$?
    log "SHARD_CHECK $tag rc=$crc $(tail -1 "$J/checks/${tag}_${SID}_a$a.txt" | cut -c1-900)"
    [ "$crc" = 0 ] && { echo "$(date -Is) $out" > "$J/done/$tag"; return 0; }
    echo "check $tag rc=$crc" > "$S/STOPPED_$1"; return "$crc"
  done
  echo "forward $tag failed twice" > "$S/STOPPED_$1"; return 7
}
lane() {  # gpu seed...
  lgpu=$1; shift
  for seed in "$@"; do
    for k in 00 01 02 03 04 05 06 07 08 09 10 11; do
      [ -e "$S/STOPPED_$seed" ] && { log "SEED_STOPPED $seed seen by lane $lgpu"; break; }
      shard "$seed" "s$k" "$lgpu"; lrc=$?
      [ "$lrc" = 0 ] || { log "LANE_END $lgpu at ${seed}_s$k rc=$lrc"; return "$lrc"; }
    done
  done
  log "LANE_END $lgpu no shard left"
}
log "JOB_START session $SID"
if [ ! -e "$J/done/dry" ]; then
  env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/dryrun_n1zero_02.py" "$J"; rc=$?
  log "DRYRUN_EXIT $rc"; [ "$rc" = 0 ] || stop "dry run exit $rc" 3
  seed_vars 20261006
  env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/n0_ledger_r4.py" --model densetnt --seed 20261006 --checkpoint "$ck" --inputs "$N" --output "$J/runs/cpu_two_$SID" \
    --arms N1:0 --windows "$J/shards/cpu_two.txt" --device cpu > "$J/runs/cpu_two_$SID.log" 2>&1; rc=$?
  log "CPU_TWO_EXIT $rc $(tail -1 "$J/runs/cpu_two_$SID.log" | cut -c1-260)"; [ "$rc" = 0 ] || stop "cpu run exit $rc" 4
  env CUDA_VISIBLE_DEVICES= "$PY" -B "$J/code/check_n1zero.py" shard 20261006 "$J/runs/cpu_two_$SID" "$J/shards/cpu_two.txt" "$s0/S0_0.sqlite" "$J/rows/s0_rows_20261006.gz" \
    "$N/windows.jsonl" "$ENTRY" "$weight" "$J/checks/cpu_two_$SID.json"; log "CPU_TWO_CHECK_EXIT $? (0 or 3: keys and identity good; 3 is the expected answer when CPU rows differ from card rows)"
  grep -q '"keys_failed": \[\]' "$J/checks/cpu_two_$SID.json" && grep -q '"identity_failed": \[\]' "$J/checks/cpu_two_$SID.json" || stop "cpu check keys or identity" 5
  date -Is > "$J/done/dry"
fi
if [ ! -e "$J/done/pc" ]; then
  seed_vars 20261006
  ( wait_card "$GPU0" && forward pc_a 20261006 "$ck" "$GPU0" "$J/shards/pc_a.txt" "$J/runs/pc_a_$SID" ) & pa=$!
  ( wait_card "$GPU1" && forward pc_b 20261006 "$ck" "$GPU1" "$J/shards/pc_b.txt" "$J/runs/pc_b_$SID" ) & pb=$!
  wait "$pa"; ra=$?; wait "$pb"; rb=$?
  [ "$ra$rb" = 00 ] || stop "positive control forwards rc $ra $rb" 6
  cat "$J/shards/pc_a.txt" "$J/shards/pc_b.txt" > "$S/pc_windows.txt"
  env CUDA_VISIBLE_DEVICES= "$PY" -B "$J/code/check_n1zero.py" pc "$OLD" "$S/pc_windows.txt" "$J/checks/pc_$SID.json" "$J/runs/pc_a_$SID" "$J/runs/pc_b_$SID"; rc=$?
  log "POSITIVE_CONTROL_EXIT $rc"; [ "$rc" = 0 ] || stop "positive control not bitwise equal" 7
  date -Is > "$J/done/pc"
fi
lane "$GPU0" 20261006 20261008 & la=$!
lane "$GPU1" 20261007 20261008 & lb=$!
wait "$la"; ra=$?; wait "$lb"; rb=$?
n=$(ls "$J/done" | grep -c '_s')
log "JOB_END lanes rc $ra $rb shards done $n of 36 free $(free_bytes) $(cat "$S"/STOPPED_* 2>/dev/null | tr '\n' ';')"
[ "$n" = 36 ] && date -Is > "$J/DONE"
date -Is > "$S/ENDED"
