"""Small states of seed41 without a stage. Usage: unit.py <code folder> <new folder>"""
import json, os, subprocess, sys
from pathlib import Path
from types import SimpleNamespace as NS
sys.path[:0] = [sys.argv[1]]
import common41 as c, seed41, store41, parent41
import staged_r10 as staged
from store41 import wire, sha, fresh
W = Path(sys.argv[2]).resolve(); W.mkdir(mode=0o700)
S = 20261006
right_run, right_put, right_sync, right_time = subprocess.run, c.put, c.sync, seed41.time

def world(name, product=True, lasting=()):
    root = W / name; root.mkdir(mode=0o700)
    for x in ('admin', 'orders', 'joint'): (root / x).mkdir(mode=0o700)
    rel = NS(doc=dict(root=str(root), spare_root='none', run=name, poll_seconds=.01), sha='ab' * 32, mode='made-up')
    r = c.Run(rel)
    store41.put(r.path('ACCESS', S), wire(dict(made='up')))
    s = seed41.Seed.__new__(seed41.Seed)
    s.r, s.seed, s.t0, s.holds, s.folders, s.notes = r, S, 0., 0, [root / 'stage_01'], 0
    s.truth, s.src = NS(opened=True, scanned=[1], unannotated=0), NS(files=NS(files=1, bytes=1))
    good = dict(status='complete')
    rec = {k: 'cd' * 32 for k in ('F', 'F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint') if product or k != 'F_product'}
    out = NS(seed=S, index='x', receipts=rec, failure=None, record_error=None, unrecorded={}, item12=None, projection=good, profile=good, endpoint=good, profile_C=None,
             stored=dict(F_projection=good, F_profile=good, F_endpoint=good))
    s.stage = lambda: out
    return s, r, rel, out

def answer(rc, out=b''):
    subprocess.run = lambda *a, **k: subprocess.CompletedProcess(a[0], rc, out, b'F ACCEPTED, C accepted\n')
class Stop(BaseException): pass
def names(r): return sorted(p.name for p in r.admin.iterdir())

print('--- 1 verdict line')
s, r, rel, out = world('verdict')
for label, rc, o in (('unix', 0, b'seed\nF ACCEPTED, C accepted\n'), ('windows', 0, b'seed\r\nF ACCEPTED, C accepted\r\n'), ('no C', 3, b'seed\nF ACCEPTED, C not there\n'), ('refused', 1, b'seed\nREFUSED x\nF REFUSED, C accepted\n'),
                     ('C refused', 1, b'seed\nF ACCEPTED, C refused\n'), ('killed after print', -9, b'seed\nF ACCEPTED, C accepted\n'), ('import dies, words on stderr only', 1, b''), ('verdict inside a reason, then cut', 1, b'REFUSED F REFUSED, C accepted\nREFUS'),
                     ('usage exit 2', 2, b'F ACCEPTED, C accepted\n'), ('flush failed 120', 120, b'F ACCEPTED, C accepted\n')):
    answer(rc, o); print('  %-36s rc %4d ->' % (label, rc), seed41.acceptance(r, S, []))

print('--- 2 the root is full when everything is sealed; the process dies while it waits')
s, r, rel, out = world('full')
full, asked = [True], []
def no_room(path, data):
    if full[0]: raise OSError(28, 'No space left on device')
    return right_put(path, data)
c.put = seed41.put = no_room
answer(0, b'seed\nF ACCEPTED, C accepted\n')
class Clock:                                            # one minute a step, so that HOLD is tried again at once
    now = 1e9
    def time(self): Clock.now += 61; return Clock.now
    def sleep(self, x):
        asked.append(1)
        if len(asked) == 3: full[0] = False              # room again
        if len(asked) == 8: raise Stop()                 # the process is gone
    def __getattr__(self, k): return getattr(right_time, k)
seed41.time = Clock()
try: s.run()
except Stop: pass
seed41.time = right_time; c.put = seed41.put = right_put
print('  open', staged.unfinished(out), '| admin', names(r))
try: parent41.step(r, rel, str(S), ())
except Exception as e: print('  the same line again:', type(e).__name__, e)

print('--- 3 HANDED is renamed, then the sync of the folder fails once')
s, r, rel, out = world('sync')
answer(0, b'seed\nF ACCEPTED, C accepted\n')
def sync(folder):
    if r.path('HANDED', S).exists() and not fired:
        fired.append(1); raise OSError(5, 'Input/output error')
    return right_sync(folder)
fired, holds = [], []
c.sync = sync
def wait(state, allowed, **more):
    holds.append((state, allowed, more['fault']['kind']))
    if len(holds) == 5: raise Stop()
    return dict(action='finish')
s.wait = wait
try: print('  run ->', s.run())
except Stop: print('  five times asked and answered with finish:', holds)
print('  HANDED there and whole:', r.path('HANDED', S).exists(), store41.read_json(r.path('HANDED', S))['acceptance'], '| parent done():', parent41.done(r, rel, str(S)))
c.sync = right_sync

print('--- 4 closing without F_product, with a right order')
s, r, rel, out = world('noproduct', product=False)
s.note(out); answer(1, b'seed\nREFUSED F_product\nF REFUSED, C accepted\n')
st = sorted(r.admin.glob('STATE_*'))[-1]
store41.put(r.orders / ('ORDER_%d_close.json' % S), wire(dict(seed=S, hold=sha(st.read_bytes()), action='accept', by='x')))
try: print('  closed', seed41.close(rel, S))
except Exception as e: print('  refused', e, '| HANDED', r.path('HANDED', S).exists())

print('--- 5 states above 99 and left-over parts')
s, r, rel, out = world('many')
s.notes = 98
for k in range(3): s.folders.append(r.root / ('f%d' % k)); s.note(out)
(r.admin / 'STATE_20261006_102.json.new_1').write_bytes(b'{'); (r.admin / 'HANDED_20261006.json.new_1').write_bytes(b'{')
answer(0, b'seed\nF ACCEPTED, C accepted\n')
print('  states', [x for x in names(r) if x.startswith('STATE')], '| done before', parent41.done(r, rel, str(S)))
print('  close', seed41.close(rel, S), [Path(x).name for x in store41.read_json(r.path('HANDED', S))['folders']], [x for x in names(r) if x.startswith('HANDED')])

print('--- 6 closing without a verdict, with a right order')
s, r, rel, out = world('noverdict'); s.note(out); answer(-9)
st = sorted(r.admin.glob('STATE_*'))[-1]
store41.put(r.orders / ('ORDER_%d_close.json' % S), wire(dict(seed=S, hold=sha(st.read_bytes()), action='accept', by='x')))
try: print('  closed', seed41.close(rel, S))
except Exception as e: print('  refused', e, '| HANDED', r.path('HANDED', S).exists())
answer(0, b'F ACCEPTED, C accepted\n'); print('  next start', seed41.close(rel, S), store41.read_json(r.path('HANDED', S))['judged'])
