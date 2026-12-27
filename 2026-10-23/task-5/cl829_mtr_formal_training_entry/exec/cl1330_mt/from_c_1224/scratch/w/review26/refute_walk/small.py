"""The log path under the path class of Linux, through the whole release41.check() as far as it goes; and the size of float32 rounding at a distance."""
import json, sys
from pathlib import Path, PurePosixPath, PureWindowsPath
C = Path(__file__).resolve().parent
sys.path.insert(0, str(C / 'code'))
import numpy as np
import release41
from store41 import Refused
LOG = r'D:\Codex\2026-10-23\task-5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md'
real = release41.Path
for kind in (PurePosixPath, PureWindowsPath):
    release41.Path = kind
    for p in (LOG, '/home/x/LOG.md'):
        try: release41.absolute(p); r = 'accepted'
        except Refused as e: r = 'Refused ' + str(e)
        print(kind.__name__, p[-40:], r)
release41.Path = real
rng = np.random.default_rng(0)
f = np.float32
for D in (100, 200, 300, 500, 800):
    n = 2_000_000
    a, r = rng.uniform(-np.pi, np.pi, n), rng.uniform(.8 * D, D, n)
    x, y, h = (r * np.cos(a)).astype(f), (r * np.sin(a)).astype(f), rng.uniform(-np.pi, np.pi, n).astype(f)
    c, s = np.cos(-h), np.sin(-h)
    plain = x * c - y * s                                                  # three roundings
    fused = (x.astype(float) * c - (y * s).astype(float)).astype(f)         # one product not rounded
    c1, s1 = np.nextafter(c, f(2)), np.nextafter(s, f(2))                  # another library's last bit
    other = (x.astype(float) * c1 - (y * s1).astype(float)).astype(f)
    print(D, 'm: same trig, fused or not %.1e' % np.abs(plain.astype(float) - fused).max(), ' trig one last bit off %.1e' % np.abs(plain.astype(float) - other).max())
