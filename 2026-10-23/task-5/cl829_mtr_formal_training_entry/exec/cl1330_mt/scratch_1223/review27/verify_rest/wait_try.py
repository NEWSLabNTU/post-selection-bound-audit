"""Seed.wait('C_failed') on a disk that takes nothing: is there a HOLD, what does look41 say, what happens when there is room again. wait_try.py <new folder>"""
import errno, json, sys, time
from pathlib import Path
from types import SimpleNamespace as NS
V = Path(__file__).resolve().parent
sys.path[:0] = [str(V / 'copy/code'), str(V / 'copy/watch')]
import common41 as c, seed41, look41
from collections import namedtuple
import look_admin
root, argv = look_admin.make(Path(sys.argv[1]))
full, now, rounds = [True], [1e6], [0]
real_put = seed41.put
def put(p, data):
    if full[0]:
        raise OSError(errno.ENOSPC, 'made up: no room')
    return real_put(p, data)
seed41.put = c.put = put
U = namedtuple('U', 'total used free')
look41.shutil.disk_usage = lambda p: U(1, 1, 0 if full[0] else int(50e9))
look41.processes = lambda: {argv}
class Stop(Exception): pass
def sleep(s):
    now[0] += 30; rounds[0] += 1
    if rounds[0] in (5, 12):
        print('after', rounds[0], 'rounds: HOLD files', [p.name for p in (root / 'admin').glob('HOLD_*')], '| full', full[0]); print('look41 exit', look41.look(root)[1], '|', look41.look(root)[0][-1])
        full[0] = False
    if rounds[0] == 12: raise Stop
seed41.time = NS(time=lambda: now[0], sleep=sleep)
s = object.__new__(seed41.Seed)
s.r = NS(path=lambda k, seed, n=None: root / 'admin' / ('%s_%d_%02d.json' % (k, seed, n)), orders=root / 'orders', doc=dict(run='made', poll_seconds=1))
s.seed, s.holds, s.folders, s.owed, s.notes = 20261006, 0, [], None, 0
try:
    s.wait('C_failed', ('stage', 'accept'), fault=dict(kind='OSError'), differs=[])
except Stop:
    pass
