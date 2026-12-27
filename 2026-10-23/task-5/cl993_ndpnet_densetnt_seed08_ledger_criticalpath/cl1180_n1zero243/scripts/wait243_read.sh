nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; echo "NOW $(date -Is)"; grep -v "^EXTRACTED" $J/s0/extract.log; tail -3 $J/trial/trial.log | cut -c1-200; tail -1 /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/job.log | cut -c1-160; pgrep -f 'start60\.py' | tr '\n' ' '
