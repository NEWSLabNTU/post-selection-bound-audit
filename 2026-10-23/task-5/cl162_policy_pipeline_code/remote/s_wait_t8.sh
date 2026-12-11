N=/home/thsxw/cl131/policy_pipeline_v1_0
for i in $(seq 1 1300); do test -e $N/t8.rc && test -e $N/logs/T8.du && break; sleep 10; done
date -Iseconds
cat $N/t8.rc
tail -22 $N/logs/T8.stderr
grep -E "Elapsed|Maximum resident|Exit status|Percent of CPU" $N/logs/T8.time
cat $N/logs/T8.du
cat $N/logs/cmp_T8.json
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
echo === end
