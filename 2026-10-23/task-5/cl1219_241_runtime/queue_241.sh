#!/bin/bash
date -Is
cd /home/thsxw/mtr_formal_241/cl1138_gpu1 || exit 2
for p in run_s06_gpu1b/queue.log s08/run_s08/queue.log s08_share/share.log; do echo "$p";tail -n 8 "$p" |cut -c1-214;done
grep -E 'ZQ_ROW_DONE|ZQ_CLAIMED|ZQ_(WAIT|HOLD)' run_s06_gpu1b/queue.log | tail -n 7|cut -c1-200
if test -f s08/ROWS_S08.json; then head -c 720 s08/ROWS_S08.json; fi
nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
tmux ls
ps -u "$(id -u)" -o pid,ppid,etime,comm |grep -E 'python|tmux'
