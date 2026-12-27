nvidia-smi --query-gpu=index,memory.used --format=csv
date '+%F %T %z'
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1058_01/run
for d in fd/handover_s07_main zb/s07_later_from_ledger; do echo "== 01 $d"; ls $R/$d; tail -n 2 $R/$d/arm_console.txt; tail -n 2 $R/$d/events.jsonl | cut -c1-300; done
echo "== 01 fd start step"; tail -n 1 $R/fd/s07_main_first_2_start/events.jsonl | cut -c1-400
