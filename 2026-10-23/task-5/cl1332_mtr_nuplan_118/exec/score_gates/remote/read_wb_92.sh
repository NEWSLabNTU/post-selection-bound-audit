nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
date -Is
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2 || exit 2
sha256sum writeback_r1/s07/ROWS.jsonl writeback_r2/s07/ROWS.jsonl
nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B - <<'EOP'
import json, statistics as S
out = []
for run in ('r1', 'r2'):
    per, n = {}, 0
    for line in open('writeback_%s/s07/ROWS.jsonl' % run):
        x = json.loads(line)
        if x['kind'] != 2: continue
        n += 1
        p = per.setdefault(x['window'], [0.0, 0.0, 0]); same = x['top1_same']; v = x.get('scored_mean_mm')
        if v is None: p = None; break
        p[0] = max(p[0], v); p[1] = max(p[1], v if same else 0.0); p[2] += not same
    if p is None:
        print('RUN', run, 'has no scored column'); continue
    a = [p[1] for p in per.values() if p[2] == 0]; b = [p for p in per.values() if p[2]]
    d = dict(replacements=n, windows=len(per), windows_without_switch=len(a), max_mm=max(a), median_mm=S.median(a), over_1mm=sum(v > 1 for v in a), over_1mm_max5=sorted(a)[-5:],
             windows_with_switch=len(b), switch_windows=[dict(switched=p[2], max_all_mm=round(p[0], 4), max_rest_mm=round(p[1], 4)) for p in sorted(b, reverse=True)], median_rest_all100_mm=S.median([p[1] for p in per.values()]))
    print('RUN', run, json.dumps(d, sort_keys=True)); out.append(d)
print('SAME', len(out) == 2 and out[0] == out[1])
EOP
echo WB92_END
