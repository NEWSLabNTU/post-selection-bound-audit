"""The label-free pass on a set whose stand-in truth fails the usability gate (the constant velocity lies between the two paths), and the
ids of an annotation as numpy strings. After the second reviewer's drivers gate2.py and form.py; the code under test is not changed.
Usage: stand_in17.py <code folder> <parts.json of the 25-window set> <new scratch folder> gate <mm tolerance> refused|accepted
       stand_in17.py <code folder> - - ids"""
import json
import sys
from pathlib import Path
from types import SimpleNamespace as NS

sys.path[:0] = [sys.argv[1]]
import numpy as np
import common41 as c
import prelabel41
import seed41

if sys.argv[4] == 'ids':
    bad = 0
    for label, sel, want in (('str', {'101', '102'}, 'taken'), ('numpy strings', set(np.array(['101', '102'])), 'taken'), ('numbers', {101, 102}, 'annotation_form')):
        t = seed41.Truth(NS(doc=dict(science=dict(annotation_absent='no_label_rows'))), NS(ids=('w1',)), 20261006)
        t.scanned, t.source = ['the truth, read'], NS(annotations=lambda ids, sel=sel: {'w1': dict(selected=sel, unresolved=0)})
        try:
            t.take()
            got = 'taken' if '101' in t.selected[0] and '103' not in t.selected[0] else 'taken, not found'
        except ValueError as e:
            got = str(e)
        bad += got != want
        print('ok  ' if got == want else 'FAIL', label, 'observed', got, 'expected', want)
    sys.exit(bad > 0)

root, tol, want = Path(sys.argv[3]), float(sys.argv[5]), sys.argv[6]
(root / 'admin').mkdir(parents=True)
parts = json.loads(Path(sys.argv[2]).read_text('utf-8'))
doc = dict(parts, root=str(root), spare_root='none', run='x', science=dict(tolerance=[tol, 1e-9], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'))
right_reader, right_stage = c.reader, c.stage


def reader(rel, step):
    src = right_reader(rel, step)
    inner = src.open

    def opened(seed):
        src.open = inner
        inner(seed)
        cv = []
        for m, raw, *_ in src.formal(seed, order=False):
            top = int(raw['top1'][0])
            other = [int(j) for j in raw['kept_ids'][0] if j != top][-1]
            a, b = (np.array(raw['traj'][0, j], np.float64) for j in (top, other))
            cv.append(a + .5 * (b - a))
        src.cv = cv
        src.open = inner
    src.open = opened
    src.between = None
    return src


def stage(src, *a):
    print('constant velocity the stage gets, first number of window 0: %.3f' % src.cv[0][0, 0])
    z = right_stage(src, *a)
    print('usability gate on the stand-in', z.product.gate['pass'], '| C reached', 'C' in z.receipts, '| records', len(z.receipts))
    return z


c.reader, c.stage = reader, stage
try:
    prelabel41.run(NS(doc=doc, sha='ab' * 32, mode='made-up', free=False), 20261006)
    got = 'accepted'
except Exception as e:
    f = c.fault(e)
    got = 'refused'
    print('refused:', f['category'], f['where'][-1])
print('ok  ' if got == want else 'FAIL', 'tolerance', tol, 'observed', got, 'expected', want)
sys.exit(got != want)
