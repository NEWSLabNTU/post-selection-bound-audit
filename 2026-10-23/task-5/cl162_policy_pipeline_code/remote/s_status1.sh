date -Iseconds
N=/home/thsxw/cl131/policy_pipeline_v1_0
cat $N/stage1.rc; tail -5 $N/logs/tests.log; tail -3 $N/logs/features.stdout 2>/dev/null; tail -3 $N/logs/features.stderr 2>/dev/null
ps -p $(cat $N/stage1.pid) > /dev/null && echo RUNNING || echo NOT_RUNNING
cat $N/logs/probe.json 2>/dev/null; tail -3 $N/logs/probe.log 2>/dev/null
cat $N/features/CHECKS.json 2>/dev/null | head -60
grep -E "Elapsed|Maximum resident" $N/logs/features.time $N/logs/probe.time 2>/dev/null
echo === end
