"""CL447 supplement 13 step 1.3: numpy default argsort on fixed synthetic keys with exact ties (no data is read).
Descriptive: the digest of the returned order per (dtype, n), so hosts and dispatch settings can be compared."""
import hashlib, json
import numpy as np
out = {}
for dt in ('<f8', '<f4'):
    for n in (16, 57, 200, 1000):
        h = hashlib.sha256()
        for s in range(200):
            state = np.random.RandomState(s)
            k = state.randint(0, max(2, n // 3), n).astype(dt)
            k[state.randint(0, n, n // 4)] = 1e10
            h.update(np.argsort(k).astype('<i8').tobytes())
        out['%s n=%d' % (dt, n)] = h.hexdigest()[:16]
print('ARGSORT ' + json.dumps({'numpy': np.__version__, 'orders': out}, sort_keys=True))
