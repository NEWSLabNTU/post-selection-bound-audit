"""Which single numbers of a record can be changed without a refusal. One seed; journals are parsed once."""
import copy, json, re, sys, time
from collections import defaultdict
from pathlib import Path
import numpy as np
import check_records40 as K

folder = Path(sys.argv[1])
base = K.Seed([folder])
blobs = {a: K.latest([folder], a) for a in K.ALL if K.latest([folder], a)}
rec = {a: K.record(b) for a, b in blobs.items()}
Cj = K.journal(K.latest([folder], 'C'), [], 'C') if (folder / 'C').exists() else None

class S(K.Seed):
    def __init__(self, got):
        self.folders, self.got, self.held, self.bad = [folder], got, [], []
        for k in ('F', 'head', 'rows', 'n', 'seed', 'pin', 'ids', 'passed'):
            setattr(self, k, getattr(base, k))
    def open(self, arm, source, allowed, top, bad):
        if arm in blobs:
            h, v = got_now[arm]
            if any(not np.isfinite(x).all() for x in v.values()): bad.append(arm + ': arrays')
            bad += K.unknown(arm, h)
            self.got[arm] = h, v

right_journal = K.journal
def judged(arm, h, v):
    global got_now
    got_now = {**rec, arm: (h, v)}
    s = S({})
    bad = s.formal()
    if arm[0] == 'C':
        K.journal = lambda blob, b, name: Cj
        K.sha = lambda b: 'x'
        st, c = s.certificate()
        bad = bad + ([] if st in ('accepted', 'not due') else c)
    return bad

arm0 = 'F_product'
print('untouched', judged(arm0, *rec[arm0]), judged('C_product', *rec['C_product']) if Cj else None)

def leaves(x, at=()):
    if isinstance(x, dict):
        for k, y in x.items(): yield from leaves(y, at + (k,))
    elif isinstance(x, list):
        for i, y in enumerate(x): yield from leaves(y, at + (i,))
    elif isinstance(x, (int, float)) and not isinstance(x, bool): yield at, x

star = lambda at: '/'.join('*' if isinstance(k, int) or re.fullmatch(r'\d+|mean64.*|top1_.*|CV_\d.*|.*\|F0|N6-1se', str(k)) and 'point' not in at else str(k) for k in at)
free, tied = defaultdict(int), defaultdict(int)
t0 = time.time()
rng = np.random.default_rng(1)
for arm in sys.argv[2:] or list(rec):
    h, v = rec[arm]
    groups = defaultdict(list)
    for at, x in leaves({k: y for k, y in h.items() if k not in ('version', 'seed', 'arrays')}):
        groups[star(at)].append((at, x))
    for g, items in groups.items():
        pick = [items[i] for i in rng.permutation(len(items))[:3]]
        for at, x in pick:
            for change in ([x + 1, max(x - 1, 0)] if isinstance(x, int) else [x * 1.01 + 1e-3, x * .99 - 1e-3]):
                q = copy.deepcopy(h) if 'replicates' not in at else json.loads(json.dumps(h))
                y = q
                for k in at[:-1]: y = y[k]
                if y[at[-1]] == change: continue
                y[at[-1]] = change
                bad = judged(arm, q, v)
                (tied if bad else free)[arm, g] += 1
    for k, x in v.items():
        for _ in range(2):
            w = {a: b.copy() for a, b in v.items()}
            i = rng.integers(len(x)); w[k][i] = w[k][i] + .01
            (tied if judged(arm, h, w) else free)[arm, 'array ' + k] += 1
print('%.0f s' % (time.time() - t0))
for key in sorted(set(free) | set(tied)):
    if free[key]: print('FREE %d of %d  %s  %s' % (free[key], free[key] + tied[key], *key))
print('---- tied always')
print(', '.join('%s:%s' % k for k in sorted(tied) if not free[k]))
