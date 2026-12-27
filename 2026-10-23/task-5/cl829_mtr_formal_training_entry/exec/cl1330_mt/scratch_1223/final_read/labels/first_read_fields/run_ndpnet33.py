"""The same made-up seed (kind 'six': retained IDs always 0..5, winner inside, no ties) through NDPNet's program. Its
numbers must equal those staged_r5.py wrote. Item 12b: its Top-1 and constant-velocity cells, arms F and C.
Usage: run_ndpnet33.py <folder written by run_seed33.py with kind six>"""
import json
import sys
from pathlib import Path

from ndpnet33 import d, theirs

folder = Path(sys.argv[1])
seed, large, good, kind = json.loads((folder / 'receipts.json').read_bytes())['args']
assert kind == 'six'
saved = json.loads((folder / 'test_only.json').read_bytes())
body = lambda arm: json.loads((folder / arm).read_bytes().split(b'\n', 1)[0])['document']
want, cells_f = theirs(seed, large, good == 'good', saved['pairs'])
ours, ours7 = saved['site5'], body('F_projection')
d.check('both complete', (want['status'], ours['status'], ours7['status'], want['failure']), ('complete',) * 3 + (None,))
for k in ('point', 'intervals', 'replicates', 'donor_sequence', 'order_sha256', 'bootstrap_order_sha256', 'seed'):
    d.check('%s: equal, no tolerance' % k, ours[k] == want[k], True)
p = want['point']
print('       L %s of %s, K %s, p %s, switched actions %s' % (p['primary']['loss_hits'], p['primary']['losses'],
      p['primary']['K'], p['primary']['p'], p['variants']['switch']['actions']))
d.check('something was compared: losses, gains, switched, donors, band', all(
    (p['primary']['losses'], p['gain_side']['gains'], p['variants']['switch']['actions'], want['donor_sequence']['draws'],
     p['band_D_mm']['n'])), True)
motion = ('magnitude_motion', 'sign_motion')
for method in ('top1', 'min6'):
    for group in ('delete', 'legal_delete'):
        a, b = ours['companion'][method][group], want['companion'][method][group]
        d.check('companion %s %s: equal except the two movement columns, which are empty here' % (method, group),
                ([k for k in b if a[k] != b[k] and k not in motion], [a[k] for k in motion]), ([], [None, None]))
d.check('counts of supporting windows equal', {k: v for k, v in ours['support'].items() if k != 'companion'},
        {k: v for k, v in want['support'].items() if k != 'companion'})
free = ('intervals', 'replicates', 'analysis', 'site_index')
d.check('site 7 differs from site 5 only in the resampling', [k for k in ours if ours[k] != ours7[k]], [k for k in ours if k in free])
for arm, want in (('F', cells_f), ('C', theirs(seed, large, good == 'good', saved['pairs'], True)[1])):
    ours = body(arm + '_profile')
    cells = {k: v for k, v in ours['cells'].items() if not k.startswith('mean64')}
    d.check('12b arm %s: the same %d Top-1 and constant-velocity cells' % (arm, len(cells)), sorted(cells),
            sorted(k for k in want if k.split('_')[0] in ('CV', 'top1')))
    d.check('12b arm %s: counts, and draws without a window' % arm, [k for k, v in cells.items() if (v['n'], v.get('undefined')) !=
            (want[k]['n'], want[k].get('undefined'))], [])
    gap = [abs(a - b) for k, v in cells.items() if v['n'] > 4 for a, b in zip(
        [v['mean_m'], v['median_m']] + (v['A95'] or []), [want[k]['mean_m'], want[k]['median_m']] + (want[k]['A95'] or []))]
    d.check('12b arm %s: means, medians, bands within 1e-12 m (%d numbers)' % (arm, len(gap)), max(gap) <= 1e-12, True)
    print('       largest difference', max(gap))
    d.check('12b arm %s: windows without a0' % arm, ours['a0_missing'], want['a0_missing'])
sys.exit(d.done())
