nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only, CPU: join the neighbour table with the double-precision table; no forward, no label
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
CUDA_VISIBLE_DEVICES= /home/thsxw/cl820/cl823/venv/bin/python -B - "$G" <<'EOF_P'
import json, sys, collections
import numpy as np
G = sys.argv[1]
geo = {(r['window'], r['q'], r['order']): r for r in json.load(open(G + '/near_r1/geo/ROWS.json'))}
for s in ('06', '07'):
    c = {(r['window'], r['q'], r['order']): r for r in json.load(open(G + '/cause_r1/cause_s%s/ROWS.json' % s))}
    assert set(c) == set(geo) and len(c) == 12800
    for name, want in (('changed', True), ('unchanged', False)):
        k = [x for x in geo if (geo[x]['rows_changed'] > 0) == want]
        g64 = np.array([1000 * c[x]['gap64_m'] for x in k]); g32 = np.array([1000 * c[x]['gap32_m'] for x in k])
        print('EARLY', s, name, 'orders', len(k), 'gap64_mm max %.6g median %.3g over_0.001 %d over_1 %d' % (g64.max(), np.median(g64), (g64 > 1e-3).sum(), (g64 > 1).sum()),
              'gap32_mm max %.6g over_0.1 %d over_1 %d' % (g32.max(), (g32 > .1).sum(), (g32 > 1).sum()), 'top1 moved64', sum(not c[x]['top1_same64'] for x in k), 'kept moved64', sum(not c[x]['kept_same64'] for x in k))
        if not want and (g64 > 1e-3).any():
            bad = [x for x, v in zip(k, g64) if v > 1e-3]
            print('EARLY', s, 'exceptions by window', collections.Counter(x[0] for x in bad).most_common(8), {f: c[bad[0]].get(f) for f in sorted(c[bad[0]])})
print('ROW KEYS', sorted(next(iter(c.values()))))
EOF_P
echo EARLY_DONE
