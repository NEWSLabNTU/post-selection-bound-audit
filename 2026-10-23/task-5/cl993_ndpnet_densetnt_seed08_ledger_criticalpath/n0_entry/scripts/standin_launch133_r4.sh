# Launch the N0 CPU stand-in job r4 on 133, detached. Usage: standin_launch133_r4.sh <job name>
# r4 supersedes standin_launch133_r3.sh (d432250c): starts standin_job_r4.sh; nothing else changed.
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
setsid bash "$C/standin_job_r4.sh" "$J" > "$J/run.log" 2>&1 < /dev/null &
echo "LAUNCHED pid $! job $J at $(date -Is)"
