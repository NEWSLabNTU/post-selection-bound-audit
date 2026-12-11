date -Iseconds
N=/home/thsxw/cl131/policy_features_v0_1
cat $N/stage.rc; tail -3 $N/tests.log; tail -2 $N/run.stdout 2>/dev/null
if ps -p $(cat $N/run.pid) > /dev/null; then echo RUNNING; ps -eo pid,etime,rss,args | grep "policy_features.py" | grep -v grep | cut -c1-60; else echo NOT_RUNNING; grep -E "Elapsed|Maximum resident|Exit status" $N/run.time 2>/dev/null; fi
echo "run_stderr_bytes=$(wc -c < $N/run.stderr 2>/dev/null)"; tail -c 1500 $N/run.stderr 2>/dev/null
ls -la $N/out 2>/dev/null | cut -c30-
df -B1 --output=avail /home/thsxw/cl131 | tail -1
echo === end
