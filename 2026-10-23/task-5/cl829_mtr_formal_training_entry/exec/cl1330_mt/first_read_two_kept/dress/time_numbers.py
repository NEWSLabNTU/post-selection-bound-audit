"""More numbers for the delivery, from the unpacked files of the label-free pass and from nothing else: the distance between S0 of F and of C to four places,
how long the brake held the pass and how S5 fared at each rate, and an extrapolation of how long the first read takes. Usage: time_numbers.py <folder> <trial_numbers41.txt>"""
import json, re, sys
from datetime import datetime
from pathlib import Path
O = Path(sys.argv[1]); J = lambda n: json.loads((O / n).read_text('utf-8')); SEEDS = (20261006, 20261007, 20261008)
got = {s: J('PRELABEL_%d.json' % s) for s in SEEDS}
for s in SEEDS:
    d = got[s]['S0_F_to_C_mm']; print('%d S0 of F to S0 of C, mm, four places: mean %.4f median %.4f largest %.4f windows %d' % (s, d['mean'], d['median'], d['largest'], d['windows']))
F = re.compile(r'^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) S5 .*-> ([\d.]+) MB/s in all \| S5 since the last line: ran or ready (\d+), ran (\d+)')
rows = [(datetime.strptime(m[1], '%Y-%m-%d %H:%M:%S'), float(m[2]), int(m[3])) for m in map(F.match, (O / 'govern.log').read_text('utf-8').splitlines()) if m]
end = max(datetime.strptime(J('EXIT_prelabel_%d_01.json' % s)['at'][:19], '%Y-%m-%dT%H:%M:%S') for s in SEEDS)
at = {}
for (a, v, _), (b, _, r) in zip(rows, rows[1:]):      # the rate set on a line holds until the next line, which says how S5 fared since
    k = 'at 3 MB/s' if v == 3 else 'at 110 MB/s' if v == 110 else 'between'; h, w = at.get(k, (0., 0.)); x = (b - a).total_seconds(); at[k] = h + x, w + x * r
whole = sum(h for h, _ in at.values())
print('brake from %s to %s, %.2f h, S5 ran or ready %.1f %%' % (rows[0][0], rows[-1][0], whole / 3600, sum(w for _, w in at.values()) / whole))
for k in sorted(at): print('  %s: %.2f h = %.0f %% of the time, S5 ran or ready %.1f %%' % (k, at[k][0] / 3600, 100 * at[k][0] / whole, at[k][1] / at[k][0]))
print('no S5 was there from', rows[-1][0], 'on; the pass ended', end)
a = {(s, k): J('ACCEPTED_%s_%s.json' % (s, k)) for s in ('07', '08') for k in ('F', 'C', 'O', 'O_CERT')}
back = sum(x['bytes'] for x in a.values()) / 1e6 / sum(x['read_seconds'] for x in a.values())
one = {s: sum(a[s, k]['bytes'] for k in ('F', 'C', 'O', 'O_CERT')) / 1e9 for s in ('07', '08')}
stage = {s: got[20261000 + int(s)]['bytes'] / 1e9 - one[s] for s in ('07', '08')}
print('four ledgers of a seed %.1f and %.1f GB; the pass read them once and then ran the whole stage: %.1f and %.1f GB of its reading are that stage, which a read runs too' % (one['07'], one['08'], stage['07'], stage['08']))
t = Path(sys.argv[2]).read_text('utf-8'); print('the trial on 241 with made-up data of full size, no waiting for the disk:'); print('\n'.join('  ' + l[:230] for l in t.splitlines() if re.search(r'total|label-free|seed|20261006', l)))
r = stage['07'] * 1e3 / back / 60; g = sum(x['bytes'] for x in got.values()) / 1e6 / back / 60
print('EXTRAPOLATED at %.0f MB/s with nobody else on the disk: reading of one seed %.0f min, of the three label-free passes together %.0f min' % (back, r, g))
