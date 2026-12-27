"""Scratch (research 11, 2026-12-26): the geometry null model's property constant for one action, constant shape,
displacement magnitude equal to r.  Prints the continuum value 1/3 - 2(2 - sqrt 3)/pi and the 72-angle grid average,
both per unit r, computed two separate ways.  Writes nothing."""
import math

import numpy as np

cont = 1.0 / 3.0 - 2.0 * (2.0 - math.sqrt(3.0)) / math.pi
print('continuum %.10f' % cont)
for start in (0.0, 0.5):
    th = 2.0 * math.pi * (np.arange(72) + start) / 72.0
    # error r*u(theta) with u = (cos, sin); displacement d = r*(1, 0); value per unit r: max(0, 1 - |u + (1,0)|)
    v = np.maximum(0.0, 1.0 - np.hypot(np.cos(th) + 1.0, np.sin(th)))
    a = math.fsum(v.tolist()) / 72.0
    b = math.fsum(max(0.0, 1.0 - 2.0 * abs(math.cos(t / 2.0))) for t in th.tolist()) / 72.0
    print('grid72 start %.1f: %.10f  closed %.10f' % (start, a, b))
fine = 2.0 * math.pi * (np.arange(720000) + 0.5) / 720000.0
print('fine grid %.10f' % (np.maximum(0.0, 1.0 - 2.0 * np.abs(np.cos(fine / 2.0))).mean()))
