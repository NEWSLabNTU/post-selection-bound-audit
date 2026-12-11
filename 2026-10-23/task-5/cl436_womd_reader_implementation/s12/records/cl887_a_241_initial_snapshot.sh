nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader,nounits
set -eu
printf 'host='
hostname
printf 'observed_taipei='
TZ=Asia/Taipei date --iso-8601=seconds
awk '/^MemAvailable:/ {print "mem_available_kib=" $2}' /proc/meminfo
awk 'END {print "active_swap_devices=" NR-1}' /proc/swaps
df -P -B1 -- /mnt/evo/thsxw /mnt/evo
task=/mnt/evo/thsxw/cl436_a_dev35
if test -e "$task" || test -L "$task"; then
    printf 'task_root_present=1\n'
else
    printf 'task_root_present=0\n'
fi
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
readlink -e -- "$py"
sha256sum -- "$py"
