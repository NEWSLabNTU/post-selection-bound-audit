# N0 first hour on 133: DenseTNT 06 checkpoint, zero-amplitude arms M (main:0), R0 (N1:0), V0 (N2:0), rotating per window.
# r2, supersedes first_hour_job.sh (bdf46acf, never run): adds the stand-in precondition (standin_gate.py on <stand-in dir>).
# Usage: bash first_hour_job_r2.sh <job dir> <wait cap, unix seconds> <stand-in job dir>. Run detached by first_hour_launch133.sh.
# Waits for the DenseTNT 07 ledger's exit_code.txt (written by its supervise.sh); runs only if it is 0, no process
# of mine still runs predict_ledger_133.py, and the DenseTNT stand-in passed P, T, U and K.
# Reads no labels. Writes under <job dir> only. Signals only its own children.
set -u
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
J="$1"; CAP="$2"; SJ="$3"
C="$W/n0_20261207/code"
R7="$W/runtime/full_densetnt_20261007"
GPU=GPU-d009f623-6933-aef3-659f-46d609b322b8
log() { echo "$(date -Is) $*"; }
log "WAIT_START cap $(date -d @"$CAP" -Is)"
while [ ! -e "$R7/exit_code.txt" ]; do
  if [ "$(date +%s)" -ge "$CAP" ]; then log WAIT_CAP_REACHED; echo "wait cap reached $(date -Is)" > "$J/NOT_RUN"; exit 3; fi
  sleep 60
done
sleep 5
rc7=$(cat "$R7/exit_code.txt")
log "LEDGER07_EXIT $rc7 finished_at $(cat "$R7/finished_at.txt" 2>/dev/null)"
if [ "$rc7" != "0" ]; then echo "07 ledger exit $rc7" > "$J/NOT_RUN"; exit 4; fi
for i in 1 2 3 4 5 6; do
  pgrep -u thsxw -f predict_ledger_133.py > /dev/null || break
  log "predict_ledger_133.py still present, wait 30 s ($i)"; sleep 30
done
if pgrep -u thsxw -f predict_ledger_133.py > /dev/null; then echo "predict_ledger_133.py still running" > "$J/NOT_RUN"; exit 5; fi
if ! "$W/venv/bin/python" -B "$C/standin_gate.py" "$SJ"; then echo "stand-in gate failed" > "$J/NOT_RUN"; exit 6; fi
nvidia-smi
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv,noheader
ps -eo pid,user,pcpu,rss,etimes,comm --sort=-pcpu | head -12
df -B1 /mnt/p5plus
mkdir -p "$J/tmp"
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
sampler() {
  while [ ! -e "$J/RUN_END" ]; do
    p=$(pgrep -n -u thsxw -f "$J/run")  # newest match: the python child, not its timeout parent
    echo "T $(date +%s.%N) LOAD $(cat /proc/loadavg)"
    echo "GPU $(nvidia-smi --query-gpu=utilization.gpu,memory.used,memory.total --format=csv,noheader)"
    nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | sed 's/^/APP /'
    [ -n "$p" ] && echo "N0 $p $(awk '{print $14, $15}' /proc/$p/stat) RSS_KB $(awk '/VmRSS/{print $2}' /proc/$p/status)"
    ps -eo pid=,user=,pcpu=,comm= --sort=-pcpu | head -6 | sed 's/^/TOP /'
    sleep 10
  done
}
sampler > "$J/samples.txt" 2>&1 &
SP=$!
log "RUN_START"
env PYTHONPATH="$W/runtime/dense06_np1264" CUDA_VISIBLE_DEVICES="$GPU" timeout --signal=TERM 7200 \
  "$W/venv/bin/python" -B "$C/n0_ledger.py" --model densetnt --seed 20261006 \
  --checkpoint "$W/checkpoints/densetnt/20261006/last.pt" --inputs "$W/native_v1" --output "$J/run" \
  --arms main:0,N1:0,N2:0 --windows "$C/first_hour_windows.txt" --rotate --device cuda:0
rc=$?
log "RUN_END rc=$rc"
echo "$rc" > "$J/run_exit.txt"
touch "$J/RUN_END"
wait "$SP"
nice -n 19 "$W/venv/bin/python" -B "$C/compare_first_hour.py" --run "$J/run" --ledger "$W/ledger_densetnt_20261006/predictions.sqlite" \
  --inputs "$W/native_v1" --windows "$C/first_hour_windows.txt" --out "$J/compare.json"
log "COMPARE_EXIT $?"
date -Is > "$J/DONE"
