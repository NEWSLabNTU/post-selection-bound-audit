"""A disk that is full, or a kill, while the entry makes the run's root."""
import errno
from kit import *
for label, stop in (('RELEASE.json cannot be written', 'RELEASE.json'), ('the third folder cannot be made', 'joint')):
    print('==', label)
    here = new('half_root')
    path, sha = issue(here)
    rel = c.release(path, sha)
    put, fresh = parent41.put, parent41.fresh

    def full(p, data):
        raise OSError(errno.ENOSPC, 'No space left on device')

    def none(parent, name):
        if name == stop:
            raise OSError(errno.ENOSPC, 'No space left on device')
        return fresh(parent, name)
    if stop == 'RELEASE.json':
        parent41.put = full
    parent41.fresh = none
    try:
        parent41.prepare(rel, str(path))
    except OSError as e:
        print('     first start stopped by', e)
    parent41.put, parent41.fresh = put, fresh
    print('     on disk:', sorted(p.name for p in (here / 'root').iterdir()))
    print('     now the disk has room again')
    call(path, sha, 'check')
    call(path, sha, 'all')
    opened(here)
