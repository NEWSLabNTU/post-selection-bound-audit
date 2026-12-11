date -Iseconds
N=/home/thsxw/cl131/cl152_desc
cat $N/stage.rc
tail -5 $N/tests.log
echo "--- preflight"; cat $N/PREFLIGHT.json 2>/dev/null; wc -c < $N/preflight.stderr 2>/dev/null; tail -c 1500 $N/preflight.stderr 2>/dev/null
echo "--- run"
if ps -p $(cat $N/run.pid) > /dev/null; then echo RUNNING; ps -eo pid,etime,rss,args | grep "cl152_desc.py" | grep -v grep | cut -c1-60; else echo NOT_RUNNING; grep -E "Elapsed|Maximum resident|Exit status|signal" $N/run.time 2>/dev/null; fi
echo "run_stderr_bytes=$(wc -c < $N/run.stderr 2>/dev/null)"; tail -c 600 $N/run.stderr 2>/dev/null | grep -v "^\[cl152\] [0-9]* windows" ; tail -1 $N/run.stderr 2>/dev/null
ls -la $N/out 2>/dev/null | cut -c30-
echo === end
