"""Made-up data only. No program of the read is started; its functions are called in this process, everything is written below the folder given.
 1  F_product: which names stand in 'unrecorded' when (a) memory is short, (b) the reading back of the sealed bytes fails, (c) the disk says no by another
    error number; and does a later 'finish' of a person still seal it (Seed.run(), Seed.finish(), staged_r11.finish(), store41 as they are; the stage result is made up)
 2  what a file that is gone, and one of a passing fault, are called by ledger41.Files.get()
 3  the name of numpy's own memory error
 4  answer41: the session answered 'stage' for the annotation file; may it answer 'stage' for a shard of F later
 5  which HOLD appears after the main disk had refused every write and has room again (gate passed with C broken off; gate not passed)
Usage: toy_steps_to_32.py <new folder>"""
import errno
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace as NS

BASE = Path(__file__).resolve().parents[4] / 'first_read_final'
sys.path[:0] = [str(BASE / 'code')]
sys.dont_write_bytecode = True
import numpy as np
import common41 as c
import ledger41
import seed41
import staged_r11 as staged
import store41
from store41 import sha, wire

W, S, N = Path(sys.argv[1]).resolve(), 20261006, 12
W.mkdir()
DRAWS = c.registered(N)
subprocess.run = lambda *a, **k: subprocess.CompletedProcess(a[0], 0, b'seed\nF ACCEPTED, C not due\n', b'')
c.say = lambda **k: None


class Stop(BaseException):
    pass


def world(name):
    root, spare = W / name / 'root', W / name / 'spare'
    for p in (W / name, root, spare, spare / name, *(root / x for x in ('admin', 'orders', 'joint'))):
        os.mkdir(p, 0o700)
    rel = NS(doc=dict(root=str(root), spare_root=str(spare), run=name, poll_seconds=.01), sha='ab' * 32, mode='made-up')
    r, index = c.Run(rel), 'cd' * 32
    store41.put(r.path('ACCESS', S), wire(dict(made='up')))
    s = seed41.Seed.__new__(seed41.Seed)
    s.r, s.seed, s.t0, s.holds, s.folders, s.notes, s.owed = r, S, 0., 0, [], 0, None
    s.truth, s.src, s.draws = NS(opened=True, scanned=[1], unannotated=3, unresolved=4, source=NS()), NS(files=NS(files=1, bytes=1)), DRAWS
    s.log = c.line(r.admin / ('STORE_%d.jsonl' % S))
    for b in (False, True):
        r.records(S, b).mkdir(mode=0o700)
    good = dict(status='complete')
    c.again = lambda *a: iter(())

    def stage():
        sink, where = s.folder('stage')
        s.folders = [where]
        h = sink.begin_exclusive(S, 'F')
        blob = wire(dict(version=2, seed=S, arm='F')) + b'x' * 100
        h.write(blob)
        out = NS(seed=S, index=index, receipts=dict(F=h.seal_and_verify(sha(blob))), errors=np.arange(N) * 1., gate={'E': {'n': 3}}, product=NS(gate={'n': N, 'pass': False}),
                 native27=None, executed=None, C=None, failure=None, record_error=None, unrecorded={}, item12=None, projection=good, profile=good, endpoint=good, profile_C=None,
                 held=None, stored={}, failure_at=None)
        z = NS(fit=None, gate={'pass': False})
        staged.keep(out, sink, 'F_product', lambda: staged.product_record(out, DRAWS))
        staged.keep(out, sink, 'F_statistics', lambda: staged.statistics_record(out, z))
        staged.keep(out, sink, 'F_acted', lambda: staged.acted_record(out, z))
        staged.keep(out, sink, 'F_decision', lambda: staged.decision42.record(out, z, {}))
        staged.store(out, sink, staged.THREE)
        if staged.unfinished(out):
            out.held = NS(scored={}, core=None, ids=tuple('w%d' % i for i in range(N)), z=z, rows=None, beside_F=None, seen={})
        s.out = out
        return out
    s.stage = stage
    return s, r


def finishing(s, limit):
    """A person says 'finish' at every records_open; the questions are kept."""
    asked = []

    def wait(state, allowed, **more):
        asked.append((state, allowed, {k: v for k, v in (more.get('unrecorded') or {}).items() if k.startswith('F_product')}))
        if len(asked) > limit:
            raise Stop()
        return dict(action='finish')
    s.wait = wait
    try:
        asked.append(('run() returned', s.run()))
    except Stop:
        asked.append(('stopped',))
    return asked


print('== 1a: no memory while the record is formed, five times, then there is')
right, left = staged.product_record, [7]


def short(*a):
    if left[0]:
        left[0] -= 1
        raise MemoryError()
    return right(*a)


staged.product_record = short
s, r = world('a')
for x in finishing(s, 4):
    print('  ', x)
print('   sealed as', staged.kept(s.out.receipts, 'F_product'))
staged.product_record = right

print('== 1b: the bytes are written, the file cannot be looked at again before the name is given, seven times')
o_lstat, left = os.lstat, [7]


def lstat(p, *a, **k):
    if left[0] and Path(str(p)).name.startswith('F_product') and str(p).endswith('.unsealed') and sys._getframe(1).f_code.co_name == 'opened':
        left[0] -= 1
        raise OSError(errno.EIO, 'made-up')
    return o_lstat(p, *a, **k)


os.lstat = lstat
s, r = world('b')
for x in finishing(s, 4):
    print('  ', x)
print('   sealed as', staged.kept(s.out.receipts, 'F_product'))
os.lstat = o_lstat

print('== 1c: the disk refuses with other error numbers')
o_open = os.open
for n in ('ENOSPC', 'EIO', 'EROFS', 'EACCES', 'ENOENT', 'ETIMEDOUT'):
    print('  ', n, type(OSError(getattr(errno, n), 'made-up')).__name__)

print('== 2: a shard that is gone')
try:
    ledger41.Files().get(W / 'not_there.npz', 'ab' * 32)
except Exception as e:
    print('  ', c.fault(e)['kind'], c.fault(e)['category'])

print('== 3: numpy')
try:
    np.empty(10 ** 15)
except Exception as e:
    print('  ', type(e).__name__, isinstance(e, MemoryError))

print('== 4: the answer tool, the second stage_failed of a seed at quite another step')
spec = importlib.util.spec_from_file_location('answer41', BASE / 'watch' / 'answer41.py')
answer41 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(answer41)
root = W / 'answers'
for p in (root, root / 'admin', root / 'orders'):
    p.mkdir()
(root / 'admin' / 'RELEASE.json').write_bytes(wire(dict(code_root=str(BASE / 'code'))))
for k, f in ((1, dict(kind='MemoryError', category='none', where=[['labels41.py', 296, 'annotations']])), (2, dict(kind='Refused', category='file_unreadable', where=[['main.py', 41, 'summarize_one'], ['ledger41.py', 84, 'get']]))):
    (root / 'admin' / ('HOLD_%d_%02d.json' % (S, k))).write_bytes(wire(dict(seed=S, state='stage_failed', allowed=['stage', 'end'], fault=f)))
    try:
        answer41.main(root, 'HOLD_%d_%02d.json' % (S, k), 'stage', 'session')
    except Exception as e:
        print('   HOLD', k, type(e).__name__, e)

print('== 5: the main disk refuses all writes from F_product on, the spare disk is fine; then there is room again')
o_mkdir, o_rename, FULL = os.mkdir, os.rename, []
under = lambda p: any(Path(str(p)).resolve().is_relative_to(x) for x in FULL)


def no(p):
    raise OSError(errno.ENOSPC, 'made-up')


os.open = lambda p, flags, *a, **k: no(p) if flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT) and under(p) else o_open(p, flags, *a, **k)
os.mkdir = lambda p, *a, **k: no(p) if under(p) else o_mkdir(p, *a, **k)
os.rename = lambda a, b, *x, **k: no(b) if under(b) else o_rename(a, b, *x, **k)
REAL = seed41.time
for name, passed in (('gate passed, C could not begin', True), ('gate not passed', False)):
    s, r = world('p%d' % passed)
    keep_right = staged.keep

    def keep(out, private, arm, build):
        if arm == 'F_product' and not FULL and not s.folders[1:]:
            FULL.append(r.root)
        return keep_right(out, private, arm, build)
    staged.keep = keep
    made = s.stage

    def stage():
        out = made()
        if passed:                                       # staged_r11.py:453-487
            try:
                staged.Journal(NS(begin_exclusive=lambda *a: no(a)), S, 'C', 'ef' * 32, 'ef' * 32, 'cd' * 32, out.receipts['F'])
            except Exception as e:
                out.failure, out.failure_at = type(e).__name__, dict(kind=type(e).__name__, word='none', where=[])
        return out
    s.stage, seen = stage, []

    class T:
        def __getattr__(self, k):
            return getattr(REAL, k)

        def time(self):
            return REAL.time() + 61 * len(seen)          # a minute goes by at each look

        def sleep(self, x):
            seen.append([p.name for p in sorted(r.admin.glob('HOLD_*'))])
            if len(seen) == 2:
                FULL.clear()
            if len(seen) == 4:
                raise Stop()
    seed41.time = T()
    try:
        s.run()
    except Stop:
        pass
    print('  ', name, '| F_product sealed as', staged.kept(s.out.receipts, 'F_product'), 'below', s.folders[-1].relative_to(W).as_posix(), '| HOLD at each look', seen)
    for p in sorted(r.admin.glob('HOLD_*')):
        x = json.loads(p.read_bytes())
        print('      ', p.name, x['state'], x['allowed'])
    staged.keep, seed41.time = keep_right, REAL
    FULL.clear()
