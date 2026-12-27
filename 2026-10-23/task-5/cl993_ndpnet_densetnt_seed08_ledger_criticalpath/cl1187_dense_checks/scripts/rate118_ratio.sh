nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# Read only: time per forward of the main rewrite against the same window's time per forward in the zero-amplitude N1 run of 12-13 (same card set-up, two processes a card), so that hard and easy windows do not count. Median per three minutes.
date -Is; nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import glob, json, time, collections, statistics as st
base = {}
for p in glob.glob('/home/thsxw/dense_n1zero118_20261213/runs/20261006_s*/timing.jsonl'):
    for x in open(p):
        r = json.loads(x)
        if r['arm'] == 'N1_0' and r['forwards']: base[r['window_id']] = r
b = collections.defaultdict(list)
for p in glob.glob('/home/thsxw/dense_main118_20261214/runs/20261006_s*/timing.jsonl'):
    w = {}
    for x in open(p):
        try: r = json.loads(x)
        except ValueError: continue
        if r['arm'] == 'window_setup':
            m, q = w.get(r['window_id']), base.get(r['window_id'])
            if m and q: b[int(r['time'] // 180)].append([(m[k] / m['forwards']) / (q[k] / q['forwards']) for k in ('wall', 'model', 'input')])
        else: w[r['window_id']] = r
t0 = time.mktime(time.strptime('2026-12-14 13:30', '%Y-%m-%d %H:%M'))
for k in sorted(b):
    if k * 180 >= t0: print(time.strftime('%H:%M', time.localtime(k * 180)), 'windows', len(b[k]), 'ratio to N1 run: wall %.3f model %.3f input %.3f' % tuple(st.median(v[i] for v in b[k]) for i in range(3)))
PY
grep ' STEP ' /home/thsxw/dense_checks118_20261214/job.log | tail -4 | cut -c1-160; cat /home/thsxw/dense_checks118_20261214/WORKERS
