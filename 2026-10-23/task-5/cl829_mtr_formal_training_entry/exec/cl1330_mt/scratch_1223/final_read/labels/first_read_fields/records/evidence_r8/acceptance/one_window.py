"""F_endpoint, 5,858 windows, the registered draws: one window alone carries the aggregate. Largest departures over all windows."""
import numpy as np
n = 5858; M = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (2000, n)); s = np.zeros(n); q = np.zeros(n)
for a in M: c = np.bincount(a, minlength=n); s += c; q += c * c
m = s / 2000; sd = np.sqrt(q / 2000 - m * m)
print('replicate mean minus point, in standard errors: largest %.3f (limit .2) | replicate sd over SE: %.3f to %.3f (limits .8, 1.2)' % (abs(m - 1).max(), sd.min(), sd.max()))
