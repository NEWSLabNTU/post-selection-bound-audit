nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
DD=/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007
WD=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1
cat $DD/job/terminal.json < /dev/null; echo
echo "== stderr tail"; tail -n 15 $DD/logs/formal-s20261007-v1.stderr < /dev/null
echo "== runs"; find $WD/runs -maxdepth 2 < /dev/null | head; R=$(ls -d $WD/runs/*/ | head -1); ls -la $R < /dev/null
S=$(ls $R/step_log_rank0.jsonl 2>/dev/null); [ -n "$S" ] && { wc -l < $S; head -c 600 $S; echo; tail -n 2 $S; }
ls $R | grep -i -E "record|event" ; tail -n 4 $R/run_events.jsonl 2>/dev/null
echo === end
