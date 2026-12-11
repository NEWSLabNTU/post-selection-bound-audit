W=/home/thsxw/cl131/formal_s20261008/cl167; n=0; while ps -p $(cat $W/run.pid) > /dev/null && [ $n -lt 100 ]; do sleep 15; n=$((n+1)); done
date -Iseconds
W=/home/thsxw/cl131/formal_s20261008/cl167
cat $W/stage.rc 2>/dev/null
tail -4 $W/tests.log 2>/dev/null
echo "--- t2"; cat $W/t2.json 2>/dev/null | grep -v '"reconcile_S0_top1"' ; tail -c 800 $W/t2.stderr 2>/dev/null
echo "--- t1"; if ps -p $(cat $W/run.pid) > /dev/null; then echo RUNNING; else echo NOT_RUNNING; grep -E "Elapsed|Maximum resident|Exit status" $W/t1/run.time 2>/dev/null; fi
tail -c 400 $W/t1/run.stderr 2>/dev/null | grep -v "windows, " ; head -c 600 $W/t1/run.stderr 2>/dev/null | grep cl167_wrap | cut -c1-600
cat $W/t1_compare.json 2>/dev/null
echo === end
