set -eu
date -Is
hostname
nvidia-smi --query-gpu=index,name,uuid,driver_version,memory.total,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv
tmux list-sessions -F '#{session_name} #{session_windows}' 2>/dev/null | grep -E 'wf|womd|cl[0-9]+|auto|mtr' || true
ps -u "$(id -u)" -o pid=,ppid=,etime=,stat=,comm= | grep -E 'python|tmux' || true
date -Is
