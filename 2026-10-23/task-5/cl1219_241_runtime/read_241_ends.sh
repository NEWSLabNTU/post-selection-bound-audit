#!/bin/bash
set -u
date -Is
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv
tmux ls
tmux list-panes -a -F '#S #{pane_current_command} #{pane_pid} #{pane_dead}'
R=/home/thsxw/mtr_formal_241/cl1138_gpu1
cd "$R" || exit 2
for p in pos06/pad_r2_job.log pos06/last_row.log pos06/zero_g0.log pos06/release_g1.log run_s06_gpu0/queue.log run_s06/queue.log run_s06_gpu1b/queue.log s08_share/share.log s08/wait.log s08/run_s08/queue.log; do
echo "** $p"
if [ -f "$p" ]; then
  grep -E 'ZQ_(DONE|STOP|NO_ROW|ROW_DONE|START)|RUN_.*END|W4_(RUN|END|STOP)|LR_|G0_(STOP|DONE)|RG_RELEASED|SH_(ROWS|FAILED|END|LIMIT)|W_ROUNDS|S08_' "$p" |tail -n 6 |cut -c1-230
  printf 'LAST '; tail -n1 "$p" |cut -c1-236
else echo 'NO_FILE'; fi
done
if [ -f s08/ROWS_S08.json ];then echo 'ROWS_S08 present';else echo 'ROWS_S08 not present';fi
ps -u "$(id -u)" -o pid,ppid,etime,args --width 500|grep -E '[z]ero_queue.py|[s]hare_s08|[w]ait_241_s08|[s]08_share|[l]ast_row_241|[w]ait_rounds|[m]ove_s08|[r]un_s08'|cut -c1-208
cd /home/thsxw/cl131/cl1005_multiobj/womd/formal_launch/20261214T123651 || exit 3
for p in console.log stdout.log stderr.log EXIT;do echo "** $p";if [ -s "$p" ];then tail -n1 "$p" |cut -c1-205;else echo 'empty or absent';fi;done
python3 -B -I - <<'PY'
import json
with open("POST_EXIT.json") as f:d=json.load(f)
print('post_exit', {k:v for k,v in d.items() if k.lower() in ('rc','status','exit_code','end','ended','success','signal','ok') and type(v) in (int,str,bool)})
PY
date -Is
