"""What the three S0 numbers per window can and cannot tell apart in repeat(). (a) C whose S0 is bit for bit that of F, its other inputs its own;
(b) the same F ledger given with another memory layout or as float64; (c) one deletion of one window changed in F."""
import json, sys
import numpy as np
from types import SimpleNamespace as NS
from pathlib import Path
import made38 as d
d.window, d.certificate, d.seed_inputs = d.change(['menus'])
import projection33 as P3, staged_r8 as st
SEED = d.SEEDS[0]
cert0 = d.made35.certificate
def certificate(seed, i, a):
    c = {k: np.array(v) for k, v in cert0(seed, i, a).items()}
    for k in ('traj', 'probs', 'kept_traj', 'top1'): c[k][0] = a[k][0]
    return c
class Mem(d.Folder):
    pass
out = Path('runs') / ('big_%s' % __import__('time').time())
reads = dict.fromkeys(('F', 'second view', 'C', 'O_CERT'), 0)
def run(tag, fault):
    view, c, order, binding = d.seed_inputs(SEED, 6, True, dict(reads))
    c.stream = ((m, certificate(SEED, m.superset_index, raw)) for m, raw, *_ in (d.window(SEED, i, 6, True) for i in range(d.n)))
    keep, calls = P3.window, []
    def w(*a):
        calls.append(1)
        if fault and len(calls) == 10: raise ValueError('made-up')
        return keep(*a)
    P3.window = w
    z = st.seed_stage(SEED, d.ids, range(d.n), view, d.draws, c, order, d.Folder(out / tag), binding)
    P3.window = keep
    return z
good = run('good', False); print('open', st.unfinished(good))
F = lambda: ((m, raw) for m, raw, *_ in (d.window(SEED, i, 6, True) for i in range(d.n)))
C = lambda: ((m, certificate(SEED, m.superset_index, raw)) for m, raw in F())
def other(change): return lambda: ((m, dict(raw, **change(m.superset_index, raw))) for m, raw in F())
def deletion(i, raw):
    if i != 5: return {}
    t = np.array(raw['traj']); t[3] += .5; return dict(traj=t, kept_traj=t[np.arange(len(t))[:, None], raw['kept_ids']])
for name, a in (('F itself', F), ('C with the S0 of F, given as F', C), ('F with one deletion of one window moved by 0.5 m', other(deletion)),
                ):
    z = run('bad_' + name[:28].replace(' ', '_').replace(',', '') + str(len(name)), True)
    try:
        left = st.finish(z, d.Folder(out / ('later_%d_%s' % (len(name), name[:12].replace(' ', '_')))), d.draws, a()); what = 'taken'
    except Exception as e: left, what = st.unfinished(z), 'refused, ' + type(e).__name__
    same = json.dumps(z.projection, sort_keys=True) == json.dumps(good.projection, sort_keys=True)
    print('%-52s %s | open %s | projection %s, equal to the good one: %s' % (name, what, left, z.projection['status'], same), flush=True)
    if z.projection['status'] == 'complete' and not same:
        p, q = z.projection['point']['primary'], good.projection['point']['primary']; print('      L %s instead of %s, actions %s instead of %s' % (p['L'], q['L'], p['actions'], q['actions']))
import check_records38 as R
v = R.verdict(out / 'good'); print('check_records38 on the good seed: exit', v[0], v[1], v[2])
for a in sorted(out.glob('bad_*')):
    for b in out.glob('later_*'):
        if b.name.split('_')[1] == a.name.replace('bad_', '')[-2:].lstrip('_') or a.name.endswith(b.name.split('_')[1]):
            v = R.verdict(a, b); print('check_records38 on', a.name, '+', b.name, ': exit', v[0], v[1], v[2], v[3])
