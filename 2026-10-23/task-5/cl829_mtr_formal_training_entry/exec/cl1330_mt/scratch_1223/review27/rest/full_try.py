"""A disk that is full while the seed holds with F_product sealed: what the seed leaves, what look41 says. Then answers of answer41, and a repaired look41. Usage: full_try.py <run41 base> <new folder>"""
import json, os, shutil, subprocess, sys, time
from pathlib import Path
from types import SimpleNamespace as NS
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / 'pkg/watch'), str(HERE / 'pkg/code')]
import look41, seed41, common41 as c
BASE, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir()
J = lambda p: json.loads(Path(p).read_bytes())
src = max((p for p in BASE.glob('C_again_[0-9]*') if (p / 'root/admin/HANDED_20261008.json').exists()), key=lambda p: int(p.name.rsplit('_', 1)[1])) / 'root'
keep = ('RELEASE', 'PRELABEL', 'START_prelabel', 'EXIT_prelabel', 'START_20261006', 'ACCESS_20261006')
r = OUT / 'root'; (r / 'orders').mkdir(parents=True)
shutil.copytree(src / 'admin', r / 'admin', ignore=lambda d, n: [x for x in n if not x.startswith(keep)])
b = (src / 'admin/STORE_20261006.jsonl').read_bytes().split(b'\n')
k = next(i for i, x in enumerate(b) if json.loads(x)['event'] == 'failed')      # up to the line that says C failed
(r / 'admin/STORE_20261006.jsonl').write_bytes(b'\n'.join(b[:k + 1]) + b'\n')
class Stop(BaseException): pass
s = seed41.Seed.__new__(seed41.Seed)
s.r, s.seed, s.holds, s.folders, s.owed = NS(doc=dict(run='x', poll_seconds=.01), orders=r / 'orders', path=lambda kind, seed, k: r / 'admin' / ('%s_%s_%02d.json' % (kind, seed, k))), 20261006, 0, [], None
def no_room(path, data): raise OSError(28, 'No space left on device')
real, turns = seed41.time, []
def nap(x):
    turns.append(1)
    if len(turns) == 5: raise Stop()
seed41.put, now = no_room, [1e9]
def clock(): now[0] += 61; return now[0]
seed41.time = NS(time=clock, sleep=nap)
print('the seed says:')
try: s.wait('C_failed', ('stage', 'accept'), fault=dict(kind='OSError'))
except Stop: pass
seed41.time = real
print('HOLD files after 5 rounds:', [p.name for p in (r / 'admin').glob('HOLD*')])
argv = tuple(J(r / 'admin/START_20261006_01.json')['argv'])
look41.processes = lambda: {argv}
right = look41.shutil.disk_usage
look41.shutil.disk_usage = lambda p: right(p)._replace(free=0)
lines, code, _ = look41.look(r)
look41.shutil.disk_usage = right
print('look41: exit', code, '|', lines[-2][:200], '|', lines[-1])
P = [sys.executable, '-B', '-s', '-X', 'utf8']
f = HERE / 'look_01/first_start_refused_then_hold'
t = time.time()
x = subprocess.run([*P, str(HERE / 'pkg/watch/look41.py'), str(f), '11'], capture_output=True, text=True, encoding='utf-8')
print('staying 11 s beside the HOLD of the second start: exit', x.returncode, 'after %.0f s' % (time.time() - t), '|', x.stdout.splitlines()[-1])
