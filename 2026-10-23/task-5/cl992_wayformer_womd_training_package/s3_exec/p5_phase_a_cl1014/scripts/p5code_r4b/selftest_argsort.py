"""CL1014-04 check T0: scalar_argsort.argsort against this interpreter's np.argsort (default kind) on fixed tie-heavy
arrays, and the tie probe of the stop report. Expected: equal everywhere where numpy takes its non-SIMD path
(241 with NPY_DISABLE_CPU_FEATURES='AVX2'; 142 if its default is non-SIMD); mismatches under 241's default (the case
that must fail). usage: python -B -s selftest_argsort.py [SCALAR_ARGSORT_DIR]"""
import json, os, sys
import numpy as np
if len(sys.argv) > 1:
    sys.path.insert(0, sys.argv[1])
import scalar_argsort as sa


def cases():
    rng = np.random.default_rng(20261211)
    for k in range(1500):
        n = int(rng.integers(1, 2600))
        pool = rng.choice([3, 8, 40, 1000], p=[0.3, 0.3, 0.2, 0.2])
        x = rng.integers(0, pool, size=n).astype(np.float64) * 0.5
        x[rng.random(n) < rng.random() * 0.6] = 1e10
        if k % 50 == 0:
            x[rng.random(n) < 0.05] = np.nan
        if k % 3 == 0:
            x = x.astype(np.float32)
        if k % 5 == 0 and n >= 4:
            r = int(rng.integers(2, 9))
            x = np.stack([rng.permutation(x) for _ in range(r)])
        yield k, x


tot = eq = 0
first = []
for k, x in cases():
    tot += 1
    a, b = np.argsort(x, axis=-1), sa.argsort(x, axis=-1)
    if np.array_equal(a, b):
        eq += 1
    elif len(first) < 5:
        first.append(k)
probe = np.full(40, 1e10); probe[[3, 17, 29]] = [5.0, 1.0, 3.0]
print('SELFTEST numpy=%s cases=%d equal=%d differing=%d first_differing=%s heap_fallback_used=%d'
      % (np.__version__, tot, eq, tot - eq, first, sa.HEAP_USED))
print('PROBE_NUMPY', json.dumps(np.argsort(probe)[:32].tolist()))
print('PROBE_SCALAR', json.dumps(sa.argsort(probe)[:32].tolist()))
