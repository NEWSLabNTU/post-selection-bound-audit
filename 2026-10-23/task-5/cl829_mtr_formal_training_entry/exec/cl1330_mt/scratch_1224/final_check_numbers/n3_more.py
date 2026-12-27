import re, json, datetime as dt
from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/dress/receipts_4')
L = re.compile(r'^(\S+ \S+) S5 ran or ready % (.*?) -> ([\d.]+) MB/s in all \| S5 since the last line: ran or ready (\d+), ran (\d+)$')
rows = []
for x in (R / 'govern.log').read_text('utf-8').splitlines():
    m = L.match(x)
    if m:
        rows.append((dt.datetime.strptime(m[1], '%Y-%m-%d %H:%M:%S'), [] if 'none' in m[2] else [int(v) for v in m[2].split()], float(m[3]), int(m[4])))
    elif 'watching' in x:
        rows.append((dt.datetime.strptime(x[:19], '%Y-%m-%d %H:%M:%S'), None, 3.0, None))
D = lambda s: dt.datetime.strptime('2026-12-24 ' + s, '%Y-%m-%d %H:%M:%S')
def share(keep):
    t = w = 0
    for a, b in zip(rows, rows[1:]):
        if keep(a, b):
            d = (b[0] - a[0]).total_seconds(); t += d; w += d * b[3]
    return round(t / 3600, 3), round(w / t, 2) if t else None
print('states written', sorted({r[2] for r in rows}))
print('floor 3.0', share(lambda a, b: a[2] == 3.0))
print('top 110', share(lambda a, b: a[2] == 110.0))
print('between', share(lambda a, b: a[2] not in (3.0, 110.0)))
print('all', share(lambda a, b: True))
last = D('10:37:48')
print('from 10:37:48 on', share(lambda a, b: a[0] >= last), 'floor before it', share(lambda a, b: a[2] == 3.0 and a[0] < last), 'all before it', share(lambda a, b: a[0] < last))
# what the two others had if the middle one had nothing
t = w = 0
for a, b in zip(rows, rows[1:]):
    if a[0] >= D('10:47:49'):
        d = (b[0] - a[0]).total_seconds(); t += d; w += d * b[3] * 1.5
print('10:47:49 to 11:37:40: mean of the two others if the second stood at nought all the time %.1f' % (w / t), 'hours %.2f' % (t / 3600))
# bytes that the brake let through at most
T = 0
print('GB let through at most on the floor: %.0f' % (3 * share(lambda a, b: a[2] == 3.0)[0] * 3.6))
P = {s: json.loads((R / ('PRELABEL_%d.json' % s)).read_text()) for s in (20261006, 20261007, 20261008)}
A = {p.name[9:-5]: json.loads(p.read_text()) for p in R.glob('ACCEPTED_0*.json')}
total = sum(p['bytes'] for p in P.values())
print('--- estimate')
v = 94e6
for s, y in ((20261007, '07'), (20261008, '08')):
    F, C, O, OC = (A[y + k]['bytes'] for k in ('_F', '_C', '_O', '_O_CERT'))
    b = P[s]['bytes']
    first = F + O + C + OC
    twice = 3 * F + 2 * C + 2 * O + 2 * OC
    print(s, 'F %.2f C %.2f O %.2f O_CERT %.2f' % (F / 1e9, C / 1e9, O / 1e9, OC / 1e9), 'first pass %.2f' % (first / 1e9), 'nine passes %.2f' % (twice / 1e9), 'other than ledgers (npz, lists, tables) %.2f' % ((b - twice) / 1e9),
          'all less first pass %.2f' % ((b - first) / 1e9), 'of it ledgers %.2f' % ((twice - first) / 1e9))
    one = (b - first) / v
    print('  one seed: reading %.1f min + 26 = %.1f min' % (one / 60, one / 60 + 26))
c = [1550, 1533, 1494]; p = [2439, 2439, 2451]
pre = total / v
seed = [(P[s]['bytes'] - 115.29e9) / v for s in P]
print('label-free pass, three at once at 94 in all: %.2f h reading, + %.2f h = %.2f h' % (pre / 3600, max(p) / 3600, (pre + max(p)) / 3600))
print('seeds', ['%.2f h' % ((a + b) / 3600) for a, b in zip(seed, c)])
whole = pre + max(p) + sum(seed) + sum(c) + 32
print('whole %.2f h; 06 done after %.2f h' % (whole / 3600, (pre + max(p) + seed[0] + c[0]) / 3600))
ov = max(pre, max(p)) + sum(max(a, b) for a, b in zip(seed, c))
print('if reading and arithmetic of the three overlap fully in the first pass: %.2f' % ((max(pre, max(p)) + sum(seed) + sum(c)) / 3600))
for w_ in (44e6, 100e6, 130e6):
    print('at %.0f MB/s' % (w_ / 1e6), 'whole %.2f h' % ((total / w_ + max(p) + sum(x * v / w_ for x in seed) + sum(c)) / 3600))
print('26 min?', [round(x / 60, 1) for x in c], '41 min?', [round(x / 60, 1) for x in p])
print('--- the dress run: read %.2f h, wall %.2f h' % (max(x['read_seconds'] for x in P.values()) / 3600, max(x['seconds'] for x in P.values()) / 3600))
for s, x in P.items():
    print(s, 'reading call h %.2f' % (x['read_seconds'] / 3600), 'rest h %.2f' % ((x['seconds'] - x['read_seconds']) / 3600))
M = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w/run41/v2/plain_13/root/admin')
print('--- made-up run: PRELABEL and HANDED')
for s in P:
    a, b = (json.loads((M / ('%s_%d.json' % (k, s))).read_text()) for k in ('PRELABEL', 'HANDED'))
    print(s, 'files', a['files'], b['files'], a['files'] - b['files'], 'bytes', a['bytes'], b['bytes'], a['bytes'] - b['bytes'], 'share %.4f' % (b['bytes'] / a['bytes']))
