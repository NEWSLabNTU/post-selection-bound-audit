# CL1014-04 check T0 on 142 (read-only, venv310): scalar_argsort against 142's default np.argsort on the fixed
# tie-heavy cases, and the tie probe. Writes nothing.
set -u
export LC_ALL=C
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used --format=csv
/home/thsxw/cl464/venv310/bin/python -I -B - <<'PY'
import sys, types
SA = r"""'''CL1014-04 remedy 2: numpy's non-SIMD argsort order (npysort/quicksort.cpp aquicksort_ with aheapsort_ fallback,
SMALL_QUICKSORT 15, depth limit 2*msb(n)), in pure Python, for float arrays along the last axis.
The comparison is numpy's Tag::less for floating types: a < b or (b != b and a == a) (NaN last).
Values are compared as Python floats; float32 -> float64 is exact, so the order equals numpy's on the stored dtype.'''
import numpy as np

SMALL_QUICKSORT = 15  # numpy npysort_common.h; r4 had 16 (T0 failed, #6854 and #2623)
HEAP_USED = 0  # times the depth-limit heapsort fallback ran (reported by the self-test)


def _less(a, b):
    return a < b or (b != b and a == a)


def _msb(n):
    d = 0
    while n > 1:
        n >>= 1
        d += 1
    return d


def _aheapsort(v, t, lo, n):
    # a[1..n] = t[lo .. lo+n-1]
    def get(i): return t[lo + i - 1]
    def put(i, x): t[lo + i - 1] = x
    l = n >> 1
    while l > 0:
        tmp = get(l)
        i, j = l, l << 1
        while j <= n:
            if j < n and _less(v[get(j)], v[get(j + 1)]):
                j += 1
            if _less(v[tmp], v[get(j)]):
                put(i, get(j)); i = j; j += j
            else:
                break
        put(i, tmp)
        l -= 1
    while n > 1:
        tmp = get(n)
        put(n, get(1))
        n -= 1
        i, j = 1, 2
        while j <= n:
            if j < n and _less(v[get(j)], v[get(j + 1)]):
                j += 1
            if _less(v[tmp], v[get(j)]):
                put(i, get(j)); i = j; j += j
            else:
                break
        put(i, tmp)


def argsort_1d(values):
    v = [float(x) for x in values]
    num = len(v)
    t = list(range(num))
    if num < 2:
        return t
    pl, pr = 0, num - 1
    stack, depth = [], []
    cdepth = _msb(num) * 2
    while True:
        if cdepth < 0:
            global HEAP_USED
            HEAP_USED += 1
            _aheapsort(v, t, pl, pr - pl + 1)
        else:
            while (pr - pl) > SMALL_QUICKSORT:
                pm = pl + ((pr - pl) >> 1)
                if _less(v[t[pm]], v[t[pl]]):
                    t[pm], t[pl] = t[pl], t[pm]
                if _less(v[t[pr]], v[t[pm]]):
                    t[pr], t[pm] = t[pm], t[pr]
                if _less(v[t[pm]], v[t[pl]]):
                    t[pm], t[pl] = t[pl], t[pm]
                vp = v[t[pm]]
                pi, pj = pl, pr - 1
                t[pm], t[pj] = t[pj], t[pm]
                while True:
                    pi += 1
                    while _less(v[t[pi]], vp):
                        pi += 1
                    pj -= 1
                    while _less(vp, v[t[pj]]):
                        pj -= 1
                    if pi >= pj:
                        break
                    t[pi], t[pj] = t[pj], t[pi]
                pk = pr - 1
                t[pi], t[pk] = t[pk], t[pi]
                if pi - pl < pr - pi:
                    stack.append((pi + 1, pr)); pr = pi - 1
                else:
                    stack.append((pl, pi - 1)); pl = pi + 1
                cdepth -= 1
                depth.append(cdepth)
            for pi in range(pl + 1, pr + 1):
                vi = t[pi]
                vp = v[vi]
                pj = pi
                while pj > pl and _less(vp, v[t[pj - 1]]):
                    t[pj] = t[pj - 1]
                    pj -= 1
                t[pj] = vi
        if not stack:
            break
        pl, pr = stack.pop()
        cdepth = depth.pop()
    return t


def argsort(a, axis=-1):
    '''np.argsort(a, axis) for axis = last axis, with the non-SIMD tie order.'''
    a = np.asarray(a)
    if a.dtype.kind != 'f':
        raise TypeError('scalar_argsort: float arrays only, got %s' % a.dtype)
    if axis not in (-1, a.ndim - 1):
        raise ValueError('scalar_argsort: last axis only')
    flat = a.reshape(-1, a.shape[-1]) if a.ndim > 1 else a.reshape(1, -1)
    out = np.empty(flat.shape, dtype=np.intp)
    for r in range(flat.shape[0]):
        out[r] = argsort_1d(flat[r].tolist())
    return out.reshape(a.shape)"""
ST = r"""'''CL1014-04 check T0: scalar_argsort.argsort against this interpreter's np.argsort (default kind) on fixed tie-heavy
arrays, and the tie probe of the stop report. Expected: equal everywhere where numpy takes its non-SIMD path
(241 with NPY_DISABLE_CPU_FEATURES='AVX2'; 142 if its default is non-SIMD); mismatches under 241's default (the case
that must fail). usage: python -B -s selftest_argsort.py [SCALAR_ARGSORT_DIR]'''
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
print('PROBE_SCALAR', json.dumps(sa.argsort(probe)[:32].tolist()))"""
m = types.ModuleType('scalar_argsort'); exec(compile(SA, 'scalar_argsort.py', 'exec'), m.__dict__); sys.modules['scalar_argsort'] = m
sys.argv = ['selftest_argsort.py']
exec(compile(ST, 'selftest_argsort.py', 'exec'), {'__name__': '__main__'})
PY
echo "PY_RC $?"
echo "CLOCK_END $(date '+%F %T %z')"
