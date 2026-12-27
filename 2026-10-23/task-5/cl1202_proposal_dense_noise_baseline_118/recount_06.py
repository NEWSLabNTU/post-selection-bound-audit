# -*- coding: utf-8 -*-
"""CL1202, reviewer's own recount of the seed-06 comparison of DenseTNT, 118 rewrite against the 133 ledger, from the row list and the result file on the PC. No labels, no server.
Written without importing the executor's read_over.py. Usage: recount_06.py <folder dense_after06>
Extra readings that the report does not carry: a bound on H per window that does not add the native shift (both terms are kept apart), how the rows over 1e-3 m spread over the windows with a legal replacement, and the same bound for native rows only (what N1 subtracts)."""
import collections
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

R = Path(sys.argv[1])
raw = (R / 'outputs/over_06.csv').read_bytes()
res = json.loads((R / 'outputs/result_06.json').read_text(encoding='utf-8'))
rows = list(csv.DictReader(raw.decode('utf-8').splitlines()))
ok = True


def show(name, got, want):
    global ok
    same = got == want if not isinstance(want, float) else math.isclose(got, want, rel_tol=1e-4)
    ok &= same
    print(f'{"OK  " if same else "BAD "} {name}: observed {got} expected {want}')


show('sha256 of over_06.csv', hashlib.sha256(raw).hexdigest(), res['over_csv_sha256'])
show('rows in the list', len(rows), res['over_rows'])
show('every listed row is over 1e-3 m', sum(float(r['max_m']) > 1e-3 for r in rows), len(rows))
show('first choice different', sum(r['top_118'] != r['top_133'] for r in rows), 0)
show('duplicate window and action', len(rows) - len({(r['window'], r['action']) for r in rows}), 0)
kind = collections.Counter(r['action'].split(':')[0] for r in rows)
for t in ('S0', 'D', 'R', 'O'):
    show(f'listed rows of {t}', kind[t], res['types'][t]['over_1e3_rows'])
    show(f'listed windows of {t}', len({r['window'] for r in rows if r['action'].split(':')[0] == t}), res['types'][t]['over_1e3_windows'])
show('rows of the four kinds together', sum(res['types'][t]['rows'] for t in ('S0', 'D', 'R', 'O')), res['rows'])
show('listed windows', len({r['window'] for r in rows}), res['types']['all']['over_1e3_windows'])
q = [float(r['first_choice_mean30_m']) for r in rows]
for lim, key in ((1e-3, '1e-3'), (1e-2, '1e-2'), (1e-1, '1e-1'), (1.0, '1')):
    show(f'first choice moved more than {key} m', sum(x > lim for x in q), res['types']['all']['first_choice_mean30_over'][key])
show('rows where only other modes moved', sum(x <= 1e-3 for x in q), 2894)
show('windows where the first choice moved', len({r['window'] for r, x in zip(rows, q) if x > 1e-3}), 519)
show('rows of the ten largest windows', sum(n for _, n in collections.Counter(r['window'] for r in rows).most_common(10)), 772)

W = res['types']['S0']['rows']
native, repl = collections.defaultdict(float), collections.defaultdict(float)
for r, x in zip(rows, q):
    t = r['action'].split(':')[0]
    if t == 'S0':
        native[r['window']] = max(native[r['window']], x)
    if t == 'R':
        repl[r['window']] = max(repl[r['window']], x)
both = {w: native[w] + repl[w] for w in set(native) | set(repl)}
listed = sum(both.values()) / W
rest = 2 * math.sqrt(2) * 1e-3
show('mean bound of the listed rows over all windows, m', round(listed, 6), 0.008430)
show('mean bound of H, m', round(listed + rest, 6), 0.011258)
show('windows with a bound over 1e-2 m', sum(x > 1e-2 for x in both.values()), 467)
show('windows with a bound over 1e-1 m', sum(x > 1e-1 for x in both.values()), 120)
v = sorted(both.values(), reverse=True)
print(f'NEW share of the listed bound held by the 120 windows over 0.1 m: {sum(x for x in v if x > 0.1) / sum(v):.3f}')
print(f'NEW native rows listed {kind["S0"]}, native shift summed {sum(native.values()):.6f} m, mean over all windows {sum(native.values()) / W:.3e} m')
print(f'NEW not-listed bound if every not-listed first-choice shift stayed at the overall 99.9 % point: {2 * res["types"]["all"]["first_choice_mean30_quantiles_m"]["0.999"]:.3e} m (a reading, not a bound)')
print('RECOUNT', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
