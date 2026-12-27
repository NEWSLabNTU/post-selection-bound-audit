"""Local check (research 11, 2026-12-23): is the registered womdr draws.build_matrix(n) (two integer calls, 2000 then
18000 rows) byte-equal to the Wayformer read's single call PCG64(20261115).integers(0, n, (20000, n), dtype=int64)
(wf16/supervisor.py line 186)?  Pure generator check, no data.  usage: python -I -B test_matrix_split.py <dev35 dir>"""
import hashlib
import sys

import numpy as np

sys.path.insert(0, sys.argv[1])
from womdr import draws  # noqa: E402

print('numpy', np.__version__)
for n in (7, 5858):
    M = draws.build_matrix(n)
    W = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (20000, n), dtype=np.int64)
    a, b = draws.matrix_digest(M), hashlib.sha256(memoryview(np.ascontiguousarray(W)).cast('B')).hexdigest()
    print('n', n, 'equal', bool(np.array_equal(M, W)), 'digests equal', a == b, a)
    del M, W
