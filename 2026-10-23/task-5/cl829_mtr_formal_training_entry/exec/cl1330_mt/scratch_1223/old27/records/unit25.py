"""Small states of seed41 without a stage: verdict line, a disk that is full while all is sealed, a folder that cannot be synced once, closing
without F_product, many states, closing without a verdict. After the third reviewer's unit.py. unit20.py with real files behind the digests: since
edit23 close() opens every sealed record it hands over, and without F_product it refuses one step earlier, as nothing_to_close.
Since edit24 the hand-over is opened once as the joint step will: put aside here, the files are
not records; state24.py runs it. edit25 reads the index of the prelabel receipt. Usage: unit25.py <code folder> <new folder>"""
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace as NS

sys.path[:0] = [sys.argv[1]]
import common41 as c
import parent41
import seed41
import store41
from store41 import sha, wire

W, S, bad = Path(sys.argv[2]).resolve(), 20261006, 0
W.mkdir(mode=0o700)
seed41.opens = lambda x: None
right_put, right_sync, right_time = c.put, c.sync, seed41.time


def check(name, got, want):
    global bad
    bad += got != want
    print('ok  ' if got == want else 'FAIL', name, '\n       observed', got, '\n       expected', want)


def world(name, product=True):
    root = W / name
    root.mkdir(mode=0o700)
    for x in ('admin', 'orders', 'joint'):
        (root / x).mkdir(mode=0o700)
    rel = NS(doc=dict(root=str(root), spare_root='none', run=name, poll_seconds=.01), sha='ab' * 32, mode='made-up')
    r = c.Run(rel)
    store41.put(r.path('ACCESS', S), wire(dict(made='up')))
    store41.put(r.path('PRELABEL', S), wire(dict(index='x')))
    s = seed41.Seed.__new__(seed41.Seed)
    s.r, s.seed, s.t0, s.holds, s.folders, s.notes, s.owed = r, S, 0., 0, [r.records(S) / 'stage_01'], 0, None
    s.truth, s.src = NS(opened=True, scanned=[1], unannotated=0, unresolved=0, source=NS()), NS(files=NS(files=1, bytes=1))
    good = dict(status='complete')
    r.records(S).mkdir(mode=0o700)
    s.folders[0].mkdir(mode=0o700)
    rec = {k: store41.put(s.folders[0] / k, wire(dict(gate={'pass': False}, document=good)) + k.encode())
           for k in ('F', 'F_product', 'F_statistics', 'F_acted', 'F_projection', 'F_profile', 'F_endpoint') if product or k != 'F_product'}
    out = NS(seed=S, index='x', receipts=rec, failure=None, record_error=None, unrecorded={}, item12=None, projection=good, profile=good, endpoint=good, profile_C=None,
             stored=dict(F_projection=good, F_profile=good, F_endpoint=good))
    s.stage = lambda: out
    return s, r, rel, out


def answer(rc, out=b''):
    subprocess.run = lambda *a, **k: subprocess.CompletedProcess(a[0], rc, out, b'F ACCEPTED, C accepted\n')


def refused(f, *a):
    try:
        return f(*a)
    except store41.Refused as e:
        return str(e)


def order(r):
    st = sorted(r.admin.glob('STATE_*.json'))[-1]
    store41.put(r.orders / ('ORDER_%d_close.json' % S), wire(dict(seed=S, hold=sha(st.read_bytes()), action='accept', by='x')))


class Stop(BaseException):
    pass


s, r, rel, out = world('verdict')
cases = ((0, b'seed\nF ACCEPTED, C accepted\n', 0), (0, b'seed\r\nF ACCEPTED, C accepted\r\n', 0), (3, b'seed\nF ACCEPTED, C not there\n', 3), (1, b'seed\nREFUSED x\nF REFUSED, C accepted\n', 1),
         (1, b'seed\nF ACCEPTED, C refused\n', 1), (-9, b'seed\nF ACCEPTED, C accepted\n', -1), (1, b'', -1), (1, b'REFUSED F REFUSED, C accepted\nREFUS', -1), (2, b'F ACCEPTED, C accepted\n', -1))
got = []
for rc, text, _ in cases:
    answer(rc, text)
    got.append(seed41.acceptance(r, S, []))
check('verdicts', got, [x[2] for x in cases])

s, r, rel, out = world('full')
full, turns = [True], []


def no_room(path, data):
    if full[0]:
        raise OSError(28, 'made-up')
    return right_put(path, data)


class Clock:                                             # one minute a turn
    now = 1e9

    def time(self):
        Clock.now += 61
        return Clock.now

    def sleep(self, x):
        turns.append(1)
        full[0] = len(turns) < 3
        if len(turns) == 8:
            raise Stop()

    def __getattr__(self, k):
        return getattr(right_time, k)


c.put = seed41.put = no_room
answer(0, b'seed\nF ACCEPTED, C accepted\n')
seed41.time = Clock()
try:
    s.run()
except Stop:
    pass
seed41.time, c.put, seed41.put = right_time, right_put, right_put
check('disk full, all sealed; room again; the process dies while it waits: closed', (len(list(r.admin.glob('STATE_*.json'))) > 0, refused(seed41.close, rel, S), parent41.done(r, rel, str(S))), (True, 0, True))

s, r, rel, out = world('sync')
fired, holds = [], []


def sync(folder):
    if r.path('HANDED', S).exists() and not fired:
        fired.append(1)
        raise OSError(5, 'made-up')
    return right_sync(folder)


def wait(state, allowed, **more):
    holds.append(state)
    if len(holds) == 3:
        raise Stop()
    return dict(action='finish')


c.sync, s.wait = sync, wait
try:
    rc = s.run()
except Stop:
    rc = 'asked for ever'
c.sync = right_sync
check('HANDED in place, the folder could not be synced once', (rc, holds, parent41.done(r, rel, str(S))), (0, [], True))

s, r, rel, out = world('no_product', product=False)
s.note(out)
answer(1, b'seed\nREFUSED F_product\nF REFUSED, C accepted\n')
order(r)
check('closing without F_product, with a right order', (refused(seed41.close, rel, S), r.path('HANDED', S).exists()), ('nothing_to_close', False))

s, r, rel, out = world('many')
s.notes = 98
for k in range(3):
    s.folders.append(r.root / ('f%d' % k))
    s.note(out)
for x in ('STATE_20261006_102.json.new_1', 'HANDED_20261006.json.new_1'):
    (r.admin / x).write_bytes(b'{')
answer(0, b'seed\nF ACCEPTED, C accepted\n')
check('states 99 to 101 and left-over parts: the last whole one counts', (parent41.done(r, rel, str(S)), seed41.close(rel, S), Path(store41.read_json(r.path('HANDED', S))['folders'][-1]).name), (False, 0, 'f2'))

s, r, rel, out = world('no_verdict')
s.note(out)
answer(-9)
order(r)
first = refused(seed41.close, rel, S), r.path('HANDED', S).exists()
answer(0, b'F ACCEPTED, C accepted\n')
check('closing without a verdict, with a right order; then with one', (*first, seed41.close(rel, S), store41.read_json(r.path('HANDED', S))['judged']), ('acceptance_gave_no_verdict', False, 0, 'none'))
print('failed=%d' % bad)
sys.exit(bad > 0)
