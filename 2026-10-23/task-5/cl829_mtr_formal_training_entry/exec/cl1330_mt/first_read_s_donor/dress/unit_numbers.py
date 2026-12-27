"""Numbers added after the last check of the delivery, from the unpacked files of the label-free pass: the N6 threshold with its unit (metres, summed over 30 frames), memory in GB,
what the 182 GB are, and S5 without the hour in which one of its processes used no processor. Usage: unit_numbers.py <folder>"""
import json, re, sys
from datetime import datetime
from pathlib import Path
O = Path(sys.argv[1]); J = lambda n: json.loads((O / n).read_text('utf-8')); SEEDS = (20261006, 20261007, 20261008)
g = {s: J('PRELABEL_%d.json' % s) for s in SEEDS}; MM = ('threshold_S', 'C', 'W1', 'W2', 'W4')
for s in SEEDS:
    v = g[s]['apart_mm']['threshold_N6']; print('%d threshold N6: %.1e m summed over 30 frames = %.1e mm = %.1e mm a frame; below 1e-9 mm: %s; the bare number below 1e-9: %s' % (s, v, 1e3 * v, 1e3 * v / 30, 1e3 * v < 1e-9, v < 1e-9))
print('largest of what is in mm: %.1e, below 1e-9 mm: %s' % (max(g[s]['apart_mm'][k] for s in SEEDS for k in MM), all(g[s]['apart_mm'][k] < 1e-9 for s in SEEDS for k in MM)))
print('largest of the features: %.1e, below 1e-12: %s' % (max(g[s]['apart_feature'] for s in SEEDS), all(g[s]['apart_feature'] < 1e-12 for s in SEEDS)))
print('1e-7 over the largest bare number of the N6 threshold: %.0f' % (1e-7 / max(g[s]['apart_mm']['threshold_N6'] for s in SEEDS)))
p = [g[s]['peak_mb'] * 1024 * 1024 / 1e9 for s in SEEDS]; print('peak of one process %.1f GB, of the three together at most %.1f GB' % (max(p), sum(p)))
a = {k: J('ACCEPTED_07_%s.json' % k)['bytes'] / 1e9 for k in ('F', 'C', 'O', 'O_CERT')}
stage = g[20261007]['bytes'] / 1e9 - sum(a.values()); led = 2 * a['F'] + a['C'] + a['O'] + a['O_CERT']; print('of the %.1f GB of one read %.1f GB are ledgers (F twice, C, O and O_CERT once), %.1f GB the inputs' % (stage, led, stage - led))
F = re.compile(r'^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) S5 ran or ready % (.*?) -> ([\d.]+) MB/s in all \| S5 since the last line: ran or ready (\d+), ran (\d+)')
rows = [(datetime.strptime(m[1], '%Y-%m-%d %H:%M:%S'), float(m[3]), int(m[4]), m[2]) for m in map(F.match, (O / 'govern.log').read_text('utf-8').splitlines()) if m]
cut = datetime(2026, 12, 24, 10, 37, 48); w = lambda x: (sum(t for t, _ in x) / 3600, sum(t * r for t, r in x) / sum(t for t, _ in x))
seg = [(a[0], a[1], (b[0] - a[0]).total_seconds(), b[2]) for a, b in zip(rows, rows[1:])]
for name, keep in (('whole', lambda s: True), ('without the time from 10:37:48 on', lambda s: s[0] < cut)):
    print('S5 ran or ready, %s: all %.2f h %.1f %%; at 3 MB/s %.2f h %.1f %%' % ((name,) + w([(t, r) for a, v, t, r in seg if keep((a,))]) + w([(t, r) for a, v, t, r in seg if keep((a,)) and v == 3])))
print('the three processes in the last looks:', ' | '.join(r[3] for r in rows if r[0] >= cut))
