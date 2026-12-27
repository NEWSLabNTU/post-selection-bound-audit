# CL1017-06 on 118 GPU1: DenseTNT zero-amplitude reproduction, as the 133 first hour (first_hour_job_r2.sh): entry r1
# (n0_ledger.py dac5ce25), DenseTNT 20261006 last.pt, the 95 first-hour windows (6512bc47), arms M (main:0), R0 (N1:0),
# V0 (N2:0), rotating per window. Then the comparison with the 06 main-ledger rows taken from 133 (compare_first_hour.py
# unchanged), the run's self-check (check_zero_arms.py) and the extra readings (x118_flips.py).
# Usage: bash x118_job.sh. Started detached (setsid nohup) by launch118_x118_01.sh. No wait: refuses if GPU1 holds any
# compute app. Reads the DenseTNT 08 training log (latest epoch line) before and after; touches no process but its own.
# Reads no labels. Writes under $J only. Signals only its own children.
set -u
J=/home/thsxw/dense_x118_20261211
PY=/home/thsxw/cl820/cl823/venv/bin/python
GPU=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
CK=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007/formal_20261006/last.pt
N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
D8LOG=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0/formal_20261008.log
REF="$J/ref/ledger06_fh95.sqlite"
WIN="$J/code/first_hour_windows.txt"
log() { echo "$(date -Is) $*"; }
notrun() { echo "$1 $(date -Is)" > "$J/NOT_RUN"; log "NOT_RUN $1"; exit "$2"; }
log "JOB_START"
echo "EPOCH08_BEFORE $(grep '"epoch"' "$D8LOG" | tail -1)"
stat -c 'EPOCH08_LOG_MTIME %y' "$D8LOG"
[ -e "$J/ref/REF_OK" ] || notrun "reference rows not built" 4
apps=$(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | grep -c "$GPU")
[ "$apps" = 0 ] || notrun "GPU1 holds $apps compute apps" 5
nvidia-smi
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
ps -eo pid,user,pcpu,rss,etimes,comm --sort=-pcpu | head -12
df -B1 /home /mnt/renegade
free -b | head -2
mkdir -p "$J/tmp"
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export N0_MAIN_ENTRY="$J/entry" N0_SOURCES="$J/sources"
sampler() {
  while [ ! -e "$J/RUN_END" ]; do
    p=$(pgrep -n -u thsxw -f "$J/run")  # newest match: the python child, not its timeout parent
    echo "T $(date +%s.%N) LOAD $(cat /proc/loadavg)"
    nvidia-smi --query-gpu=index,utilization.gpu,memory.used,memory.total --format=csv,noheader | sed 's/^/GPU /'
    nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader | sed 's/^/APP /'
    [ -n "$p" ] && echo "N0 $p $(awk '{print $14, $15}' /proc/$p/stat) RSS_KB $(awk '/VmRSS/{print $2}' /proc/$p/status)"
    ps -eo pid=,user=,pcpu=,comm= --sort=-pcpu | head -6 | sed 's/^/TOP /'
    sleep 10
  done
}
log "SMOKE_START"
env CUDA_VISIBLE_DEVICES="$GPU" timeout --signal=TERM 1800 \
  "$PY" -B "$J/code/n0_ledger.py" --model densetnt --seed 20261006 --checkpoint "$CK" --inputs "$N" --output "$J/smoke" \
  --arms main:0,N1:0,N2:0 --windows "$J/code/smoke_windows.txt" --rotate --device cuda:0 > "$J/smoke.log" 2>&1
rc=$?
log "SMOKE_END rc=$rc"
tail -3 "$J/smoke.log"
[ "$rc" = 0 ] || notrun "smoke exit $rc" 7
sampler > "$J/samples.txt" 2>&1 &
SP=$!
log "RUN_START"
env CUDA_VISIBLE_DEVICES="$GPU" timeout --signal=TERM 7200 \
  "$PY" -B "$J/code/n0_ledger.py" --model densetnt --seed 20261006 --checkpoint "$CK" --inputs "$N" --output "$J/run" \
  --arms main:0,N1:0,N2:0 --windows "$WIN" --rotate --device cuda:0
rc=$?
log "RUN_END rc=$rc"
echo "$rc" > "$J/run_exit.txt"
touch "$J/RUN_END"
wait "$SP"
nice -n 19 "$PY" -B "$J/code/compare_first_hour.py" --run "$J/run" --ledger "$REF" --inputs "$N" --windows "$WIN" --out "$J/compare.json"
log "COMPARE_EXIT $?"
nice -n 19 "$PY" -B "$J/code/check_zero_arms.py" --run "$J/run" --inputs "$N" --windows "$WIN" --out "$J/self_check.json"
log "SELF_CHECK_EXIT $?"
nice -n 19 "$PY" -B "$J/code/x118_flips.py" --run "$J/run" --ref "$REF" --inputs "$N" --windows "$WIN" \
  --ref-timing "$J/code/ref133_timing.jsonl" --out "$J/flips.json"
log "FLIPS_EXIT $?"
echo "EPOCH08_AFTER $(grep '"epoch"' "$D8LOG" | tail -1)"
stat -c 'EPOCH08_LOG_MTIME %y' "$D8LOG"
df -B1 /home /mnt/renegade
date -Is > "$J/DONE"
log "JOB_END"
