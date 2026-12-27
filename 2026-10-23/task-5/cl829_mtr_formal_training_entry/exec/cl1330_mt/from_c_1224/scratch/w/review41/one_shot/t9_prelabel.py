"""The second of the three prelabel processes cannot be started; the same line at once again, and once more."""
import errno
from kit import *
here = new('pre')
path, sha = issue(here)
root = here / 'root'
right, n = parent41.start, []


def start(r, name, *a):
    n.append(name)
    if len(n) == 2:
        raise OSError(errno.EAGAIN, 'Resource temporarily unavailable')
    return right(r, name, *a)


parent41.start = start
try:
    parent41.main(str(path), sha, 'prelabel')
except Exception as e:
    print('     first line:', type(e).__name__, '| started', n)
parent41.start = right
call(path, sha, 'prelabel')
call(path, sha, 'prelabel')
listing(root, 'PRELABEL*'); listing(root, 'ACCESS*')
