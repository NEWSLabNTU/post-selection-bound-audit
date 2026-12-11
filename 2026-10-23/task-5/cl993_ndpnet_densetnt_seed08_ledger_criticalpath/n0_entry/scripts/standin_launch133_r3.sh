# Launch the N0 CPU stand-in job r3 on 133, detached. Usage: standin_launch133_r3.sh <job name>
# Writes only under $W/n0_20261207/<job name> (must not exist). No GPU use; sends no signal to any process.
set -eu
nvidia-smi --query-gpu=uuid,memory.used,utilization.gpu --format=csv,noheader
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
C="$W/n0_20261207/code"
J="$W/n0_20261207/$1"
sha256sum "$C"/*
df -B1 /mnt/p5plus
free -g
mkdir "$J"
setsid bash "$C/standin_job_r3.sh" "$J" > "$J/run.log" 2>&1 < /dev/null &
echo "LAUNCHED pid $! job $J at $(date -Is)"
