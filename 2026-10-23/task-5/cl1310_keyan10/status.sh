set -eu
date -Is
cd /home/thsxw/cl1286_mtr06_gpu0
tmux list-panes -t cl1310_c06 -F '#{pane_pid} #{pane_current_command}' 2>/dev/null || :
ps -p 11005 --ppid 11005 -o pid,ppid,comm,etime,state || :
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.free,utilization.gpu --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv
stat -c '%n %s %y' verified_inputs.log run.log
tail -2 verified_inputs.log | cut -c1-160
sed -n '/^RESUME_CL1310 /,$p' run.log |grep -nE '^(RESUME_CL1310|ENTER_C|FIRST_NEW|DOWNSTREAM_C_FIRST|C_PROGRESS|F_READBACK_BOUND|C_END|C_VERIFIED|STOP |INTERRUPTED|WAIT_GPU0|Traceback)' |tail -8 |cut -c1-170
tail -2 run.log | cut -c1-160
if test -e EXIT.txt;then cat EXIT.txt;fi
for d in commits certificate/w diagnostics;do echo "$d $(ls -1 "$d" |wc -l)";done
date -Is
