nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# Read only: the pause test. Time per forward of the main rewrite, as a ratio to the same window in the zero-amplitude N1 run of 12-13, for windows that lay wholly inside an interval with my check processes paused or running.
date -Is; cat /home/thsxw/dense_checks118_20261214/probe.log; nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import glob, json, statistics as st
base = {}
for p in glob.glob('/home/thsxw/dense_n1zero118_20261213/runs/20261006_s*/timing.jsonl'):
    for x in open(p):
        r = json.loads(x)
        if r['arm'] == 'N1_0' and r['forwards']: base[r['window_id']] = r
L = [x.split()[:2] for x in open('/home/thsxw/dense_checks118_20261214/probe.log')]; I = [(int(a[0]), int(b[0]), a[1]) for a, b in zip(L, L[1:])]
I = [(a, b, k) for a, b, k in I if b - a > 60]; t0 = I[0][0]; got = {i: [] for i in range(-2, len(I))}; I2 = {-2: (t0 - 360, t0 - 180, 'before'), -1: (t0 - 180, t0, 'before')} | dict(enumerate(I))
for p in glob.glob('/home/thsxw/dense_main118_20261214/runs/20261006_s*/timing.jsonl'):
    w, last = {}, None
    for x in open(p):
        try: r = json.loads(x)
        except ValueError: continue
        if r['arm'] != 'window_setup': w[r['window_id']] = r; continue
        m, q = w.get(r['window_id']), base.get(r['window_id'])
        if m and q:
            e, b = r['time'], r['time'] - r['setup'] - m['wall']
            for i, (lo, hi, k) in I2.items():
                if lo + 3 <= b and e <= hi: got[i].append((m['wall'] / m['forwards'] / (q['wall'] / q['forwards']), m['forwards'], m['wall'], q['wall'] / q['forwards']))
allk = {}
for i, (lo, hi, k) in sorted(I2.items()):
    v = got[i]
    if v: print(k, 'windows', len(v), 'median %.3f' % st.median(x[0] for x in v), 'weighted %.3f' % (sum(x[2] for x in v) / sum(x[1] * x[3] for x in v))); allk.setdefault(k, []).extend(v)
for k, v in allk.items(): print('ALL', k, 'windows', len(v), 'median %.3f' % st.median(x[0] for x in v), 'weighted %.3f' % (sum(x[2] for x in v) / sum(x[1] * x[3] for x in v)))
PY
ps -u thsxw -o stat,args | grep 'n0_checks_r6' | grep -v grep | cut -c1-3 | sort | uniq -c; tmux ls; ps -eo user,pcpu,args --sort=-pcpu --no-headers | head -22 | cut -c1-110; cat /home/thsxw/dense_checks118_20261214/WORKERS; tail -3 /home/thsxw/dense_checks118_20261214/job.log | cut -c1-200; grep -c MISMATCH /home/thsxw/dense_checks118_20261214/job.log; tail -4 /home/thsxw/dense_main118_20261214/job.log | cut -c1-200
