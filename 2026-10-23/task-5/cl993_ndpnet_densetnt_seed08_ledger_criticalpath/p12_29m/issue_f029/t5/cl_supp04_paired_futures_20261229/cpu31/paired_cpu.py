"""In-process B3 Engine. Compile paired_cpu.cpp beside this file, with FP contraction disabled."""
import ctypes
import os
from pathlib import Path
import numpy as np


def _matrix(data):
    return np.require(data, dtype=np.float64, requirements=('C', 'A'))


def _index(data, size, limit):
    a = np.asarray(data)
    if a.shape != (size,) or a.dtype.kind not in 'iu' or a.min() < 0 or a.max() >= limit:
        raise ValueError('B3 index outside array')
    return np.require(a, dtype=np.int32, requirements=('C', 'A'))


class Engine:
    def __init__(self):
        path = Path(__file__).resolve().with_name('paired_cpu.dll' if os.name == 'nt' else 'libpaired_cpu.so')
        self._lib = lib = ctypes.CDLL(str(path))
        buf = np.ctypeslib.ndpointer(np.float64, flags=('C_CONTIGUOUS', 'ALIGNED'))
        idx = np.ctypeslib.ndpointer(np.int32, flags=('C_CONTIGUOUS', 'ALIGNED'))
        lib.paired_median.argtypes = [ctypes.c_int]*2 + [buf]*2
        lib.paired_score.argtypes = [ctypes.c_int]*5 + [idx]*2 + [buf]*4
        lib.paired_median.restype = lib.paired_score.restype = ctypes.c_int
        # No additional worker process. This process's peak includes the native arrays.
        self.high = 0
        self.gap = 0
        self.count = 0

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return None

    def median(self, t):
        t = _matrix(t)
        g, n = t.shape[:2]
        if t.shape != (g,n,30,2) or not (0 < g < 2**31 and 0 < n < 2**30):
            raise ValueError('B3 cloud shape')
        x = np.empty((g,61), dtype=np.float64)
        if self._lib.paired_median(g, n, t, x):
            raise MemoryError('B3 median workspace')
        if not np.all(x[:,60]*1000 <= .001):
            raise ArithmeticError(('median', x[:,60].max()))
        return x[:,:60].reshape(g,30,2)

    def score(self, packed, prior, errors, grp, both=True):
        cuts, menu = packed
        menu, prior, errors = map(_matrix, (menu, prior, errors))
        n, h = prior.shape[:2]
        H, G, J = errors.shape[:3]
        if (H != h or prior.shape != (n,h,30,2) or errors.shape != (h,G,J,30,2)
                or min(n,h,G,J) <= 0 or n >= 2**30 or h*G >= 2**31 or J >= 2**24
                or (both and J != 201) or menu.shape[1:] != (30,2) or len(menu) >= 2**31):
            raise ValueError('B3 score shape')
        grp = _index(grp, n, G)
        cuts = _index(cuts, 2*n+1, len(menu)+1)
        if cuts[0] != 0 or cuts[-1] != len(menu) or np.any(cuts[1:] < cuts[:-1]):
            raise ValueError('B3 packed menu')
        r = np.empty((n,h,2,66) if both else (n,h,5), dtype=np.float64)
        if self._lib.paired_score(int(bool(both)), n, h, G, J, grp, cuts, menu, prior, errors, r):
            raise MemoryError('B3 score workspace')
        if not both:
            return r
        bounds = r[...,5]
        if not np.all(bounds <= .001):
            raise ArithmeticError(('translated median', bounds.max()))
        self.gap = max(self.gap, float(bounds.max()))
        self.count += bounds.size
        return r
