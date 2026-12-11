N=/home/thsxw/cl131/cl189_wrappers
cat $N/stage.rc; tail -3 $N/tests.log
if ps -p $(cat $N/run.pid) > /dev/null; then echo RUNNING; else echo NOT_RUNNING; grep -E "Elapsed|Maximum resident|Exit status" $N/real.time 2>/dev/null; fi
cat $N/real.stdout 2>/dev/null; echo "stderr_bytes=$(wc -c < $N/real.stderr 2>/dev/null)"; tail -5 $N/real.stderr 2>/dev/null
for f in $N/real/logs/*.stderr; do echo "== $f"; tail -2 $f; done
echo === end
