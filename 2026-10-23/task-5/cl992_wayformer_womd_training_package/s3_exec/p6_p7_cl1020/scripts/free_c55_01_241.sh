# rehearsal_cl1055_01 only: the two stand-in waiters left by scenes ra and rd see a free stand-in card, run their stand-ins (CPU) and end.  No signal, nothing deleted.
nvidia-smi --query-gpu=index,memory.used --format=csv
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1055_01/run
for t in ra rd; do ls $R/$t/RELEASE; tail -n 1 $R/$t/waiter_s06_later/events.jsonl | cut -c1-300; : > $R/$t/others.txt; done
sleep 60
for t in ra rd; do cat $R/$t/waiter_s06_later/EXIT.json; grep -h launched $R/$t/s06_rearm_segment_1/events.jsonl | cut -c1-200; tail -n 1 $R/$t/s06_rearm_segment_1/events.jsonl; done
tmux ls -F '#{session_name}' | grep '^c55' ; date '+%F %T %z'
