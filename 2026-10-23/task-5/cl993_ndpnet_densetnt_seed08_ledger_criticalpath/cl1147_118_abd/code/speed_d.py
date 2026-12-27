"""CL1147 item D: zero N1 forwards per second on one card with 1, 2 and 3 processes. CPU, read-only on the runs, no labels.
Usage: python -B speed_d.py <job folder> <out.json, new>
Per process the forwards done by time t come from timing.jsonl (end time and forwards of each window, linear in between).
  together  forwards of all k processes per second while all k are working: from the latest first-window end to the earliest last-window end
  whole     all forwards over the whole time, from the start of the first window of the first process to the last window of the last one;
            loading the model before the first window is not in it (the log has the run start times)
Also the card's mean utilisation and largest memory from the 10 s samples, and whether each process's rows equal the 12-11 rows.
Check: each process holds 53,723 rows; a process with another number ends this script with code 2,
and so does a common working time of all k processes under 60 s.
"""
import json, re, sys
from pathlib import Path

J = Path(sys.argv[1]); res = {}
code = 0


def curve(run):
    t, c, n, w = [], [], 0, {}
    for x in map(json.loads, (run / 'timing.jsonl').read_text().splitlines()):
        if x['arm'] == 'N1_0':
            w[x['window_id']] = (x['forwards'], x['wall'])
        else:
            f, wall = w[x['window_id']]
            if not t:
                t.append(x['time'] - wall - x['setup']); c.append(0)
            n += f; t.append(x['time']); c.append(n)
    return t, c


def at(t, c, when):
    for i in range(1, len(t)):
        if when <= t[i]:
            return c[i - 1] + (c[i] - c[i - 1]) * (when - t[i - 1]) / (t[i] - t[i - 1])
    return c[-1]


for k in (1, 2, 3):
    runs = [J / f'runs/d_k{k}_p{i}' for i in range(1, k + 1)]; cur = [curve(r) for r in runs]; checks = [json.loads((J / f'checks/d_k{k}_p{i}.json').read_text()) for i in range(1, k + 1)]
    rows = [json.loads((r / 'receipt.json').read_text())['arms']['N1_0']['rows'] for r in runs]
    if any(n != 53723 for n in rows) or any(c['key_mismatch'] or c['extra_windows'] for c in checks):
        code = 2
    a, b = max(t[1] for t, _ in cur), min(t[-1] for t, _ in cur)
    if b - a < 60:
        print('SPEED processes were not at work together for 60 s', k, round(b - a, 1)); sys.exit(2)
    each = [(at(t, c, b) - at(t, c, a)) / (b - a) for t, c in cur]
    s = [re.match(r'(\d+) (\d+) %, (\d+) MiB, ([\d.]+) W', x) for x in (J / f'checks/d_k{k}.samples').read_text().splitlines()]; s = [m for m in s if m and a <= int(m[1]) <= b]
    res[k] = dict(rows=rows, together_per_s=round(sum(each), 2), each_per_s=[round(x, 2) for x in each], together_seconds=round(b - a, 1),
                  whole_per_s=round(sum(rows) / (max(t[-1] for t, _ in cur) - min(t[0] for t, _ in cur)), 2),
                  util_mean=round(sum(int(m[2]) for m in s) / len(s), 1) if s else None, mem_max_MiB=max(int(m[3]) for m in s) if s else None, samples=len(s),
                  rows_bitwise_equal_12_11=[c['bitwise_equal'] for c in checks])
for k in (2, 3):
    res[k]['ratio_to_one'] = round(res[k]['together_per_s'] / res[1]['together_per_s'], 3)
with Path(sys.argv[2]).open('x') as f:
    f.write(json.dumps(res, indent=1))
print('SPEED', json.dumps(res), flush=True)
sys.exit(code)
