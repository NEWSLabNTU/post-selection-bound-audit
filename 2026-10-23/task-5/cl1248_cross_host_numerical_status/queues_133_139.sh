set -eu
date -Is
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
mine="$(ps -u "$(id -u)" -o pid=)"
pids="$(nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits)"
n=0
for pid in $pids; do
  case "$pid" in (*[!0-9]*) exit 3;; esac
  if printf '%s\n' "$mine" | grep -Eq "^[ ]*$pid$"; then echo "OUR_GPU_PID $pid"; n=$((n+1)); fi
done
printf 'Our GPU process count %s\n' "$n"
tmux list-sessions -F '#S' 2>&1 | grep -Ei '^cl1201_|no server|no sessions' || :
date -Is
