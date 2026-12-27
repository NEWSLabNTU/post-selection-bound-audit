"""The label-free pass on the made-up set on which the two separately written fits part by themselves at the registered size of the
rounding (makeup41 without ONE; found in the first rehearsals of 06 and 07). At 1e-8 mm the pass must refuse at least one seed, in
compare_fold, before any label. Usage: split21.py <folder with code/ and rehearsal/> <new folder>"""
import json
import sys
from pathlib import Path
from types import SimpleNamespace as NS

Q, here = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path[:0] = [str(Q / 'rehearsal'), str(Q / 'code')]
import common41 as c
import makeup41
import prelabel41

makeup41.ONE = set()
parts = json.loads(json.dumps(makeup41.build(here / 'data')))
said = {}
for seed in c.SEEDS:
    root = here / str(seed)
    (root / 'admin').mkdir(parents=True)
    doc = dict(parts, root=str(root), spare_root='none', run='x', science=dict(tolerance=[1e-8, 1e-9], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'))
    try:
        prelabel41.run(NS(doc=doc, sha='ab' * 32, mode='made-up', free=False), seed)
        said[seed] = 'accepted'
    except Exception as e:
        f = c.fault(e)
        said[seed] = 'refused %s %s' % (f['category'], f['where'][-3:])
    print(seed, said[seed], flush=True)
ok = any('compare_fold' in x for x in said.values())
print('ok  ' if ok else 'FAIL', 'at least one seed is refused in compare_fold')
sys.exit(not ok)
