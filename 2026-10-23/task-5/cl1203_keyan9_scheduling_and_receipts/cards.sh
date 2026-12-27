set -u
date -Is
hostname
nvidia-smi -L
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_gpu_memory --format=csv
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits | sort -u); do
  ps -p "$p" -o user:18,pid,ppid,etime,comm
  if [ "$(ps -o uid= -p "$p" | tr -d ' ')" = "$(id -u)" ]; then
    readlink /proc/"$p"/cwd
    ps -p "$p" -o args= | cut -c1-290
  fi
done
tmux list-panes -a -F '#S #{pane_pid} #{pane_current_command} #{pane_dead}'
df -h /home/thsxw /tmp3 /mnt/p5plus 2>/dev/null || :
date -Is
