sleep 540
date -Iseconds
tail -4 /home/thsxw/cl131/policy_pipeline_v1_0/logs/T8.stderr
python3 - <<EOF
import json
rows=[json.loads(l) for l in open("/home/thsxw/cl131/policy_pipeline_v1_0/runs/T8_planted_gpu1/fits.jsonl")] if False else []
EOF
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
ps -eo pid,etime,pcpu,rss,args | grep "cl162.run_pipeline" | grep -v grep | cut -c1-110
echo === end
