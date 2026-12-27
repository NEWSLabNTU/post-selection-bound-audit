# CL1076 on 118: dry run, one-window CPU run, two-window smoke, then S0 over the full table: GPU1 lane 06a, 08; GPU0 lane
# 07, 06b (06b is the second process of 06). Entry r4. Usage: bash s0pre_job.sh <job dir>, started in tmux by launch118_*.sh.
# A card is used only while it holds no compute process; a busy card is waited for (60 s steps, up to 12 h). Signals no
# process. Reads no labels. Writes under the job dir only.
set -u
J="$1"
PY=/home/thsxw/cl820/cl823/venv/bin/python
OLD=/home/thsxw/dense_x118_20261211
N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202
GPU0=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
GPU1=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
CK06=$D/serial_20261006_20261007/formal_20261006/last.pt
CK07=$D/serial_20261006_20261007/formal_20261007/last.pt
CK08=$D/formal_20261008_gpu0/formal_20261008/last.pt
log() { echo "$(date -Is) $*"; }
stop() { log "NOT_RUN $1"; echo "$1" > "$J/NOT_RUN"; exit "$2"; }
mkdir -p "$J/tmp" "$J/runs"
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export N0_MAIN_ENTRY="$J/entry" N0_SOURCES="$J/sources"
wait_card() {
  i=0
  while [ "$(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | grep -c "$1")" != 0 ]; do
    [ $((i % 30)) = 0 ] && log "WAIT_CARD $1 $(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | grep "$1" | tr '\n' ';')"
    i=$((i + 1)); [ "$i" -ge 720 ] && return 1
    sleep 60
  done
}
one() {  # name seed checkpoint gpu timeout [extra args]
  name=$1 seed=$2 ck=$3 gpu=$4 lim=$5; shift 5
  wait_card "$gpu" || { log "CARD_BUSY_12H $name"; echo "$name card busy" >> "$J/failed.txt"; return 1; }
  log "RUN_START $name seed $seed gpu $gpu"
  env CUDA_VISIBLE_DEVICES="$gpu" timeout --signal=TERM "$lim" "$PY" -B "$J/code/n0_ledger_r4.py" --model densetnt --seed "$seed" \
    --checkpoint "$ck" --inputs "$N" --output "$J/runs/$name" --arms S0:0 --device cuda:0 "$@" > "$J/runs/$name.log" 2>&1
  rc=$?
  log "RUN_END $name rc=$rc $(tail -1 "$J/runs/$name.log" | cut -c1-300)"
  [ "$rc" = 0 ] || echo "$name rc=$rc" >> "$J/failed.txt"
  return "$rc"
}
log JOB_START
env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/dryrun118.py" "$J"
rc=$?; log "DRYRUN_EXIT $rc"; [ "$rc" = 0 ] || stop "dry run exit $rc" 3
env CUDA_VISIBLE_DEVICES= nice -n 10 "$PY" -B "$J/code/n0_ledger_r4.py" --model densetnt --seed 20261006 --checkpoint "$CK06" --inputs "$N" \
  --output "$J/runs/cpu_one" --arms S0:0 --windows "$J/code/cpu_windows.txt" --device cpu > "$J/runs/cpu_one.log" 2>&1
rc=$?; log "CPU_ONE_EXIT $rc $(tail -1 "$J/runs/cpu_one.log" | cut -c1-300)"; [ "$rc" = 0 ] || stop "cpu run exit $rc" 4
one smoke 20261006 "$CK06" "$GPU1" 900 --windows "$J/code/smoke_windows.txt" || stop "smoke" 5
"$PY" -B "$J/code/compare_smoke.py" "$J/runs/smoke/S0_0.sqlite" "$OLD" "$J/code/smoke_windows.txt"; log "SMOKE_COMPARE_EXIT $?"
( one s0_06a 20261006 "$CK06" "$GPU1" 7200; one s0_08 20261008 "$CK08" "$GPU1" 7200 ) &
( one s0_07 20261007 "$CK07" "$GPU0" 7200; one s0_06b 20261006 "$CK06" "$GPU0" 7200 ) &
wait
sha256sum "$J"/runs/*/S0_0.sqlite "$J"/runs/*/receipt.json
df -B1 --output=target,avail /
log "JOB_END failed: $(cat "$J/failed.txt" 2>/dev/null | tr '\n' ';')"
date -Is > "$J/DONE"
