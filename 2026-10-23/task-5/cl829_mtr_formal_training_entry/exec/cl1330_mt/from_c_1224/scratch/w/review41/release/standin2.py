"""Would a label-free stand-in truth show, before any label, a tolerance the two fits cannot meet? Truth = second of the six kept paths of S0."""
from base import *
import numpy as np
import common41 as c, ledger41
import staged_r10 as staged
from types import SimpleNamespace as NS
main, three = staged.main, staged.three
here = folder('standin')
for tol in ([0, 1e-9], [1e-8, 1e-9]):
    rel, pin = release(here, science=dict(tolerance=tol, cv_rule='last_two_valid', annotation_absent='empty_set'))
    doc = c.release(rel, pin)
    seed = 20261006
    t = time.time()
    src = c.reader(doc, 'review')
    src.roster(); src.histories(); src.open(seed)
    table = ledger41.table(src.files, doc.doc['tables'][str(seed)], seed)
    draws = c.registered(len(src.ids))
    y = []

    def first():
        for i, (m, raw) in enumerate(c.again(src, seed, 'F')):
            m.selected_ids = frozenset()
            k = [int(x) for x in raw['kept_ids'][0] if x != raw['top1'][0]][0]
            y.append(np.array(raw['traj'][0, k], float))
            yield m, raw, y[-1], src.cv[i], None
    try:
        z, err = three.one(main, 'MTR', seed, src.ids, src.origin, src.cuts, table, draws, first(), c.second_view(src, seed, y), tuple(map(float, tol)))
        print('tolerance', tol, '-> gate', z.gate['pass'], 'both fits agree', round(time.time() - t, 1), 's | labels opened', labels(here))
    except Exception as e:
        print('tolerance', tol, '-> refused', c.fault(e)['where'][-2:], round(time.time() - t, 1), 's | labels opened', labels(here))
