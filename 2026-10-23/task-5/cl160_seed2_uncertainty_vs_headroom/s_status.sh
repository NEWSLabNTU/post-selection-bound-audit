date -Iseconds
N=/home/thsxw/cl131/cl160_uncertainty
cat $N/stage.rc; tail -8 $N/tests.log; tail -2 $N/run.stdout 2>/dev/null
if ps -p $(cat $N/run.pid) > /dev/null; then echo RUNNING; ps -eo pid,etime,rss,args | grep "cl160_uncert.py" | grep -v grep | cut -c1-60; else echo NOT_RUNNING; grep -E "Elapsed|Maximum resident|Exit status" $N/run.time 2>/dev/null; fi
echo "run_stderr_bytes=$(wc -c < $N/run.stderr 2>/dev/null)"; tail -c 1500 $N/run.stderr 2>/dev/null
ls -la $N/out 2>/dev/null | cut -c30-
echo === end
