"""EVIDENCE row 23 of part two: can the digest that F_statistics keeps under table/resampling be had before the first read, without F_statistics.
Only the registered public draws (seed 20261115, 5,858 windows). No label, no ledger, no record is opened. Written the way common41.registered() and
items18_k31.cl197_bootstrap() write it: int16 rows in blocks of 100, the first 2,000 rows as little-endian int64."""
from hashlib import sha256

import numpy as np

n = 5858
rng = np.random.Generator(np.random.PCG64(20261115))
out = np.empty((2000, n), np.int16)
for k in range(0, 2000, 100):
    out[k:k + 100] = rng.integers(0, n, size=(100, n))
print('numpy', np.__version__, '| rows', out.shape, '| largest', int(out.max()))
print('indices_sha256', sha256(np.ascontiguousarray(out, dtype='<i8').tobytes()).hexdigest())
