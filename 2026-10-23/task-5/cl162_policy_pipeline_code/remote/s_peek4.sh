sleep 1200
date -Iseconds
tail -5 /home/thsxw/cl131/policy_pipeline_v1_0/logs/T8.stderr
for r in planted_r noise_r planted_r_shuf2; do tail -2 /home/thsxw/cl131/policy_pipeline_v1_0/logs/$r.stderr; done
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo === end
