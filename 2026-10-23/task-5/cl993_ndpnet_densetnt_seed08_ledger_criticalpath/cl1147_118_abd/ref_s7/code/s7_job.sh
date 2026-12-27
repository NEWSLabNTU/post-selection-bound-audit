# S7 on 118 (coordinator 12-11 task 3): NDPNet hours with the N0 entry (n0_ledger.py dac5ce25), seed 20261006 epoch32.ckpt,
# zero-amplitude arms M (main:0), R0 (N1:0), V0 (N2:0), rotating per window, on the 95 windows of the DenseTNT first hour
# (first_hour_windows.txt 6512bc47). Timing only: NDPNet has no main ledger here; check_zero_arms.py records V0/R0 against
# the run's own M arm and gates nothing.
# Usage: bash s7_job.sh <job dir> <wait cap, unix seconds>. Started detached (setsid nohup) by launch_s7.sh.
# Waits for NDPNet 08's SEED_COMPLETE line with epoch 32 and global_step 387904, the training process gone and no compute
# app on GPU1; then a 2-window smoke on GPU1 and the 95-window run with a 10 s sampler.
# Reads no labels. Writes under <job dir> only. Signals only its own children.
set -u
J="$1"; CAP="$2"
R=/home/thsxw/ndpnet_womd_prep_20261202
PY=/home/thsxw/cl820/cl823/venv/bin/python
GPU=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
CK="$R/formal_06_07/20261006/epoch32.ckpt"
N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
TPID=3603293
SEED_LINE='^SEED_COMPLETE {"seed": 20261008'
log() { echo "$(date -Is) $*"; }
notrun() { echo "$1 $(date -Is)" > "$J/NOT_RUN"; log "NOT_RUN $1"; exit "$2"; }
log "WAIT_START cap $(date -d @"$CAP" -Is)"
while ! grep -q "$SEED_LINE" "$R/formal_08/supervisor.log"; do
  [ "$(date +%s)" -ge "$CAP" ] && notrun "wait cap reached" 3
  sleep 60
done
line=$(grep "$SEED_LINE" "$R/formal_08/supervisor.log" | head -1)
log "SEED_COMPLETE_SEEN $line"
echo "$line" | grep -q '"epoch32.ckpt": {"epoch": 32, "global_step": 387904' || notrun "08 SEED_COMPLETE without epoch 32 / step 387904" 4
for i in $(seq 1 60); do
  apps=$(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | grep -c "$GPU")
  alive=no; [ -d "/proc/$TPID" ] && alive=yes
  [ "$alive" = no ] && [ "$apps" = 0 ] && break
  log "GPU1 not free: training pid alive=$alive, compute apps on GPU1=$apps ($i)"
  sleep 60
done
[ "$alive" = no ] && [ "$apps" = 0 ] || notrun "GPU1 not free after 60 min" 5
nvidia-smi
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
ps -eo pid,user,pcpu,rss,etimes,comm --sort=-pcpu | head -12
df -B1 /home /mnt/renegade
free -b | head -2
avail=$(df -B1 --output=avail "$J" | tail -1)
[ "$avail" -ge 20000000000 ] || notrun "free space $avail B below 20 GB" 6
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
  "$PY" -B "$J/code/n0_ledger.py" --model ndpnet --seed 20261006 --checkpoint "$CK" --inputs "$N" --output "$J/smoke" \
  --arms main:0,N1:0,N2:0 --windows "$J/code/smoke_windows.txt" --rotate --device cuda:0 > "$J/smoke.log" 2>&1
rc=$?
log "SMOKE_END rc=$rc"
tail -3 "$J/smoke.log"
[ "$rc" = 0 ] || notrun "smoke exit $rc" 7
"$PY" -B "$J/code/check_zero_arms.py" --run "$J/smoke" --inputs "$N" --windows "$J/code/smoke_windows.txt" --out "$J/smoke_check.json"
log "SMOKE_CHECK_EXIT $?"
sampler > "$J/samples.txt" 2>&1 &
SP=$!
log "RUN_START"
env CUDA_VISIBLE_DEVICES="$GPU" timeout --signal=TERM 28800 \
  "$PY" -B "$J/code/n0_ledger.py" --model ndpnet --seed 20261006 --checkpoint "$CK" --inputs "$N" --output "$J/run" \
  --arms main:0,N1:0,N2:0 --windows "$J/code/first_hour_windows.txt" --rotate --device cuda:0
rc=$?
log "RUN_END rc=$rc"
echo "$rc" > "$J/run_exit.txt"
touch "$J/RUN_END"
wait "$SP"
nice -n 19 "$PY" -B "$J/code/check_zero_arms.py" --run "$J/run" --inputs "$N" --windows "$J/code/first_hour_windows.txt" --out "$J/run_check.json"
log "RUN_CHECK_EXIT $?"
date -Is > "$J/DONE"
