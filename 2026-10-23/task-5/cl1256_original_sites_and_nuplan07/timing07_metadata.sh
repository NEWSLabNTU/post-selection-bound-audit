set -eu
date -Is
uname -m
nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used,utilization.gpu --format=csv,noheader
python3 -ISB - <<'PY'
from pathlib import Path
import json,time
r=Path('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261007-a0001/runs')
p,=r.glob('*/timing_rank0.jsonl')
with p.open('rb') as f:
    x=json.loads(f.readline())
    f.seek(max(0,p.stat().st_size-65536))
    y=json.loads(f.readlines()[-2])
print('07 timing epoch, batch index, monotonic end (first then penultimate)')
for z in (x,y):print(z['epoch'],z['batch_idx'],z['end_s'])
print('age_seconds',time.monotonic()-y['end_s'])
PY
date -Is
