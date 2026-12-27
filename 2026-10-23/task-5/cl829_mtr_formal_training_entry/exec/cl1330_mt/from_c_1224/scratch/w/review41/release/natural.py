"""The set of makeup41 as first built (records/run41_plain_01, diag02): tolerance 1e-8 mm. Does the stand-in show the difference before a label?"""
from base import *
import numpy as np
import makeup41
import common41 as c, ledger41
import staged_r10 as staged
main, three = staged.main, staged.three
here = folder('natural')
parts = makeup41.build(here / 'set', seeds=(20261006, 20261007, 20261008), gates='ppp')
rel, pin = issue41.issue(here / 'issue', Q / 'code', parts)
doc = c.release(rel, pin)
for seed in (20261006, 20261007, 20261008):
    src = c.reader(doc, 'review')
    src.roster(); src.histories(); src.open(seed)
    table = ledger41.table(src.files, doc.doc['tables'][str(seed)], seed)
    draws = c.registered(len(src.ids))
    y = [np.array(raw['traj'][0, [int(x) for x in raw['kept_ids'][0] if x != raw['top1'][0]][0]], float) for m, raw in c.again(src, seed, 'F')]
    stream = c.formal(src, seed, c.paired(src, doc.doc, seed), y, [frozenset()] * len(y))
    try:
        z, err = three.one(main, 'MTR', seed, src.ids, src.origin, src.cuts, table, draws, stream, c.second_view(src, seed, y), (1e-8, 1e-9))
        print(seed, '-> gate', z.gate['pass'], '| both fits agree', flush=True)
    except Exception as e:
        print(seed, '-> refused', c.fault(e)['where'][-3:], flush=True)
