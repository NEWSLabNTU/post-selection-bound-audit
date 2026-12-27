"""Small states of seed41, my own cases. Usage: small.py <code folder> <new folder>"""
import subprocess, sys, os, json
from pathlib import Path
from types import SimpleNamespace as NS
sys.path[:0] = [sys.argv[1]]
import common41 as c, parent41, seed41, store41
from store41 import sha, wire
W, S = Path(sys.argv[2]).resolve(), 20261006
W.mkdir(mode=0o700)
rput, rsync, rtime, rrename = store41.put, store41.sync, seed41.time, os.rename
ALLF = ('F', 'F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint')

class Stop(BaseException): pass

def world(name, lacking=()):
    root = W / name
    root.mkdir(mode=0o700)
    for x in ('admin', 'orders', 'joint'): (root / x).mkdir(mode=0o700)
    rel = NS(doc=dict(root=str(root), spare_root='none', run=name, poll_seconds=.0), sha='ab' * 32, mode='made-up')
    r = c.Run(rel)
    rput(r.path('ACCESS', S), wire(dict(made='up')))
    s = seed41.Seed.__new__(seed41.Seed)
    s.r, s.seed, s.t0, s.holds, s.folders, s.notes, s.owed = r, S, 0., 0, [root / 'stage_01'], 0, None
    s.truth, s.src = NS(opened=True, scanned=[1], unannotated=0), NS(files=NS(files=1, bytes=1))
    good = dict(status='complete')
    rec = {k: 'cd' * 32 for k in ALLF if k not in lacking}
    out = NS(seed=S, index='x', receipts=rec, failure=None, record_error=None, unrecorded={}, item12=None, projection=good, profile=good, endpoint=good, profile_C=None,
             stored=dict(F_projection=good, F_profile=good, F_endpoint=good))
    s.stage = lambda: out
    return s, r, rel, out

def answer(rc, out):
    subprocess.run = lambda *a, **k: subprocess.CompletedProcess(a[0], rc, out, b'')

class Clock:
    def __init__(self, turn=None): self.now, self.n, self.turn = 1e9, 0, turn
    def time(self): self.now += 31; return self.now
    def sleep(self, x):
        self.n += 1
        if self.turn: self.turn(self.n)
    def __getattr__(self, k): return getattr(rtime, k)

def puts(f): c.put = seed41.put = f
def reset(): puts(rput); c.sync = rsync; seed41.time = rtime; c.say = say
say = c.say
quiet = lambda **k: None
c.say = quiet
names = lambda r, g: sorted(p.name for p in r.admin.glob(g))

print('P1 note() after the stage raises MemoryError: what the person is offered, and what is on disk')
s, r, rel, out = world('p1', lacking=('F_acted',))
def nomem(path, data):
    if path.name.startswith('STATE') and not hit: hit.append(1); raise MemoryError()
    return rput(path, data)
hit = []; puts(nomem)
offered = []
s.wait = lambda state, allowed, **m: offered.append((state, allowed)) or dict(action='end')
try: print('   run returned', s.run())
except BaseException as e: print('   run raised', type(e).__name__, '-> main: wait(unexpected, (end,))')
print('   states', names(r, 'STATE*'), 'owed', s.owed is not None, 'offered', offered)
reset(); c.say = quiet

print('P2 STATE cannot be written but HOLD can; the person says end')
s, r, rel, out = world('p2', lacking=('F_acted',))
def nostate(path, data):
    if path.name.startswith('STATE'): raise OSError(28, 'made-up')
    return rput(path, data)
puts(nostate)
s.finish = lambda o, spare=False: None
def turn(n):
    h = r.path('HOLD', S, 1)
    if h.exists(): (r.orders / ('ORDER_%d_01.json' % S)).write_bytes(wire(dict(seed=S, hold=sha(h.read_bytes()), action='end', by='x')))
    if n > 50: raise Stop()
seed41.time = Clock(turn)
print('   run returned', s.run(), 'owed', s.owed is not None, 'states', names(r, 'STATE_*.json'), 'holds', names(r, 'HOLD*.json'))
reset(); c.say = quiet

print('P3 every retried state is the present one; numbers after failures; which one close() reads')
s, r, rel, out = world('p3', lacking=('F_acted', 'F_statistics'))
wrong, calls = [], []
def some(path, data):
    if path.name.startswith('STATE'):
        calls.append(path.name)
        x = json.loads(data)
        if x['handed']['receipts'] != out.receipts or x['folders'] != [str(f) for f in s.folders]: wrong.append(path.name)
        if len(calls) % 3: raise OSError(28, 'made-up')
    return rput(path, data)
puts(some)
def fin(o, spare=False):
    s.folders.append(r.root / ('finish_%02d' % len(s.folders)))
    if len(s.folders) == 4: o.receipts['F_acted_3'] = 'ef' * 32
    if len(s.folders) == 6: o.receipts['F_statistics_3'] = 'ef' * 32
    if len(s.folders) % 2: raise store41.Refused('made-up')
s.finish = fin
def turn(n):
    if n % 4 == 0:
        h = r.path('HOLD', S, s.holds)
        if h.exists():
            o = r.orders / ('ORDER_%d_%02d.json' % (S, s.holds))
            if not o.exists(): o.write_bytes(wire(dict(seed=S, hold=sha(h.read_bytes()), action='finish', by='x')))
    if n > 500: raise Stop()
seed41.time = Clock(turn)
answer(0, b'x\nF ACCEPTED, C accepted\n')
rc = s.run()
reset(); c.say = quiet
last = sorted(r.admin.glob('STATE_*.json'), key=lambda p: int(p.stem.split('_')[2]))
print('   rc', rc, 'tries', len(calls), 'whole', [p.name[15:-5] for p in last], 'states not the present one', wrong, 'open of each', [json.loads(p.read_bytes())['open'] for p in last])

print('P4 HANDED in place, folder sync fails once, in close()')
s, r, rel, out = world('p4'); s.note(out)
answer(0, b'x\nF ACCEPTED, C accepted\n')
n = []
def sy(folder):
    if r.path('HANDED', S).exists() and not n: n.append(1); raise OSError(5, 'made-up')
    return rsync(folder)
c.sync = sy
try: print('   close returned', seed41.close(rel, S))
except BaseException as e: print('   close raised', type(e).__name__, '; the parent sees the seed as done:', parent41.done(r, rel, str(S)))
reset(); c.say = quiet

print('P5 a disk that takes part of every file and then fails, a person away for 3000 minutes')
s, r, rel, out = world('p5', lacking=('F_acted',))
s.finish = lambda o, spare=False: None
def part(path, data):
    f = store41.create(path)
    try:
        with f: f.write(data[:100]); raise OSError(28, 'made-up')
    except BaseException: store41.aside(path); raise
puts(part)
def turn(n):
    if n >= 1500: raise Stop()
seed41.time = Clock(turn)
t = rtime.time()
try: s.run()
except Stop: pass
f = list(r.admin.iterdir())
print('   files', len(f), 'bytes', sum(p.stat().st_size for p in f), 'whole states', names(r, 'STATE_*.json'), 'seconds', round(rtime.time() - t, 1), 'number reached', s.notes)
reset(); c.say = quiet

print('P6 rename of STATE fails (part stays whole under .new_1), then room')
s, r, rel, out = world('p6')
k = []
def ren(a, b):
    if '.new_' in str(a) and str(b).endswith('.json') and len(k) < 2: k.append(1); raise OSError(5, 'made-up')
    return rrename(a, b)
os.rename = ren
s.note(out); a = s.owed is out; s.note(out); s.note(out); os.rename = rrename
print('   owed after the first', a, 'after the third', s.owed, names(r, 'STATE*'))
