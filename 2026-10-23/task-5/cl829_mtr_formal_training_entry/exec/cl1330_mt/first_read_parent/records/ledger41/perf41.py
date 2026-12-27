"""Time and memory of one window of 7,441 actions. Usage: perf41.py build|time|trace <folder>. Made-up data only."""
import ctypes
import json
import sys
import time
import tracemalloc
from pathlib import Path

import numpy as np

import fx41 as fx
import downstream
import ledger41 as L
from fit29 import native


def peak_mb():
    """As common41.peak_mb() on Windows."""
    class C(ctypes.Structure):
        _fields_ = [('cb', ctypes.c_ulong), ('faults', ctypes.c_ulong)] + [(k, ctypes.c_size_t) for k in ('peak', 'now', 'a', 'b', 'c', 'd', 'e', 'f')]
    c = C()
    c.cb = ctypes.sizeof(c)
    ctypes.windll.kernel32.GetCurrentProcess.restype = ctypes.c_void_p
    ctypes.windll.psapi.GetProcessMemoryInfo(ctypes.c_void_p(ctypes.windll.kernel32.GetCurrentProcess()), ctypes.byref(c), c.cb)
    return round(c.peak / 2 ** 20)


what, root = sys.argv[1], Path(sys.argv[2])
if what == 'build':
    d = fx.build(root, shapes=[(31, 239)], names=['scene-a'], seeds=(20261006,), arms=('F', 'O'))
    print('counts', d['counts'], 'shard bytes', next((root / '20261006/F/w').iterdir()).stat().st_size)
    fx.save(root / 'D.json', fx.wire(d))
    sys.exit()
d = json.loads((root / 'D.json').read_bytes())
s = L.Source(L.Files(), d['inputs'], d['ledgers'], d['counts'], 'last_two_valid')
s.roster()
s.histories()
s.open(20261006)
n = d['counts'][1]
if what == 'trace':
    tracemalloc.start()
    m, raw, *_ = next(s.formal(20261006, order=False))
    now, top = tracemalloc.get_traced_memory()
    tracemalloc.reset_peak()
    a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
    end, top2 = tracemalloc.get_traced_memory()
    print('actions %d; Python and numpy memory in MB: peak of get + read_shard %.0f, held after it %.0f, peak of decode %.0f, held after it %.0f'
          % (n, top / 1e6, now / 1e6, top2 / 1e6, end / 1e6))
    sys.exit()
base = peak_mb()
row, spec = s.arms[20261006]['F'].rows[0], s.arms[20261006]['F']
for k in range(4):
    t = [time.perf_counter()]
    blob = s.files.get(spec.root / row['file'], row['sha256'])
    t.append(time.perf_counter())
    raw, side = downstream.read_shard(blob, row, s.items[0], s.selected[0], spec.head)
    t.append(time.perf_counter())
    del blob
    m = s.meta(0)
    t.append(time.perf_counter())
    a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
    t.append(time.perf_counter())
    del a, raw, side
    x = np.diff(t)
    print('actions %d; seconds: get %.3f, read_shard %.3f, meta %.3f, decode %.3f; microseconds per action: read_shard + decode %.0f, all %.0f' %
          (n, *x, 1e6 * (x[1] + x[3]) / n, 1e6 * x.sum() / n))
    if not k:
        print('peak working set in MB: before the window %d, after the first %d' % (base, peak_mb()))
t = time.perf_counter()
m, raw, *rest = next(s.formal(20261006))
a = native.decode('MTR', m.slots, m.outs, m.physical, raw)
x, v = L.context(m)
print('through formal() with O, decode and context: %.3f s, %.0f microseconds per action' % (time.perf_counter() - t, 1e6 * (time.perf_counter() - t) / n))
print('peak working set of the process in MB', peak_mb())
