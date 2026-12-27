nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/order_cases_r1 || exit 2
sha256sum SPREAD_s06.json SPREAD_s07.json CASES_s06.json CASES_s07.json
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'EOP'
import json
for s in ('06', '07'):
    d = json.load(open('SPREAD_s%s.json' % s))
    print('SPREAD', s, json.dumps({k: v for k, v in d.items() if not isinstance(v, (list, dict)) or len(json.dumps(v)) < 400}, sort_keys=True))
    c = json.load(open('CASES_s%s.json' % s))
    rows = c['cases'] if 'cases' in c else c['rows']
    sw = [r for r in rows if r['switched']]
    gaps = [r['p_before'][0] - r['p_before'][1] for r in sw]
    print('SWITCHES', s, json.dumps(dict(orders=len(sw), actions=len({(r['window'], r['q']) for r in sw}), windows=len({r['window'] for r in sw}), kinds=sorted({r['q'] <= 31 and r['q'] >= 1 for r in sw}),
        scored_mean_min=round(min(r['scored_mean_mm'] for r in sw), 4), scored_mean_max=round(max(r['scored_mean_mm'] for r in sw), 4), scored_end_max=round(max(r['scored_end_mm'] for r in sw), 1),
        gap_min=round(min(gaps), 6), gap_max=round(max(gaps), 6)), sort_keys=True))
EOP
echo SPREAD_END
