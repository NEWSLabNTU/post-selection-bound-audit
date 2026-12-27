nvidia-smi --query-gpu=index,memory.used --format=csv
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1038_04
cat $R/console.txt
echo RUNS
cat $R/run/long/RUNS.jsonl
grep -h . $R/run/long/s07_main_first_*/events.jsonl
date '+%F %T %z'
