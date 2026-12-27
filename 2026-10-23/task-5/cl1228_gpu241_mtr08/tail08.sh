#!/bin/bash
set -eu
date -Is
cd /home/thsxw/mtr_formal_241/cl1138_gpu1/s08
sha256sum ROWS_S08.json
cd run_s08
grep -E 'ZQ_(STEP |STEP_END |ROW_DONE |VERIFIED |CLAIMED |DONE |NO_ROW NONE_LEFT|STOP )|^RUN_241_S08_END' queue.log |tail -n 29|cut -c1-425
for f in logs/08_seg_*_??.log logs/08_verify_seg_*_??.log; do
 [ -f "$f" ] || continue
 echo "$f"
 tail -n 1 "$f" |cut -c1-620
done
tmux list-panes -a -F '#{session_name} #{pane_dead} #{pane_current_command}'
nvidia-smi --query-gpu=index,uuid,memory.total,memory.free,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
ps -u "$(id -u)" -o pid,ppid,comm | grep -E 'python|tmux' || :
date -Is
