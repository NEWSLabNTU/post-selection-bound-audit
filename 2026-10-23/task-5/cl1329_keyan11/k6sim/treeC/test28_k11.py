# Research 11, CL1329. Synthetic only. Same comparison as cl1328_keyan10/dense/test28.py,
# one thread only, run on the timing host under the timing interpreter.
# Run from a root that holds the three relative folders used by compare28.py.
import hashlib, sys, ctypes
from pathlib import Path
import numpy as np
d = Path(__file__).resolve().parent
src = Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1328_dense/compare28.py')
s = src.read_bytes()
assert hashlib.sha256(s).hexdigest() == 'e7ce0a698f7f0ef0ed2e655ae48fb64ac9c255880b0ed975a54a1a2d8d9fd1d6'
dll = ctypes.CDLL(str(d / 'menu28.so'))
f = dll.ade
f.argtypes = [ctypes.c_void_p] * 3 + [ctypes.c_int] * 3
f.restype = None
threads = 1


def new(Y, y):
    assert type(Y) is type(y) is np.ndarray and Y.dtype == y.dtype == np.float64
    assert Y.flags.c_contiguous and y.flags.c_contiguous
    assert Y.shape == (1, Y.shape[1], 30, 2) and y.shape == (len(y), 1, 30, 2)
    out = np.empty((len(y), Y.shape[1]))
    f(Y.ctypes.data, y.ctypes.data, out.ctypes.data, Y.shape[1], len(y), threads)
    return out


a, b = s.decode().split('new=ns[\'ade_mm\']\n')
print('threads', threads, flush=True)
env = dict(__file__=str(src), new=new)
exec(compile(a + b, str(src), 'exec'), env)
