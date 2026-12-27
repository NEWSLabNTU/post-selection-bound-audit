nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: how the over-line orders spread over windows and actions, seeds 06 and 07.  Counts only.
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'EOF_P'
import collections, hashlib, json
import numpy as np
W = {}
for s in ('06', '07'):
    raw = open('b10_s%s/DETAIL.json' % s, 'rb').read()
    rows = [r for r in json.loads(raw)['rows'] if r['informative']]
    x = np.array([r['max_xy_m'] for r in rows]) * 1000
    w = collections.Counter(r['window'] for r in rows if r['max_xy_m'] > 1e-3)
    a = {(r['window'], r['q']) for r in rows if r['max_xy_m'] > 1e-3}
    top = [r for r in rows if not r['top1_same']]
    kept = [r for r in rows if not r['kept_same']]
    W[s] = {(r['window'], r['q'], r['order']): r['max_xy_m'] for r in rows}
    print('SHAPE', s, hashlib.sha256(raw).hexdigest(), json.dumps(dict(orders=len(rows), windows_over_1mm=len(w), per_window=sorted(w.values(), reverse=True)[:12], actions_over_1mm=len(a), actions=len({(r['window'], r['q']) for r in rows}),
          quantiles_mm={q: round(float(np.quantile(x, q)), 5) for q in (0.5, 0.65, 0.69, 0.75, 0.9, 0.99)}, top1_windows=len({r['window'] for r in top}), top1_actions=len({(r['window'], r['q']) for r in top}),
          kept_windows=len({r['window'] for r in kept}), max_p=max(r['max_probability'] for r in rows)), sort_keys=True))
print('BOTH over 1 mm in the two seeds', sum(1 for k in W['06'] if W['06'][k] > 1e-3 and W['07'].get(k, 0) > 1e-3))
EOF_P
echo SHAPE_DONE
