#!/bin/bash
set -eu
date -Is
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
ps -u "$(id -u)" -o pid,ppid,comm | grep -E 'python|tmux' || :
tmux list-panes -a -F '#{session_name} #{pane_dead} #{pane_current_command}'
tail -n 2 /home/thsxw/mtr_formal_241/cl1138_gpu1/s08/run_s08/queue.log
date -Is
