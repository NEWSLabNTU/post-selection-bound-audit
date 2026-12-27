"""One made-up window that has no annotation: what the registered table of label cells gets from an empty set, and from None.
Usage: unannotated01.py <code folder>"""
import sys
from pathlib import Path
sys.path[:0] = [sys.argv[1]]
import numpy as np
from fit29 import items18_k31, statistics_core as SC
rng = np.random.default_rng(3)
kinds = ('VEHICLE', 'PEDESTRIAN', 'CYCLIST')
obj = lambda n: [dict(track_id='t%d' % i, rank=i + 1, history_valid_frames=5 + i, object_type=kinds[i % 3]) for i in range(n)]
w = dict(context=obj(9), outside=obj(6))
fit = dict(beta=rng.normal(size=6), alpha=rng.normal(size=9))
args = (fit, (8., 12.), 0, None, rng.normal(size=9), (2, 1), True)
a = items18_k31.label_values_formal(SC, w, frozenset(), *args)
b = items18_k31.label_values_formal(SC, w, None, *args)
print('empty set: %d cells, %d with a value' % (len(a), sum(v is not None for v in a.values())))
for k, v in sorted(a.items()):
    if v is not None:
        print('   ', k, round(v, 3))
print('None     : %d cells' % len(b))
