# read-only: state for the first return of CL1028 r2 section 5.1
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
date '+%F %T %z'
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
echo "== tmux"; tmux ls
echo "== memtest"; ps -eo pid,ppid,user:20,etimes,args | grep '[m]emtest_b128'
ls -l --time-style=full-iso $R/memtest_b128 $R/memtest_b128.console.txt
cat $R/memtest_b128/RESULTS.jsonl
for w in waiter_s06 waiter_s06_x handover_s06; do echo "== $w/events.jsonl"; cat $R/$w/events.jsonl; done
echo "== RELEASE"; ls -l --time-style=full-iso $R/RELEASE; sha256sum $R/RELEASE/*
date '+%F %T %z'
