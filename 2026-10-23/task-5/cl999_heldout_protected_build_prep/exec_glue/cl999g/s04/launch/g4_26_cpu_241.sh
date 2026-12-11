set -u
umask 077
# CL999G supplement 04/05, g4_26: read-only. CPU count and load before starting the parallel rehearsal cases.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
nproc; uptime
ps -eo pcpu,user --sort=-pcpu | head -12
