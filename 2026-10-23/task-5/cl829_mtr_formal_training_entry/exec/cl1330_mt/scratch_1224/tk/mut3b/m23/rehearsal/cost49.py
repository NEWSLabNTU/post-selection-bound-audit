"""What F_gain and F_pick cost one seed in time, memory and bytes: kept43 on random paths, the menus of the windows as large as the real ones (generated41, counts of report CL667),
twenty donors for every window. No value is asked for, only the cost. Test only. Usage: cost49.py <new empty folder> <windows, 5858 for the full size>"""
import sys
import time
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'code')]
import generated41
import kept43
from fit29 import cl240_core as C


def peak():
    try:
        import resource
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    except ImportError:                                  # not on this PC
        return float('nan')


g, rng = generated41.Generated(Path(sys.argv[1]), n=int(sys.argv[2])), np.random.default_rng(1)
n = g.n
size = np.array(g.actions[:n]) - 1 - np.array(g.m[:n])
acts = {}
for i in np.flatnonzero(size > 0):
    m = int(g.m[i])
    acts[int(i)] = dict(Y=rng.standard_normal((1 + m + size[i], 30, 2)).cumsum(1), kind=np.repeat([C.A_S0, C.A_DEL, C.A_REP], [1, m, size[i]]))
E = rng.standard_normal((n, 30, 2)).cumsum(1)
z = NS(fit=NS(calibration=E * .1), placebo=({('swap', 'donor'): np.zeros(n)}, [list(rng.integers(0, n, 20)) for _ in range(n)]), fixed_menu=[('w%d' % i,) for i in range(n)])
kept43.head = lambda *a: ({}, True)
print('windows %d, replaceable %d, replacements %d, menus in memory %.0f MB, peak before %.0f MB' % (n, len(acts), size.sum(), sum(a['Y'].nbytes for a in acts.values()) / 1e6, peak()), flush=True)
for name, build in kept43.BUILD.items():
    t = time.perf_counter()
    h, v = build(None, z, dict(E=E, acts=acts))
    print('%s %.1f s, arrays %d bytes, peak %.0f MB' % (name, time.perf_counter() - t, sum(np.asarray(x, '<f8').nbytes for x in v.values()), peak()), flush=True)
