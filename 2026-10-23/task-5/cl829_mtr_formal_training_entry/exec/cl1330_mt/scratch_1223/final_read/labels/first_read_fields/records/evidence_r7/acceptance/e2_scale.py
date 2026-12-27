"""check_records36 at full size: 5,858 windows of 440 inputs, F and C; time and peak memory. Records other than F and C are left as in s06."""
import ctypes
from common3 import *
n = 5858
out = HERE / 'e2'; out.mkdir(exist_ok=True)
rng = np.random.default_rng(1)
def one(i, arm):
    a = rng.random((440, 3)) * 1000; o = rng.random(31) * 1000
    return wire(dict(sid='%016x' % i, ix=i, slots=['%d' % k for k in range(32)], outs=['%d' % k for k in range(13)], rows=440, order_rows=31, cv_mm=1.5, selected=0 if arm == 'C' else None, fixed=[1., 2., 3., 4., 5.] if arm == 'C' else None)) + \
        np.column_stack((a, a[0] - a)).tobytes() + np.column_stack((o, a[0, 0] - o)).tobytes()
for arm in 'FC':
    h = json.loads((SEALED / 's06' / arm).read_bytes().split(b'\n', 1)[0])
    with open(out / arm, 'wb') as f:
        f.write(wire(h))
        for i in range(n): f.write(one(i, arm))
def peak():
    c = (ctypes.c_size_t * 10)(); ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(-1), ctypes.byref(c), ctypes.sizeof(c)); return c[1] / 1e6
print('sizes MB', [(out / a).stat().st_size / 1e6 for a in 'FC'], 'peak before', peak())
t = time.time(); F, C = (X.latest([out], a) for a in 'FC'); print('read %.1f s' % (time.time() - t))
t = time.time(); bad = []; h, f = K.journal(F, bad, 'F'); h, c = K.journal(C, bad, 'C'); print('journals %.1f s' % (time.time() - t), len(f), len(c), bad)
t = time.time(); [K.sha(F) for _ in range(3 * 5 + 2 * 2)]; [K.sha(C) for _ in range(2)]; print('digests as verdict() takes them %.1f s' % (time.time() - t))
print('peak working set MB', peak())
for a in 'FC': (out / a).unlink()
