"""Area F: how far apart are the two ADE formulas (fit29/native.py:62, projection_sign/cl298/cl240_core.py:51)? Made-up paths only."""
import numpy as np
g = np.random.default_rng(1)
worst, flips, n = 0., 0, 0
for scale in (1., 10., 100.):
    for _ in range(40):
        y = g.normal(0, scale, (5000, 30, 2)).cumsum(1) * .05
        a = y + g.normal(0, 1., (5000, 30, 2))
        b = a + g.normal(0, .003, (5000, 30, 2))
        one = lambda q: 1000 * np.linalg.norm(q - y, axis=-1).mean(axis=-1)
        two = lambda q: 1000.0 * np.linalg.norm(q - y, axis=-1).sum(axis=-1) / 30
        d1, d2 = one(a) - one(b), two(a) - two(b)
        worst = max(worst, abs(d1 - d2).max()); n += len(d1)
        flips += int(((d1 < -1) != (d2 < -1)).sum() + ((abs(d1) > 1) != (abs(d2) > 1)).sum())
print('gains', n, 'largest difference of a gain, mm', worst, 'counted on one side only', flips)
# constructed: is there a deletion that one side counts and the other does not?
found = 0
y = np.zeros((1, 30, 2))
for k in range(200000):
    base = g.uniform(.5, 3., 30)
    s = np.zeros((1, 30, 2)); s[0, :, 0] = base
    t = s.copy(); t[0, :, 0] = base + .001                  # every frame 1 mm farther: gain = -1 mm but for the last digits
    f1 = lambda q: float((1000 * np.linalg.norm(q - y, axis=-1).mean(axis=-1))[0])
    f2 = lambda q: float((1000.0 * np.linalg.norm(q - y, axis=-1).sum(axis=-1) / 30)[0])
    if k < 3: print('  example', f1(s) - f1(t), f2(s) - f2(t))
    found += (f1(s) - f1(t) < -1) != (f2(s) - f2(t) < -1)
    if k >= 19999: break
print('constructed gains of exactly -1 mm on paper:', k + 1, 'counted by one side only:', found)
