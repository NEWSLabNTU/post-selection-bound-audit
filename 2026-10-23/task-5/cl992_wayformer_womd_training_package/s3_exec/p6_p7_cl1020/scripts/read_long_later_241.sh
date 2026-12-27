nvidia-smi --query-gpu=index,memory.used --format=csv
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
R=$W/rehearsal_cl1038_04/run/long
date '+%F %T %z'
echo RUNS
cat $R/RUNS.jsonl
echo FILES
find $R -name '*.jsonl' | sort
echo DECISIONS
for f in $(find $R -name 'decisions.jsonl' | sort); do echo "== $f"; tail -c 2500 $f; done
echo TMUX
tmux ls
echo PROC
ps -eo pid,lstart,args | grep rehearsal_cl1038 | grep -v grep
