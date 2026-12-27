import copy, itertools, json, shutil, sys
from math import fsum
from pathlib import Path
import numpy as np
import check_records40 as K
import check_extra40 as X
import endpoint40 as P4
import fields31
import projection39 as P3
from fit29 import items18_k31 as I18
from staged_r10 import wire
W = Path(sys.argv[1]); out = W / 'ff10_rev3' / 'copies'; out.mkdir(exist_ok=True)
T = W / 't43'
say = lambda *a: print(*a, flush=True)

say('--- A gate: the stored one against the one from the JSON round trip of the table')
rng = np.random.default_rng(5); bad = 0; seen = {}
for N in (5, 25, 300):
    idx = rng.integers(0, N, (2000, N))
    for have in sorted({0, 1, 3, 4, 5, 6, min(N, 24), N}):
        if have > N: continue
        for shift in (-900., -30., 0., 30.):
            v = [None] * N
            for i in rng.permutation(N)[:have]: v[i] = float(shift + 100 * rng.normal())
            rows = [dict(E=float(abs(rng.normal())), H=float(abs(rng.normal())), Hcomb=float(abs(rng.normal())), model_minus_CV=x) for x in v]
            stats = I18.cl197_bootstrap(rows, idx)
            stored = json.loads(json.dumps(fields31.gate(I18.usability_gate(stats)), allow_nan=False))
            t = json.loads(json.dumps(fields31.table({'model_minus_CV': stats['model_minus_CV']}), allow_nan=False))
            again = fields31.gate(I18.usability_gate(t)) if t['model_minus_CV']['n'] > 4 else 'not asked'
            k = 'not asked' if again == 'not asked' else 'equal' if again == stored else 'DIFFERENT'
            seen[k, stored['pass']] = seen.get((k, stored['pass']), 0) + 1
say(seen)

say('--- D values of 07 in 06, header of 06')
def variant(name, arm, change):
    f = out / name
    if f.exists(): raise SystemExit('there already: ' + name)
    shutil.copytree(T / 's06', f)
    h, v = K.record((f / arm).read_bytes())
    change(h, v)
    (f / arm).write_bytes(wire(h) + b''.join(v[k].astype('<f8').tobytes() for k, _ in h['arrays']))
    q = K.verdict(f)
    say('%-60s %s' % (name, (q[0], q[1], q[2], q[3])))
other = {a: K.record((T / 's07' / a).read_bytes()) for a in ('F_statistics', 'F_projection')}
def seven(h, v):
    n = 0
    for k in ('E', 'H', 'Hdel', 'Hdelall', 'W', 'CV', 'model_minus_CV'):
        for q, x in other['F_statistics'][0]['table'][k].items():
            if q not in ('n', 'mean') and not (k == 'model_minus_CV' and q == 'ci95') and h['table'][k][q] != x:
                h['table'][k][q] = x; n += 1
    say('   entries changed', n)
variant('seven rows, all but n and mean', 'F_statistics', seven)
op = other['F_projection'][0]['document']
def side(h, v):
    p, q = h['document']['point'], op['point']
    say('   gain_side', p['gain_side'], q['gain_side'], '| actions - losses', p['primary']['actions'] - p['primary']['losses'], '| contributing', p['contributing_windows'], q['contributing_windows'], h['document']['support']['primary_Kp'])
    p['gain_side'] = q['gain_side']; p['contributing_windows'] = q['contributing_windows'] + 1; p['max_bound_violation_mm'] = q['max_bound_violation_mm'] - 5
variant('projection gain side and contributing windows', 'F_projection', side)
def order(h, v):
    r = h['document']['replicates']
    h['document']['replicates'] = [r[i] for i in np.random.default_rng(3).permutation(len(r))]
variant('projection 1000 rows in another order', 'F_projection', order)
def tv(h, v):
    for a, b in zip(h['document']['replicates'], op['replicates']): a[3], a[4] = b[3], b[4]
    for k in ('TV_own', 'TV_donor'): h['document']['intervals'][k] = op['intervals'][k]
variant('projection TV replicates and intervals of 07', 'F_projection', tv)

say('--- E sentences on the flags')
for s in ('s06', 's07', 's08', 's06_flat', 's06_still'):
    v, t = K.record((T / s / 'F_acted').read_bytes())[1], K.record((T / s / 'F_statistics').read_bytes())[1]
    A, F, X_, Y = v['S|F0'] == 1, v['N6|F0'] == 1, t['S|F0'] - t['baseline'], t['N6|F0'] - t['baseline']
    n = len(A); one = v['N6-1se'] == 1
    say(s, 'S', A.sum(), 'N6', F.sum(), 'N6-1se', one.sum(), 'without N6', (one & ~F).sum(), 'B_S %.3f D_I %.3f O %.3f' % (fsum((A & ~F) * X_) / n, fsum((A & F) * (X_ - Y)) / n, -fsum((~A & F) * Y) / n),
        'told', [x for x in K.verdict(T / s)[4] if 'said to have acted' in x])
