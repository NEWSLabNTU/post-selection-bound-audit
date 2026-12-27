# -*- coding: utf-8 -*-
"""Reads the list of rows over 1e-3 m of the seed-06 comparison (118 against 133) from the saved record and writes outputs/over_06.csv and outputs/OVER_06.txt: how many windows, how the rows split by score difference and by first-choice distance, and what the listed rows can move a per-window best-of-replacements by. No labels.
Usage: read_over.py <record of fetch_over_06.sh> <wanted sha256 of over.csv>"""
import base64, csv, hashlib, io, lzma, sys
from collections import defaultdict
from pathlib import Path
H = Path(__file__).resolve().parents[1]; t = Path(sys.argv[1]).read_text(encoding='utf-8'); a = t[t.index('B64_BEGIN\n') + 10:t.index('B64_END')]; b = lzma.decompress(base64.b64decode(a)); assert hashlib.sha256(b).hexdigest() == sys.argv[2]
p = H / 'outputs/over_06.csv'; (H / 'outputs').mkdir(exist_ok=True); p.exists() or p.write_bytes(b); assert p.read_bytes() == b
R = list(csv.DictReader(io.StringIO(b.decode()))); assert len(R) == 5071 and all(r['top_118'] == r['top_133'] for r in R); W = 5858; out = []
m, s, q = ([float(r[k]) for r in R] for k in ('max_m', 'max_score', 'first_choice_mean30_m')); ty = [r['action'].split(':')[0] for r in R]
out.append(f'ROWS {len(R)} windows {len({r["window"] for r in R})} first_choice_different 0')
for name, test in (('first_choice_moved_under_1e-3_m', lambda i: q[i] <= 1e-3), ('first_choice_moved_over_1e-3_m', lambda i: q[i] > 1e-3)):
    I = [i for i in range(len(R)) if test(i)]; out.append(f'SPLIT {name} rows {len(I)} windows {len({R[i]["window"] for i in I})} score_difference_under_1e-3 {sum(s[i] < 1e-3 for i in I)} median_max_m {sorted(m[i] for i in I)[len(I) // 2]:.3f}')
for u in (1e-3, 1e-2, 1e-1, 1.0): out.append(f'MAX_OVER {u:g} m rows {sum(x > u for x in m)} windows {len({R[i]["window"] for i in range(len(R)) if m[i] > u})}')
best = defaultdict(lambda: {'S0': 0.0, 'R': 0.0})
for r, x, k in zip(R, q, ty):
    if k in ('S0', 'R'): best[r['window']][k] = max(best[r['window']][k], x)
v = sorted((z['S0'] + z['R'] for z in best.values()), reverse=True)
out.append(f'WINDOW_GAIN listed rows only: windows over 1e-2 m {sum(x > 1e-2 for x in v)} over 1e-1 m {sum(x > 1e-1 for x in v)} largest {v[0]:.4f} m, mean over all {W} windows {sum(v) / W:.6f} m')
f = 2 * 2 ** 0.5 * 1e-3; out.append(f'BOUND rows not listed add at most {f:.6f} m a window, so the mean over {W} windows of the best of the replacements moves by at most {sum(v) / W + f:.6f} m; share of rows listed {100 * len(R) / 3299254:.4f} %')
c = defaultdict(int)
for r in R: c[r['window']] += 1
n = sorted(c.values(), reverse=True); out.append(f'WINDOWS_OF_THE_ROWS top_10 {sum(n[:10])} top_100 {sum(n[:100])} largest {n[0]} windows_with_one_row {sum(x == 1 for x in n)}')
(H / 'outputs/OVER_06.txt').write_bytes(('\n'.join(out) + '\n').encode()); print('\n'.join(out))
