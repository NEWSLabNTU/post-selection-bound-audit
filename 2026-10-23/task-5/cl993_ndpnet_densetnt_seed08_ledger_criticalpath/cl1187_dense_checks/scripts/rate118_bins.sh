nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# Read only: forwards per second of the main rewrite in bins of two minutes, from the time stamps in its timing files.
date -Is; cat /home/thsxw/dense_checks118_20261214/WORKERS; nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import glob, json, time, collections
b = collections.Counter(); T = time.mktime(time.strptime('2026-12-14 13:30', '%Y-%m-%d %H:%M')); now = time.time()
for p in glob.glob('/home/thsxw/dense_main118_20261214/runs/*_s*/timing.jsonl'):
    n, rows = 0, []
    for x in open(p):
        try: r = json.loads(x)
        except ValueError: continue
        if r['arm'] == 'window_setup': rows.append((r['time'], n)); n = 0
        else: n += r['forwards']
    last = None
    for t, n in rows:
        if last:  # spread the window's forwards over its own time
            a = last
            while a < t:
                e = min(t, (a // 120 + 1) * 120); b[int(a // 120)] += n * (e - a) / (t - last); a = e
        last = t
for k in sorted(b):
    if k * 120 >= T and (k + 1) * 120 < now - 60: print(time.strftime('%H:%M', time.localtime(k * 120)), 'forwards per s', round(b[k] / 120, 1))
PY
ps -u thsxw -o pid,ni,pcpu,etimes,args --sort=-pcpu | grep -v 'ps -u' | head -24 | cut -c1-170; lscpu | grep -i 'model name\|per core\|socket'; grep -i 'throttl' /proc/stat | head -1; grep MHz /proc/cpuinfo | awk '{s+=$4} END {print "mean MHz", s/NR}'
