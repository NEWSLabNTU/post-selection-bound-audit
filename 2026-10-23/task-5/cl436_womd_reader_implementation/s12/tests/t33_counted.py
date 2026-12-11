"""CL436 supplement 12, item 3 (A1): the packaged counting entry with a fault where item 12 records the donor draws.
Stand-in only; not a package member.

  python -B t33_counted.py --inject-item12 NAME --count-out FILE -- <womdr.entry arguments>     started in the package root

NAME is one of the three guarded places:
  donor_record_init     the allocation of the record raises MemoryError
  donor_record_copy     the third per-window copy raises MemoryError, so a partial record exists when it fails
  donor_record_digest   the digest over the finished record raises RuntimeError
The fault is counted in the host scope as `injected:NAME`; the copy also counts every attempt as `attempt:NAME`.
"""
import os
import sys

import numpy as np

i = sys.argv.index('--inject-item12')
NAME = sys.argv[i + 1]
del sys.argv[i:i + 2]
sys.path[0] = os.getcwd()                                 # the package root, as `python -m standin.entry_counted`

from standin import entry_counted as EC                   # noqa: E402


class Numpy:
    """numpy as item 12 sees it, with one call that raises."""

    def __init__(self):
        self.copies = 0

    def __getattr__(self, name):
        return getattr(np, name)

    def zeros(self, shape, *a, **kw):
        if NAME == 'donor_record_init' and shape == 0 and kw.get('dtype') is np.int64:
            EC.bump('injected:' + NAME)
            raise MemoryError('injected')
        return np.zeros(shape, *a, **kw)

    def array(self, obj, *a, **kw):
        if NAME == 'donor_record_copy' and kw.get('copy') is True and kw.get('dtype') is np.int64:
            EC.bump('attempt:' + NAME)
            self.copies += 1
            if self.copies == 3:
                EC.bump('injected:' + NAME)
                raise MemoryError('injected')
        return np.array(obj, *a, **kw)


packaged_install = EC.install


def install(inject):
    packaged_install(inject)
    from womdr import item12
    if NAME in ('donor_record_init', 'donor_record_copy'):
        item12.np = Numpy()
    elif NAME == 'donor_record_digest':
        def digest(*a, **kw):
            EC.bump('injected:' + NAME)
            raise RuntimeError('injected')
        item12.donor_sequence_sha256 = digest
    else:
        raise SystemExit('unknown injection')


EC.install = install
sys.exit(EC.main())
