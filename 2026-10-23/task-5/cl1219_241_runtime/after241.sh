#!/bin/bash
date -Is
cd /home/thsxw/mtr_formal_241/cl1138_gpu1 || exit 2
tail -n 5 s08_share/share.log
if [ -f s08/ROWS_S08.json ];then sha256sum s08/ROWS_S08.json;fi
tail -n 9 s08/run_s08/queue.log |cut -c1-160
tmux ls
nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
ps -u "$(id -u)" -o pid,ppid,etime,comm|grep -E 'python|tmux'
