nvidia-smi --query-gpu=index,memory.used --format=csv
date '+%F %T %z'
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1055_04
grep -v "nothing" $R/console.txt
echo "== names after one failure and a sealed second run (03, scene ra)"
Q=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1055_03/run/ra
( cd $Q && find sets/s06_reference_xy30* waiter_s06_x* handover_s06 handover_s06.failed_1 RELEASE s06_rearm_segment_1 -type f | sort )
echo "== events of the step"; cut -c1-420 $Q/s06_rearm_segment_1/events.jsonl
echo "== last line of the kept console"; tail -n 1 $Q/waiter_s06_x.failed_1/console_00_reference.txt
echo "== kept hand-over"; tail -n 1 $Q/handover_s06.failed_1/events.jsonl
tmux ls -F '#{session_name}' | grep '^c55'; echo "sessions left above, none if empty"
