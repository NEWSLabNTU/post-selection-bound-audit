nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read only: where the actions above 0.1 mm of K6b, K5 and K6a lie.  Counts only, no window names.  CPU.
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/diag_64_s07_w2 || exit 2
CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 /home/thsxw/cl820/cl823/venv/bin/python -B - <<'EOF_PY'
import json, os
from collections import Counter
for k in ('K6b', 'K5', 'K6a'):
    f = 'PROFILE_%s.json' % k
    if not os.path.exists(f):
        print('NOT_YET', k)
        continue
    d = json.load(open(f))
    over = d['over']
    w = Counter(r['window'] for r in over)
    hit = lambda name: [q['gap_mm'] for r in over for q in r['queries_above'] if q[name]]
    print('OVER_PROFILE ' + json.dumps(dict(pair=k, above_100um=len(over), above_1mm=d['above_1mm'], windows=len(w), per_window=sorted(w.values(), reverse=True)[:8],
          queries_above_100um=d['queries_above_0.1mm'], queries_above_1mm=d['queries_above_1mm'], one_query_only=sum(r['n_queries_above'] == 1 for r in over), at_most_8_queries=all(r['n_queries_above'] <= 8 for r in over),
          kept_above=len(hit('kept')), kept_max_mm=max(hit('kept') or [0]), top1_above=len(hit('top1')), top1_max_mm=max(hit('top1') or [0]),
          between_100_and_200um=sum(r['gap_mm'] < 0.2 for r in over), percentiles_mm=d['gap_percentiles_mm']), sort_keys=True))
EOF_PY
echo "== diagnosis"; cat RUN.log
grep -h '"event": "pass"' DIAG_*.out 2>/dev/null
echo READ_END
