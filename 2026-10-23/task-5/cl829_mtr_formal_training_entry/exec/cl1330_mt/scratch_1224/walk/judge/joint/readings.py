"""Made-up set prp. The registered comparisons from the sealed F_statistics alone, with bands; then: is any of these numbers in the eight members?"""
import json, os, re, sys
from pathlib import Path
for t in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[t] = '1'
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / 'first_read_final' / 'code'))
import numpy as np
from fit29 import joint
A = {}
for s in (20261006, 20261007, 20261008):
    b = (HERE / 'out_prp' / str(s) / 'F_statistics').read_bytes()
    k = b.index(b'\n') + 1
    h, a = json.loads(b[:k]), {}
    for name, shape in h['arrays']:
        n = int(np.prod(shape))
        a[name] = np.frombuffer(b, '<f8', n, k).reshape(shape)
        k += 8 * n
    assert k == len(b)
    print(s, 'pass', h['gate']['pass'], 'arrays', list(a), {len(v) for v in a.values()})
    if h['gate']['pass']:
        A[s] = a
n = len(next(iter(A.values()))['baseline'])
M = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, size=(20000, n)).astype(np.int16)
eight = sorted(sorted(HERE.glob('joint_right_*'))[-1].iterdir())
numbers = {p.name: np.array([float(x) for x in re.findall(r'-?\d+\.\d+(?:[eE][-+]?\d+)?', p.read_text('utf-8'))] or [np.nan]) for p in eight}
pairs = [(x, 'baseline') for x in ('C|F0', 'CG|F0', 'N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'Sdonor|F0', 'M1', 'M2', 'N6-1se')] + [
    ('N6|F0', 'M1'), ('N6|F0', 'M2'), ('N6-1se', 'N6|F0'), ('N6|F0', 'baseline'), ('S|F0', 'baseline'), ('S|F0', 'N6|F0')]
for x, y in pairs:
    v = {s: a[x] - a[y] for s, a in A.items()}
    rows = {**v, 'pooled': np.mean(list(v.values()), axis=0)}
    got = {}
    for s, d in rows.items():
        r = joint.band(d, M)
        got[s] = [k for k, z in numbers.items() if abs(r[0]) > 1e-9 and np.min(np.abs(z - r[0])) < 1e-9 * max(1, abs(r[0]))]
    print('%-10s minus %-9s' % (x, y), 'zero' if all(not d.any() for d in rows.values()) else '', got)
