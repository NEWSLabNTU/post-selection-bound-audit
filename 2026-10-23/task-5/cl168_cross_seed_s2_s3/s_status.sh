N=/home/thsxw/cl131/cl168_cross_seed
cat $N/stage.rc; tail -4 $N/tests.log
if ps -p $(cat $N/run.pid) > /dev/null; then echo RUNNING; ps -eo pid,etime,rss,args | grep "cl168_cross.py" | grep -v grep | cut -c1-60; else echo NOT_RUNNING; grep -E "Elapsed|Maximum resident|Exit status|signal" $N/run.time 2>/dev/null; fi
echo "run_stderr_bytes=$(wc -c < $N/run.stderr 2>/dev/null)"; tail -2 $N/run.stderr 2>/dev/null
ls -la $N/out 2>/dev/null | cut -c30-
echo === end
