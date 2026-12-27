nvidia-smi --query-gpu=index,memory.used --format=csv
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1038_01/run/c
stat -c '%n %y' $R/package/step_1_pause_241.sh $R/step_1_console.txt $R/sets/s06_N2_a0 $R/waiter_s06_later/params_04_positive.json
grep moved_aside $R/s07_main_first_1_pause/events.jsonl
grep '"segment_start"' $R/waiter_s06_later/events.jsonl | sed -n 5,6p
sed -n 5,7p $R/RUNS.jsonl
stat -c '%n %y' $R/s07_main_first_1_pause/events.jsonl $R/s07_main_first_1_pause
date '+%F %T %z'
