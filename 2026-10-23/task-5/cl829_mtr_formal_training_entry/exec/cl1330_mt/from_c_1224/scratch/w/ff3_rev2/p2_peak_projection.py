"""Peak of the projection half at 5,858 windows (the draws matrix, 0.94 GB, is left out: it is in the process anyway)."""
import ctypes, sys, time
from ctypes import wintypes as wt
from types import SimpleNamespace as NS
sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
import made32 as d, numpy as np, projection32
class PMC(ctypes.Structure):
    _fields_ = [('cb', wt.DWORD), ('pf', wt.DWORD)] + [(k, ctypes.c_size_t) for k in ('peak', 'ws', 'a', 'b', 'c', 'd', 'page', 'peakpage')]
k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = wt.HANDLE
f = ctypes.windll.psapi.GetProcessMemoryInfo; f.argtypes = [wt.HANDLE, ctypes.c_void_p, wt.DWORD]
def mem():
    c = PMC(); c.cb = ctypes.sizeof(c); f(k.GetCurrentProcess(), ctypes.byref(c), c.cb); return c.page // 2**20, c.peakpage // 2**20
n, m = 5858, 31
K = projection32.ready(); rng = np.random.default_rng(1); held = projection32.Held(K); ids = ['w%05d' % i for i in range(n)]
print('start', mem())
s = np.arange(1, 31)[None, :, None] / 30
for i in range(n):
    fields = {}
    for q in ('top1', 'min6'):
        e = rng.normal(size=(30, 2)); x = .1 * rng.normal(size=(m + 1, 1, 2)) * s; delta = (x - x[0])[1:]
        fields[q] = NS(d=1000 * (np.linalg.norm(e, axis=-1) - np.linalg.norm(e + delta, axis=-1)).mean(1), delta=delta, switched=rng.random(m) < .2, error=e)
    held.rows.append(NS(id=ids[i], outside=2, fields=fields, entered=rng.random(m) < .1, left=rng.random(m) < .1, top_outside=rng.random(m + 1) < .05))
print('held', mem())
pairs = [tuple(rng.integers(0, n, 20)) for _ in range(n)]
t = time.time(); x = projection32.seed(K, 20261006, ids, held, pairs, projection32.C.donor_sequence_sha256(ids, pairs))
print(x['status'], x['failure'], 'seconds %.0f' % (time.time() - t), 'after (now, peak) MB', mem())
