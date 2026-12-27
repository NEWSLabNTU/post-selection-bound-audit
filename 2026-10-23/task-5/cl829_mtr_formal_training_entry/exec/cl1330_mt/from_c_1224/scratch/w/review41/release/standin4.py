"""Would a label-free stand-in truth show, before any label, a tolerance the two fits cannot meet? Truth = a kept path of S0 other than its Top-1."""
from base import *
import numpy as np
import common41 as c, ledger41
import staged_r10 as staged
main, three = staged.main, staged.three
here = folder('standin')
for tol in ([0, 1e-9], [1e-8, 1e-9]):
    rel, pin = release(here, science=dict(tolerance=tol, cv_rule='last_two_valid', annotation_absent='empty_set'))
    doc = c.release(rel, pin)
    for seed in (20261006, 20261007, 20261008):
        t = time.time()
        src = c.reader(doc, 'review')
        src.roster(); src.histories(); src.open(seed)
        table = ledger41.table(src.files, doc.doc['tables'][str(seed)], seed)
        draws = c.registered(len(src.ids))
        y = [np.array(raw['traj'][0, [int(x) for x in raw['kept_ids'][0] if x != raw['top1'][0]][0]], float) for m, raw in c.again(src, seed, 'F')]
        stream = c.formal(src, seed, c.paired(src, doc.doc, seed), y, [frozenset()] * len(y))
        try:
            z, err = three.one(main, 'MTR', seed, src.ids, src.origin, src.cuts, table, draws, stream, c.second_view(src, seed, y), tuple(map(float, tol)))
            print('tolerance', tol, seed, '-> gate', z.gate['pass'], '| both fits agree', round(time.time() - t, 1), 's | labels opened', labels(here), flush=True)
        except Exception as e:
            print('tolerance', tol, seed, '-> refused', c.fault(e)['where'][-3:], round(time.time() - t, 1), 's | labels opened', labels(here), flush=True)
