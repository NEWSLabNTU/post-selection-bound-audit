date -Iseconds
tail -6 /home/thsxw/cl131/policy_pipeline_v1_0/logs/T8.stderr
wc -l /home/thsxw/cl131/policy_pipeline_v1_0/runs/T8_planted_gpu1/fits.jsonl 2>/dev/null
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
for r in planted_r noise_r planted_r_shuf2; do tail -1 /home/thsxw/cl131/policy_pipeline_v1_0/logs/$r.stderr; done
uptime
echo === end
