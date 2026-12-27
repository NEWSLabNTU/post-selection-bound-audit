"""look41 for a user who may not enter admin/ (0700 of somebody else): every stat and listing below it raises EACCES, as on Linux."""
import errno, os, sys
from pathlib import Path
V = Path(__file__).resolve().parent
sys.path.insert(0, str(V / 'copy/watch'))
import look41
root = V / 'lc1/c4'
shut = str(root / 'admin')
stat, scandir = os.stat, os.scandir
def s(p, *a, **k):
    if str(p).startswith(shut + os.sep): raise PermissionError(errno.EACCES, 'made up')
    return stat(p, *a, **k)
def d(p='.', *a):
    if str(p).startswith(shut): raise PermissionError(errno.EACCES, 'made up')
    return scandir(p, *a)
os.stat, os.scandir = s, d
try:
    print('exit', look41.main(root))
except BaseException as e:
    print('ends with', type(e).__name__)
