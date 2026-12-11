date -Iseconds
N=/home/thsxw/cl131/policy_pipeline_v1_0
cat $N/t8.rc 2>/dev/null || echo "no t8.rc"
ps -p $(cat $N/t8.pid) > /dev/null && echo RUNNING || echo NOT_RUNNING
tail -25 $N/logs/T8.stderr
grep -E "Elapsed|Maximum resident|Exit status" $N/logs/T8.time 2>/dev/null
cat $N/logs/T8.du 2>/dev/null
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
echo === end
