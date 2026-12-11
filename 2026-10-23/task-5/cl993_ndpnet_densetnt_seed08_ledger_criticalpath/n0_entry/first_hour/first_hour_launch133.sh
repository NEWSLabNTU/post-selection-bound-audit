# Start the N0 first-hour job (first_hour_job_r2.sh) on 133, detached; it waits for the DenseTNT 07 ledger to exit.
# Usage: first_hour_launch133.sh <job name> <wait cap as 'YYYY-MM-DDTHH:MM:SS+08:00'> <stand-in job name>
# Writes only under $W/n0_20261207/<job name> (must not exist). Sends no signal to any process.
set -eu
nvidia-smi --query-gpu=uuid,memory.used,utilization.gpu --format=csv,noheader
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
C="$W/n0_20261207/code"
J="$W/n0_20261207/$1"
SJ="$W/n0_20261207/$3"
CAP=$(date -d "$2" +%s)
sha256sum "$C/n0_ledger.py" "$C/first_hour_job_r2.sh" "$C/standin_gate.py" "$C/first_hour_windows.txt" "$C/compare_first_hour.py"
ls -l "$W/checkpoints/densetnt/20261006/last.pt" "$W/ledger_densetnt_20261006/predictions.sqlite"
ls -l "$W/runtime/full_densetnt_20261007"
test -d "$SJ"
df -B1 /mnt/p5plus
mkdir "$J"
setsid bash "$C/first_hour_job_r2.sh" "$J" "$CAP" "$SJ" > "$J/job.log" 2>&1 < /dev/null &
echo "LAUNCHED pid $! job $J cap $(date -d @"$CAP" -Is) standin $SJ at $(date -Is)"
