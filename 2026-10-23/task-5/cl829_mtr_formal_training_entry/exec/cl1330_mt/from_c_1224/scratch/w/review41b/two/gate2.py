"""prelabel41.run of the candidate, unchanged, on the ready 25-window set; one seed, in this process.
usage: gate.py <case> <tolerance mm>
case  as_is   nothing changed
      between the constant velocity of each window lies half way between the winner of S0 and the last path it kept
      far     as between, but prelabel's stage gets a constant velocity 100 m away (the proposed repair)
"""
import json, sys, time, copy, itertools
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
sys.path[:0] = [str(W / 'next5/code')]
import common41 as c, prelabel41, ledger41, staged_r10 as staged, labels41
case, tol = sys.argv[1], float(sys.argv[2])
seed = 20261006
here = Path(__file__).resolve().parent
k = 1
while (here / ('g_%02d' % k)).exists(): k += 1
root = here / ('g_%02d' % k); (root / 'admin').mkdir(parents=True)
parts = json.loads((W / 'run41/v2/varied_ppp/parts.json').read_text('utf-8'))
doc = dict(parts, root=str(root), spare_root='none', run='x', science=dict(tolerance=[tol, 1e-9], cv_rule='latest_consecutive_pair', annotation_absent='empty_set'))
rel = NS(doc=doc, sha='ab' * 32, mode='made-up')
right_reader, right_stage = c.reader, c.stage

def reader(rel, step):
    src = right_reader(rel, step)
    if case != 'as_is':
        inner = src.open
        def opened(s):
            src.open = inner; inner(s)
            cv = []
            for m, raw, *_ in src.formal(s, order=False):
                top = int(raw['top1'][0]); other = [int(j) for j in raw['kept_ids'][0] if j != top][-1]
                a, b = (np.array(raw['traj'][0, j], np.float64) for j in (top, other))
                cv.append(a + .5 * (b - a))
            src.cv = cv
            src.open = inner
        src.open = opened
    return src

def stage(src, *a):
    if case == 'far':
        src = copy.copy(src); src.cv = [None if x is None else x + 100. for x in src.cv]
    z = right_stage(src, *a)
    g = z.product.gate
    print('gate on the stand-in', {q: (round(v, 3) if isinstance(v, float) else v) for q, v in g.items()}, '| C reached', 'C' in z.receipts, '| records', sorted(z.receipts))
    return z
c.reader, c.stage = reader, stage
t = time.time()
try:
    prelabel41.run(rel, seed)
    x = json.loads((root / 'admin/PRELABEL_20261006.json').read_text())
    print('ACCEPTED', {q: x[q] for q in ('stage_on_the_stand_in', 'stand_in_reached_C')})
except Exception as e:
    print('REFUSED', c.fault(e)['category'], c.fault(e)['kind'], c.fault(e)['where'][-2:])
print(case, tol, '%.0f s' % (time.time() - t), 'peak', c.peak_mb(), 'MB')
