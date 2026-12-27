nvidia-smi --query-gpu=index,name,uuid,memory.total,memory.free,driver_version --format=csv || exit 3
set -eu
export LC_ALL=C
date -Is
hostname
uname -mr
lscpu | grep -E 'Architecture:|CPU\(s\):|Model name:|Socket\(s\):|Core\(s\) per socket:'
grep -E 'MemTotal|MemAvailable' /proc/meminfo
command -v tmux
tmux -V
df -PB1 /home/thsxw/cl788/wayformer_nuplan_policy31_runtime_cl1015
date -Is
