"""CL1014-04 remedy 2: numpy's non-SIMD argsort order (npysort/quicksort.cpp aquicksort_ with aheapsort_ fallback,
SMALL_QUICKSORT 15, depth limit 2*msb(n)), in pure Python, for float arrays along the last axis.
The comparison is numpy's Tag::less for floating types: a < b or (b != b and a == a) (NaN last).
Values are compared as Python floats; float32 -> float64 is exact, so the order equals numpy's on the stored dtype."""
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
    """np.argsort(a, axis) for axis = last axis, with the non-SIMD tie order."""
    a = np.asarray(a)
    if a.dtype.kind != 'f':
        raise TypeError('scalar_argsort: float arrays only, got %s' % a.dtype)
    if axis not in (-1, a.ndim - 1):
        raise ValueError('scalar_argsort: last axis only')
    flat = a.reshape(-1, a.shape[-1]) if a.ndim > 1 else a.reshape(1, -1)
    out = np.empty(flat.shape, dtype=np.intp)
    for r in range(flat.shape[0]):
        out[r] = argsort_1d(flat[r].tolist())
    return out.reshape(a.shape)
