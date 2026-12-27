nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /home/thsxw/cl829_mtr_apply/run_01/world/runs
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python - <<'EOP'
import json
print(json.load(open('good/failure.json'))['trace'][-2500:])
EOP
cat good/events.jsonl; tail -c 600 good/stderr.txt; du -sh ../../world
