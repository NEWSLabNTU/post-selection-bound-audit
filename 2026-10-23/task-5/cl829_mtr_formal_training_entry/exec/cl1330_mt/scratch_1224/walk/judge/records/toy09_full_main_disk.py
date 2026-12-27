"""Toy for finding 9 and 13, made-up data only, nothing of seed41 or parent41 is started as a program.
The main disk of a made-up run refuses every write from the first try of F_product on (create, mkdir, append, rename); it can still be read.
The spare disk is fine. Seed.run() with the real staged_r11.finish(), store41, common41.whole/put/line, on a made-up stage result.
  a  C broke off too (its first write fails): is F_product sealed on the spare disk, and what is asked
  b  the process dies there, the main disk has room again: does close() find the product
  c  mkdir on the main disk works, file writes do not
  d  the main disk cannot even be listed
  e  both disks refuse, then the main disk has room: what the first and the second 'finish' of a person do
  13 only F_decision is missing: does anything ask for it
Usage: toy09_full_main_disk.py <new folder>"""
import errno
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace as NS

CODE = Path(__file__).resolve().parents[4] / 'first_read_final' / 'code'
sys.path[:0] = [str(CODE)]
import numpy as np
import common41 as c
import seed41
import staged_r11 as staged
import store41
from store41 import sha, wire

W, S, N = Path(sys.argv[1]).resolve(), 20261006, 12
W.mkdir()
FULL = []                                                # folders that refuse every write now
DEAD = []                                                # folders that cannot be listed
o_open, o_mkdir, o_rename, o_scan, o_list = os.open, os.mkdir, os.rename, os.scandir, os.listdir
under = lambda p, places: any(Path(str(p)).resolve().is_relative_to(x) for x in places)


def no_room(p):
    raise OSError(errno.ENOSPC, 'made-up')


def f_open(p, flags, *a, **k):
    if flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT) and under(p, FULL):
        no_room(p)
    return o_open(p, flags, *a, **k)


def f_mkdir(p, *a, **k):
    if under(p, FULL) and not ALLOW_MKDIR:
        no_room(p)
    return o_mkdir(p, *a, **k)


def f_rename(a, b, *x, **k):
    if under(b, FULL):
        no_room(b)
    return o_rename(a, b, *x, **k)


def f_list(p='.'):
    if under(p, DEAD):
        raise OSError(errno.EIO, 'made-up')
    return o_list(p)


def f_scan(p='.'):
    if under(p, DEAD):
        raise OSError(errno.EIO, 'made-up')
    return o_scan(p)


ALLOW_MKDIR = False
os.open, os.mkdir, os.rename, os.listdir, os.scandir = f_open, f_mkdir, f_rename, f_list, f_scan


class Stop(BaseException):
    pass


DRAWS = c.registered(N)


def world(name, C=True, lacking=None):
    root, spare = W / name / 'root', W / name / 'spare'
    for p in (W / name, root, spare, spare / name, *(root / x for x in ('admin', 'orders', 'joint'))):
        o_mkdir(p, 0o700)
    rel = NS(doc=dict(root=str(root), spare_root=str(spare), run=name, poll_seconds=.01), sha='ab' * 32, mode='made-up')
    r = c.Run(rel)
    store41.put(r.path('ACCESS', S), wire(dict(made='up')))
    index = 'cd' * 32
    store41.put(r.path('PRELABEL', S), wire(dict(index=index)))
    s = seed41.Seed.__new__(seed41.Seed)
    s.r, s.seed, s.t0, s.holds, s.folders, s.notes, s.owed = r, S, 0., 0, [], 0, None
    s.truth, s.src, s.draws = NS(opened=True, scanned=[1], unannotated=3, unresolved=4, source=NS()), NS(files=NS(files=1, bytes=1)), DRAWS
    s.log = c.line(r.admin / ('STORE_%d.jsonl' % S))
    for b in (False, True):
        r.records(S, b).mkdir(mode=0o700)
    good = dict(status='complete')
    c.again = lambda *a: iter(())                        # never consumed here: no analysis is to be computed again

    def stage():
        """F sealed as the real sink does it, then the disk is full; the rest as staged_r11.seed_stage() goes on, by its own functions."""
        sink, where = s.folder('stage')
        s.folders = [where]
        h = sink.begin_exclusive(S, 'F')
        blob = wire(dict(version=2, seed=S, arm='F')) + b'x' * 100
        h.write(blob)
        out = NS(seed=S, index=index, receipts=dict(F=h.seal_and_verify(sha(blob))), errors=np.arange(N) * 1., gate={'E': {'n': 3}}, product=NS(gate={'n': N, 'pass': False}),
                 native27=None, executed=None, C=None, failure=None, record_error=None, unrecorded={}, item12=None, projection=good, profile=good, endpoint=good, profile_C=None,
                 held=None, stored={}, failure_at=None)
        if lacking is None:
            FULL.append(root)
        z = NS(fit=None, gate={'pass': False})
        held = NS(scored={}, core=None, ids=tuple('w%d' % i for i in range(N)), z=z, rows=None, beside_F=None, seen={})
        staged.keep(out, sink, 'F_product', lambda: staged.product_record(out, DRAWS))
        staged.keep(out, sink, 'F_statistics', lambda: staged.statistics_record(out, z))
        staged.keep(out, sink, 'F_acted', lambda: staged.acted_record(out, z))
        staged.keep(out, sink, 'F_decision', (lambda: 1 / 0) if lacking else (lambda: staged.decision42.record(out, z, {})))
        staged.store(out, sink, staged.THREE)
        if staged.unfinished(out):
            out.held = held
        if C:
            try:
                staged.Journal(sink, S, 'C', 'ef' * 32, 'ef' * 32, index, out.receipts['F'])
            except Exception as e:                       # staged_r11.py:479-487
                out.failure = type(e).__name__
                out.failure_at = dict(kind=out.failure, word='none', where=staged.places(e.__traceback__)[-6:])
                try:
                    sink.failed(S, 'C', out.failure)
                except Exception as fault:
                    out.record_error = type(fault).__name__
        s.out = out
        return out
    s.stage = stage
    return s, r, rel


def show(s, r, label):
    print('  %s: files on the main disk %s | on the spare disk %s' % (label, sorted(p.relative_to(r.root).as_posix() for p in r.root.rglob('*') if p.is_file()),
                                                                   sorted(p.relative_to(r.spare).as_posix() for p in r.spare.rglob('*') if p.is_file())))


said = []
c.say = lambda **k: said.append({x: k[x] for x in ('state', 'why', 'open', 'action', 'category', 'rc') if x in k})
subprocess.run = lambda *a, **k: subprocess.CompletedProcess(a[0], 0, b'seed\nF ACCEPTED, C not due\n', b'')


def asking(s, script):
    """wait() itself is used; its sleep plays the person or the death."""
    turns = []
    sleep = seed41.time.sleep

    class T:
        def __getattr__(self, k):
            return getattr(REAL, k)

        def sleep(self, x):
            turns.append(1)
            if not script:
                raise Stop()
            script.pop(0)()
    seed41.time = T()


REAL = seed41.time

print('== a, b: every write to the main disk refused, spare disk fine, C broke off as well')
s, r, rel = world('ab')
asking(s, [])
try:
    print('  run() returned', s.run())
except Stop:
    print('  the process waits, and is gone there')
print('  said', said)
print('  F_product is sealed as', staged.kept(s.out.receipts, 'F_product'), '| open', staged.unfinished(s.out), '| failure of C', s.out.failure, '| record_error', s.out.record_error)
print('  tries that failed', {k: v for k, v in s.out.unrecorded.items() if k.startswith('F_product')})
show(s, r, 'then')
FULL.clear()
seed41.opens = seed41.opens
said.clear()
try:
    print('  close():', seed41.close(rel, S))
except store41.Refused as e:
    print('  close() refused:', e)
print('  said', said)
for p in sorted(r.admin.glob('HANDED*')) + sorted(r.admin.glob('STATE*')):
    x = store41.read_json(p)
    print('  ', p.name, [Path(f).name for f in x['folders']], 'open', x['open'], 'unannotated', x['unannotated'], 'unresolved', x['unresolved'])

print('== c: mkdir works on the main disk, no file does')
ALLOW_MKDIR = True
said.clear()
s, r, rel = world('c', C=False)
asking(s, [])
try:
    print('  run() returned', s.run())
except Stop:
    print('  the process waits, and is gone there')
print('  said', said)
print('  F_product is sealed as', staged.kept(s.out.receipts, 'F_product'), '| open', staged.unfinished(s.out))
show(s, r, 'then')
FULL.clear()
ALLOW_MKDIR = False

print('== d: the main disk refuses writes and cannot be listed either')
said.clear()
s, r, rel = world('d', C=False)
stage = s.stage


def then_dead():
    out = stage()
    DEAD.append(r.root)
    return out


s.stage = then_dead
asking(s, [])
try:
    print('  run() returned', s.run())
except Stop:
    print('  the process waits, and is gone there')
print('  said', said)
DEAD.clear()
print('  F_product is sealed as', staged.kept(s.out.receipts, 'F_product'), '| open', staged.unfinished(s.out))
FULL.clear()

print('== e: both disks refuse; the spare one has room again while it waits; a person says finish twice')
said.clear()
s, r, rel = world('e', C=False)
stage = s.stage


def both():
    out = stage()
    FULL.append(r.spare)
    return out


s.stage, waits = both, []


def wait(state, allowed, **more):
    waits.append((state, allowed, more.get('open'), {k: v for k, v in (more.get('unrecorded') or {}).items() if k.startswith('F_product')}))
    if len(waits) == 1:
        FULL.remove(r.spare)
    if len(waits) == 4:
        raise Stop()
    return dict(action='finish')


s.wait = wait
try:
    print('  run() returned', s.run())
except Stop:
    print('  stopped at the fourth question')
for w in waits:
    print('  asked', w)
print('  F_product is sealed as', staged.kept(s.out.receipts, 'F_product'))
FULL.clear()

print('== 13: everything is written, F_decision alone cannot be made')
said.clear()
seed41.time = REAL
s, r, rel = world('f', C=False, lacking=True)
calls = []
right = s.finish
s.finish = lambda *a, **k: (calls.append(1), right(*a, **k))
print('  run() returned', s.run(), '| calls of finish()', len(calls), '| holds', s.holds, '| held for finish()', s.out.held)
x = store41.read_json(r.path('HANDED', S))
print('  HANDED: open', x['open'], '| unrecorded', x['handed']['unrecorded'], '| receipts', sorted(x['handed']['receipts']))
print('  STATE:', [p.name for p in sorted(r.admin.glob('STATE*'))], '| keys of HANDED', sorted(x))
try:
    staged.finish(s.out, None, DRAWS)
except Exception as e:
    print('  finish() asked for it by hand:', type(e).__name__)
