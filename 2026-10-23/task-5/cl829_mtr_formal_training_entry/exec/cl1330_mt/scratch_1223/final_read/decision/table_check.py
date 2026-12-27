"""Made-up seed only: can the later table be made from the private records and the label-free input alone? Usage: table_check.py <seed folder>
Reads F (names and order of the windows), F_product (W4, W2), F_acted (flags), F_decision (projection); the speed from the histories."""
import json

from setup_test import *

K, f = check_records40, Path(sys.argv[1])
rec = lambda arm: K.record((f / arm).read_bytes())
ids = [r['sid'] for r, _ in K.journal((f / 'F').read_bytes(), [], 'F')[1]]
P, A, D = rec('F_product')[1], rec('F_acted')[1], rec('F_decision')
order = staged.projection39.C.ids_digest(ids)
d.check('one order in the journal, F_acted and F_decision', {rec('F_acted')[0]['order_sha256'], D[0]['order_sha256']}, {order})
history = {k: d.window(20261007, i, 6, True, 'raw')[0].history['s0_obj_trajs'] for i, k in enumerate(d.ids)}      # on the site: s0_obj_trajs of each window's npz
v = np.array([np.hypot(*map(float, history[k][0, 20, 35:37])) for k in ids])
tier = np.searchsorted([.5, 5.], v, side='right')
there, x = D[1]['defined'] == 1, np.abs(D[1]['projection'])
cut = np.quantile(x[there], [1 / 3, 2 / 3])
third = np.where(there, np.searchsorted(cut, x, side='right'), -1)
row = lambda at: dict(n=int(at.sum()), can=int((A['replaceable'][at] == 1).sum()), N6=int(A['N6|F0'][at].sum()), S=int(A['S|F0'][at].sum()), W4=bool(np.isfinite(P['W4'][at]).all()), W2=bool(np.isfinite(P['W2'][at]).all()))
for name, z in (('speed', tier), ('projection', third)):
    for k in range(3):
        print('      ', name, k, row(z == k))
cells = rec('F_profile')[0]['document']['cells']
d.check('windows per speed tier: as F_profile counted them in the read', [int((tier == k).sum()) for k in range(3)], [cells['top1_30_p%d' % k]['n'] for k in range(3)])
d.check('projection thirds hold every window with an axis', int((third >= 0).sum()), int(there.sum()))
sys.exit(d.done())
