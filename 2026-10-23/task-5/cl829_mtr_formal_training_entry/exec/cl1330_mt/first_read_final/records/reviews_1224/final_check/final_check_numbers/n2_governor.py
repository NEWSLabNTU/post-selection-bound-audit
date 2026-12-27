import re, datetime as dt
from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/dress/receipts_4')
L = re.compile(r'^(\S+ \S+) S5 ran or ready % (.*?) -> ([\d.]+) MB/s in all \| S5 since the last line: ran or ready (\d+), ran (\d+)$')
def load(n):
    out = []
    for x in (R / n).read_text('utf-8').splitlines():
        m = L.match(x)
        if m:
            t = dt.datetime.strptime(m[1], '%Y-%m-%d %H:%M:%S')
            g = [] if 'none' in m[2] else [int(v) for v in m[2].split()]
            out.append((t, g, float(m[3]), int(m[4]), int(m[5])))
        elif 'watching' in x:
            out.append((dt.datetime.strptime(x[:19], '%Y-%m-%d %H:%M:%S'), None, 3.0, None, None))
        else:
            print('other line', n, x)
    return out
def table(n, a=None, b=None):
    r = load(n)
    hold, tot, w = {}, 0, {}
    third = 0
    for (t0, g0, v0, *_), (t1, g1, v1, s, ran) in zip(r, r[1:]):
        if a and t0 < a or b and t1 > b:
            continue
        d = (t1 - t0).total_seconds()
        key = 'floor' if v0 == 3.0 else 'above'
        hold[key] = hold.get(key, 0) + d
        w[key] = w.get(key, 0) + d * s
    tot = sum(hold.values())
    print(n, a, b, 'lines', len(r), 'hours', {k: round(v / 3600, 3) for k, v in hold.items()}, 'total h %.3f' % (tot / 3600), 'S5 by state %', {k: round(w[k] / hold[k], 1) for k in hold}, 'all %.1f' % (sum(w.values()) / tot))
    return r
D = lambda s: dt.datetime.strptime('2026-12-24 ' + s, '%Y-%m-%d %H:%M:%S')
r = table('govern.log')
table('govern.log', None, D('11:37:40'))
g3 = load('govern_r3.log')
print('--- S5 01:04:43 to 01:14:45, and 01:04 to 01:34, from govern_r3.log')
for x, y in zip(g3, g3[1:]):
    if D('00:55:00') <= y[0] <= D('01:40:00'):
        print(x[0].time(), '->', y[0].time(), 'mean', y[3], 'ran', y[4], 'now', y[1], 'rate', y[2])
print('--- the last hours of govern.log, every line where one process is at 5 or less while another has 80 or more')
one = [(t.time(), g, v, s) for t, g, v, s, _ in r if g and min(g) <= 5 and max(g) >= 80]
print(len(one)); print(one[:3], one[-6:])
print('--- lines since 10:00')
for t, g, v, s, ran in r:
    if t >= D('10:00:00'):
        print(t.time(), g, v, s, ran)
# floor time split: longest stays
stay = sorted(((t1 - t0).total_seconds(), t0.time(), t1.time(), s) for (t0, g0, v0, *_), (t1, g1, v1, s, ran) in zip(r, r[1:]) if v0 == 3.0)[::-1][:20]
print('longest floor intervals', stay)
