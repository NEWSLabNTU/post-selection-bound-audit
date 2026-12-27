"""ledger41.Source on the made-up set of makeup41.py (another writer's), one seed. Usage: meet41.py <empty folder>"""
import sys
import time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[2] / x) for x in ('code', 'rehearsal')]
import makeup41
import ledger41 as L
import numpy as np
from fit29 import features, native
from primary_local import order_view
seed = 20261006
root = Path(sys.argv[1])
if not root.exists():
    d = makeup41.build(root, seeds=(seed,))
    (root / 'BUILT.json').write_bytes(makeup41.wire({k: d[k] for k in ('inputs', 'ledgers', 'tables', 'counts')}))
import json
d = json.loads((root / 'BUILT.json').read_bytes())
t = time.time()
s = L.Source(L.Files(), d['inputs'], d['ledgers'], d['counts'], 'last_two_valid')
s.roster()
s.histories()
out = dict(counts=d['counts'], scenes=s.scenes, cv_absent=sum(x is None for x in s.cv), cv_rules_differ=s.cv_rules_differ)
for arm, make in (('F', s.formal), ('C', s.certificate)):
    n = actions = rows = 0
    worst, equal = 0., True
    for m, raw, side, oside, oarr in make(seed):
        native.decode('MTR', m.slots, m.outs, m.physical, raw)
        order_view.project(arm, seed, m, side, oside, oarr)
        n, actions, rows = n + 1, actions + len(m.physical), rows + oside['n_actions']
        c, x = features.history_columns(m.history, sum(k is not None for k in m.slots) - 1 + len(m.outs), len(m.outs))
        y, v = L.context(m)
        equal &= bool(v == c[4])
        worst = max(worst, float(np.abs(y - (0 if x is None else x)).max()))
    out[arm] = dict(windows=n, actions=actions, order_rows=rows, context_difference=worst, speed_equal=equal)
a, b = L.table(s.files, d['tables'][str(seed)], seed)
print(out, 'table', a.shape, b.shape, 'files', s.files.files, 'bytes', s.files.bytes, 'seconds %.1f' % (time.time() - t))
assert all(list(out[k].values())[:3] == d['counts'] for k in 'FC')
