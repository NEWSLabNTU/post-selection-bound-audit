"""Unit checks of the descriptive endpoint error, on constructed numbers.  usage: python -B test_descriptive.py BUNDLE_DIR BOUND_BUNDLE_DIR"""
import importlib
import json
import sys
from pathlib import Path

import numpy as np

B, OLD = (Path(x) / 'candidate_01' for x in sys.argv[1:3])


def modules(root):
    for m in [m for m in sys.modules if m.split('.')[0] in ('wfledger', 'registered_scores')]:
        del sys.modules[m]
    sys.path.insert(0, str(root))
    try:
        return importlib.import_module('registered_scores'), importlib.import_module('wfledger.scoring'), importlib.import_module('wfledger.ledger')
    finally:
        sys.path.pop(0)


new, old = modules(B), modules(OLD)
assert Path(new[1].__file__).parent.parent == B.resolve() or str(B) in new[1].__file__
rng, ok = np.random.default_rng(1225), {}
n = 6
acts = [dict(kind=k, slot=s, candidate=c) for k, s, c in (('S0', -1, -1), ('D', 1, -1), ('D', 2, -1), ('R', 1, 0), ('R', 1, 1), ('R', 2, 0))]
same = plain = apart = strict = True
switched = 0
for trial in range(200):
    t = np.cumsum(rng.normal(size=(n, 64, 30, 2)), axis=2).astype(np.float32) * np.float32(10.0 ** rng.integers(-2, 2))
    p = rng.random((n, 64)).astype(np.float32) ** 4
    p = (p / p.sum(1, keepdims=True)).astype(np.float32)
    kept = np.argsort(-p, axis=1, kind='stable')[:, :6]
    gt = (t[0, 3].astype(np.float64) + rng.normal(size=2))
    out = []
    for m in (new, old):
        pred = m[2].Prediction((t, p, p.argmax(axis=1)))
        pred.kept = kept
        out.append([m[0].score_window(dict(window_id='w', actions=acts, input_sha256=['a'] * n), pred, gt), m[1].score_window(dict(window_id='w', actions=acts, input_sha256=['a'] * n), pred, gt)])
    for a, b in zip(*out):
        same &= a[1] == b[1] and [{k: v for k, v in r.items() if k != 'descriptive'} for r in a[0]] == b[0]
        strict &= all('descriptive' in r for r in a[0]) and not any('descriptive' in r for r in b[0])
        for j, r in enumerate(a[0]):
            top = int(p[j].argmax())
            d = t[j, top, 29].astype(np.float64) - gt[29]
            plain &= abs(r['descriptive']['top1_endpoint_3s_mm'] - 1000 * float(np.sqrt(d[0] * d[0] + d[1] * d[1]))) <= 1e-12 * max(1, r['descriptive']['top1_endpoint_3s_mm'])
            apart &= not set(r['descriptive']) & (set(r['losses']) | set(r['gains']))
            switched += top != int(p[0].argmax())
ok['every other field and the best action are unchanged'] = same
ok['the number equals the distance at frame 30 of the scored trajectory'] = plain and switched > 100
ok['it is in no loss and no gain'] = apart and strict and not set(new[1].DESCRIPTIVE) & set(new[1].METRICS)
ok['the label says descriptive'] = all(v.startswith('描述用') for v in new[1].DESCRIPTIVE.values())
g = np.zeros((30, 2))
tr = np.zeros((64, 30, 2), np.float32)
tr[5, 29] = 3, 4
tr[5, 28] = 100, 0
ok['only the last frame counts'] = new[1].descriptive_row(tr, g, 5) == {'top1_endpoint_3s_mm': 5000.0} and new[1].descriptive_row(tr, g, 6) == {'top1_endpoint_3s_mm': 0.0}
longer = np.concatenate([tr, np.full((64, 30, 2), 9, np.float32)], axis=1)
ok['frames after 3.0 s are ignored'] = new[1].descriptive_row(longer, g, 5) == {'top1_endpoint_3s_mm': 5000.0}
for k, v in ok.items():
    print('PASS' if v else 'FAIL', k)
print('DESCRIPTIVE', 'PASS' if all(ok.values()) else 'FAIL', '%d/%d' % (sum(map(bool, ok.values())), len(ok)))
sys.exit(0 if all(ok.values()) else 1)
