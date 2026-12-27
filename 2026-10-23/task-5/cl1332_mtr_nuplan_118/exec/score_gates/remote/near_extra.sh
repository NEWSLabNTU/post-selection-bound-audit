nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only, CPU: how the top-1 trajectory of an action moves with the object order, by window and action; the same rows the judgement used
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
CUDA_VISIBLE_DEVICES= /home/thsxw/cl820/cl823/venv/bin/python -B - "$G" <<'EOF_P'
import json, sys, collections
import numpy as np
G = sys.argv[1]
geo = json.load(open(G + '/near_r1/geo/ROWS.json'))
print('TIES_BY_KIND', json.dumps(dict(native_actions=sum(r['q'] == 0 for r in geo) // 4, native_with_change=len({r['window'] for r in geo if r['q'] == 0 and r['rows_changed']}), windows_with_any_boundary_tie=len({r['window'] for r in geo if r['boundary_ties']}), windows=len({r['window'] for r in geo})), sort_keys=True))
for s in ('06', '07'):
    f = json.load(open(G + '/near_r1/f2_s%s/ROWS.json' % s))
    act = collections.defaultdict(list)
    for r in f:
        act[r['window'], r['q']].append(1000 * r['32']['top1_mean_m'])
    worst = np.array([max(v) for v in act.values()])
    sw = [1000 * r['32']['top1_mean_m'] for r in f if not r['32']['top1_same']]
    win = collections.defaultdict(float)
    for (w, q), v in act.items():
        win[w] = max(win[w], max(v))
    print('TOP1', s, json.dumps(dict(actions=len(worst), worst_order_mean_shift_mm=dict(median=float(np.median(worst)), p90=float(np.quantile(worst, .9)), p99=float(np.quantile(worst, .99)), max=float(worst.max()), over_1=int((worst > 1).sum()), over_10=int((worst > 10).sum())),
          windows_over_1=sum(v > 1 for v in win.values()), top1_switch_orders=len(sw), native_worst_mm=float(max(max(v) for (w, q), v in act.items() if q == 0)), native_over_1=sum(max(v) > 1 for (w, q), v in act.items() if q == 0)), sort_keys=True))
EOF_P
echo EXTRA_DONE
