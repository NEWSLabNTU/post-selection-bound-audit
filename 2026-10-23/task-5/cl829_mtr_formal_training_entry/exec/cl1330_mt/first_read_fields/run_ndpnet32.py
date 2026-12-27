"""The same made-up seed (kind 'six': retained IDs always 0..5, winner inside, no ties) through the projection program
NDPNet uses, projected.py 5fb6d2b0 with the registered dev35 files, in a process of its own. Its numbers must equal
those staged_r4.py wrote. Item 12b: its Top-1 and constant-velocity cells against profiles() of NDPNet's main.py.
Usage: run_ndpnet32.py <folder written by run_seed32.py with kind six>"""
import ast
import json
import sys
from pathlib import Path
from types import SimpleNamespace as NS

import made32 as d
import numpy as np

T = d.T5 / 'cl436_womd_reader_implementation/k31_cl1027/cl1114_h/projection'
M = d.T5 / ('cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py')
d.check('NDPNet programs: digests', [d.H((T / 'projected.py').read_bytes()), d.H(M.read_bytes())],
        ['5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1',
         '267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e'])
sys.path.insert(0, str(T))
import projected
import cl240_core
import cl247_core

folder = Path(sys.argv[1])
seed, large, good, kind = json.loads((folder / 'receipts.json').read_bytes())['args']
assert kind == 'six'
saved = json.loads((folder / 'test_only.json').read_bytes())
body = lambda arm: json.loads((folder / arm).read_bytes().split(b'\n', 1)[0])['document']
scenes, actions, targets, speeds, history = [], [], [], [], []
for i in range(d.n):
    m, raw, y, cv, _ = d.window(seed, i, large, good == 'good', kind)
    q, kinds = raw['traj'][:, :6].astype(np.float64), np.array([t[0] for t in m.physical])
    top = raw['top1'].astype(int)
    scenes.append(dict(id=m.sid, slots=m.slots, outside=m.outs, top1=top.tolist(), donor_indices=saved['pairs'][i]))
    actions.append(dict(M6=q[0], deletion6=q[kinds == 1], replacement6=q[kinds == 2], kind=kinds, k0=top[0],
                        Y=q[np.arange(len(q)), top]))
    targets.append(y)
    speeds.append(m.history['s0_obj_trajs'][0, 20, 35])
    history.append(m.history)
theirs = projected.seed('NDPNet', seed, scenes, actions, targets, speeds)
ours, ours7 = saved['site5'], body('F_projection')
d.check('both complete', (theirs['status'], ours['status'], ours7['status'], theirs['failure']), ('complete',) * 3 + (None,))
for k in ('point', 'intervals', 'replicates', 'donor_sequence', 'order_sha256', 'bootstrap_order_sha256', 'seed'):
    d.check('%s: equal, no tolerance' % k, ours[k] == theirs[k], True)
p = theirs['point']
print('       L %s of %s, K %s, p %s, switched actions %s' % (p['primary']['loss_hits'], p['primary']['losses'],
      p['primary']['K'], p['primary']['p'], p['variants']['switch']['actions']))
d.check('something was compared: losses, gains, switched, donors, band', all(
    (p['primary']['losses'], p['gain_side']['gains'], p['variants']['switch']['actions'], theirs['donor_sequence']['draws'],
     p['band_D_mm']['n'])), True)
undefined = ('magnitude_motion', 'sign_motion')
for method in ('top1', 'min6'):
    for group in ('delete', 'legal_delete'):
        a, b = ours['companion'][method][group], theirs['companion'][method][group]
        d.check('companion %s %s: equal except the two movement columns' % (method, group),
                [k for k in b if a[k] != b[k] and k not in undefined], [])
        d.check('companion %s %s: the movement columns are empty here' % (method, group), [a[k] for k in undefined], [None, None])
d.check('counts of supporting windows equal', {k: v for k, v in ours['support'].items() if k != 'companion'},
        {k: v for k, v in theirs['support'].items() if k != 'companion'})
free = ('intervals', 'replicates', 'analysis', 'site_index')
d.check('site 7 differs from site 5 only in the resampling', [k for k in ours if ours[k] != ours7[k]],
        [k for k in ours if k in free])

tree = ast.parse(M.read_text('utf-8'))
code = next(x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == 'profiles')
space = dict(np=np, draws=projected.draws, profile=cl247_core, r=NS(C=cl240_core))
exec(compile(ast.Module([code], []), 'main.py: profiles', 'exec'), space)
theirs = space['profiles'](history, actions, targets, speeds, d.draws)
ours = body('F_profile')
cells = {k: v for k, v in ours['cells'].items() if not k.startswith('mean64')}
d.check('12b: the same %d Top-1 and constant-velocity cells' % len(cells), sorted(cells),
        sorted(k for k in theirs if k.split('_')[0] in ('CV', 'top1')))
d.check('12b: counts, and draws without a window', [k for k, v in cells.items() if (v['n'], v.get('undefined')) !=
        (theirs[k]['n'], theirs[k].get('undefined'))], [])
gap = [abs(a - b) for k, v in cells.items() if v['n'] > 4 for a, b in zip(
    [v['mean_m'], v['median_m']] + (v['A95'] or []), [theirs[k]['mean_m'], theirs[k]['median_m']] + (theirs[k]['A95'] or []))]
d.check('12b: means, medians, bands within 1e-12 m (%d numbers)' % len(gap), max(gap) <= 1e-12, True)
print('       largest difference', max(gap))
d.check('12b: windows without a0', ours['a0_missing'], theirs['a0_missing'])
sys.exit(d.done())
