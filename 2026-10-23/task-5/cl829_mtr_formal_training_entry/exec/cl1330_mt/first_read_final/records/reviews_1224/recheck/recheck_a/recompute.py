import json, re, sys, datetime as dt
from pathlib import Path
R = Path(sys.argv[1])
x = {s: json.loads((R / ('PRELABEL_%d.json' % s)).read_bytes()) for s in (20261006, 20261007, 20261008)}
print('keys', sorted(x[20261006]))
def shape(o):
    return {k: shape(v) for k, v in o.items()} if isinstance(o, dict) else type(o).__name__
print(shape(x[20261006]))
for s, p in x.items():
    a = p['apart_mm']; n = a['threshold_N6']
    print(s, {k: '%.3e' % v for k, v in a.items()}, 'feature %.3e' % p['apart_feature'])
    print('   N6 m %.4e mm %.4e per frame mm %.4e ; 1e-7/N6 %.1f' % (n, n * 1e3, n * 1e3 / 30, 1e-7 / n))
rest = max(v for p in x.values() for k, v in p['apart_mm'].items() if k != 'threshold_N6')
print('largest mm others %.3e' % rest, '1e-9/that', 1e-9 / rest)
pk = [json.loads((R / ('EXIT_prelabel_%d_01.json' % s)).read_bytes())['peak_mb'] for s in x]
print('peak MiB', pk, 'GB', [round(q * 1.048576 / 1000, 3) for q in pk], 'sum MiB', sum(pk), 'GB', sum(pk) * 1.048576 / 1000)
# S5
t, rows = None, []
for z in (R / 'govern.log').read_text('utf-8').splitlines():
    m = re.match(r'(\S+ \S+) S5 ran or ready % (.+?) -> ([\d.]+) MB/s.*?ran or ready (\d+), ran', z)
    at = dt.datetime.fromisoformat(z[:19])
    if m:
        rows.append((t, at, prev, int(m[4]), m[2]))
        prev = float(m[3])
    elif 'start at' in z:
        prev = float(re.search(r'start at ([\d.]+)', z)[1])
    else:
        print('other line', z[:200])
    t = at
def mean(sel):
    w = sum((b - a).total_seconds() for a, b, *_ in sel)
    return round(w / 3600, 3), round(sum((b - a).total_seconds() * v for a, b, _, v, _ in sel) / w, 2)
cut = dt.datetime(2026, 12, 24, 10, 37, 48)
print('all', mean(rows), 'floor', mean([r for r in rows if r[2] == 3.0]), 'at 110', mean([r for r in rows if r[2] == 110.0]))
e = [r for r in rows if r[1] <= cut]
print('without last hour: all', mean(e), 'floor', mean([r for r in e if r[2] == 3.0]))
print('last', mean([r for r in rows if r[0] >= cut]))
for r in rows[-12:]:
    print(r[0], r[1], r[2], r[3], r[4])
