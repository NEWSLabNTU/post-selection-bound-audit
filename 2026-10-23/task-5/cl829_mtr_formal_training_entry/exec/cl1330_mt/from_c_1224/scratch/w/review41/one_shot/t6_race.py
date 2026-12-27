"""The parent dies while seed 06 still loads (no access yet); the same line is given again. Then: an EXIT and a START that cannot be written."""
import errno
from kit import *
here = new('race')
path, sha = issue(here, faults={'seed_20261006': ['slow:5']})
root = here / 'root'
admin = root / 'admin'
prelabelled(path, sha)
p = run41.entry(path, sha, '20261006')
until(admin / 'START_20261006_01.json')
until(here / 'SLOW')
p.kill(); p.communicate()
print('== parent dead before the access; the same line again')
call(path, sha, 'all')
said(root, '20261006_02.out')
until(admin / 'HANDED_20261006.json')
time.sleep(1)
said(root, '20261006_01.out')
print('     folders:', sorted(q.name for q in (root / 'records_20261006').iterdir()), '| ACCESS', len(list(admin.glob('ACCESS*'))))
opened(here)
print('== EXIT of 07 cannot be written')
put = parent41.put


def full(name):
    def f(q, data):
        if Path(q).name.startswith(name):
            raise OSError(errno.ENOSPC, 'No space left on device')
        return put(q, data)
    return f


for name in ('START_20261007', 'EXIT_20261007'):
    parent41.put = full(name)
    try:
        rc = parent41.main(str(path), sha, '20261007')
    except Exception as e:
        rc = type(e).__name__
    print('     ', name, 'full ->', rc, '| HANDED', (admin / 'HANDED_20261007.json').exists())
parent41.put = put
call(path, sha, '20261007')
opened(here)
