nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only: seconds per S0 forward on 243 against 118 (COST.json), by window, from timing.jsonl of the repeat
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; CUDA_VISIBLE_DEVICES= $A/venv/bin/python -B - <<'PY'
import json, numpy as np
from pathlib import Path
R = Path('/mnt/disk1/thsxw/cl1167_ndpnet_repeat243/runs'); c = json.loads(Path('/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/shards/COST.json').read_text())
for d in ('a_20261006_p1_t1', 'a_20261006_p2_t1', 'a_20261007_p1_t1'):
    t = [json.loads(x) for x in (R / d / 'timing.jsonl').read_text().splitlines()]; a = {x['window_id']: x for x in t if x['arm'] == 'S0_0'}; s = {x['window_id']: x for x in t if x['arm'] == 'window_setup'}; w = [k for k in s if a[k]['position'] > 0]
    f = {k: a[k]['input'] + a[k]['model'] for k in w}; W = sum(c[k][0] * f[k] for k in w) / sum(c[k][0] * c[k][1] for k in w)
    print('RATE_S0', d, 'windows', len(w), 'mean_ms input', round(1e3 * np.mean([a[k]['input'] for k in w]), 2), 'model', round(1e3 * np.mean([a[k]['model'] for k in w]), 2), 'median forward ms', round(1e3 * float(np.median(list(f.values()))), 2), '118 median', round(1e3 * float(np.median([c[k][1] for k in w])), 2), 'draw_weighted_ratio_243_to_118', round(W, 3), 'setup_s', round(np.mean([s[k]['setup'] for k in w]), 4), 'commit_s', round(np.mean([a[k]['commit'] for k in w]), 4))
PY
tail -22 $J/tests/t02/test_runner.txt | tail -14; tail -4 $J/tests/t01.log; grep -v "^EXTRACTED" $J/s0/extract.log; tail -1 /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/job.log | cut -c1-120; pgrep -af start60.py | cut -c1-120; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; date -Is
