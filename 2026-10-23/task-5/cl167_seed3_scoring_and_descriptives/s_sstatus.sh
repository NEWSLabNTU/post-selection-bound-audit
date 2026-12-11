nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
N=/home/thsxw/cl131/formal_s20261008/cl167/scoring
if ps -p $(cat $N/run.pid) > /dev/null; then echo RUNNING; ps -eo pid,etime,rss,args | grep "cl131.scoring --ledger" | grep -v grep | cut -c1-40; else echo NOT_RUNNING; cat $N/scoring.rc; grep -E "Elapsed|Maximum resident|Exit status|signal" $N/scoring.time; fi
echo "stderr_bytes=$(wc -c < $N/scoring.stderr)"; tail -c 1500 $N/scoring.stderr
ls -la $N/out 2>/dev/null | cut -c30-
echo === end
