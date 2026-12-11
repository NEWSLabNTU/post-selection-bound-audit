N=/home/thsxw/cl131/policy_pipeline_v1_0
for i in $(seq 1 120); do ps -p $(cat $N/stage1.pid) > /dev/null || break; sleep 15; done
date -Iseconds
cat $N/stage1.rc; tail -3 $N/logs/features.stderr; cat $N/logs/probe.json; tail -5 $N/logs/probe.log
cat $N/features/CHECKS.json
grep -E "Elapsed|Maximum resident" $N/logs/features.time $N/logs/probe.time
cat $N/logs/labels_*.log
ls -la $N/features $N/labels/*
echo === end
