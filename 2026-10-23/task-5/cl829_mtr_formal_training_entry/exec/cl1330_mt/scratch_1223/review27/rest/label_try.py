"""labels41 on made-up scenes: old against new, retries, memory, order of openings. Usage: label_try.py <new folder>"""
import contextlib, importlib.util, io, json, os, pickle, sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'pkg/rehearsal'))
import numpy as np
import labels_try42 as T
import labels41 as L
import ledger41, seed41
from store41 import Refused, sha
spec = importlib.util.spec_from_file_location('labels41_old', HERE / 'labels41_old.py'); OLD = importlib.util.module_from_spec(spec); spec.loader.exec_module(OLD)
F = Path(sys.argv[1]).resolve(); F.mkdir()
L.Converted.PAUSE_S = 0.
OPENED, ON = [], [False]
sys.addaudithook(lambda e, a: OPENED.append(str(a[0])) if e == 'open' and ON[0] and isinstance(a[0], (str, bytes, os.PathLike)) and str(F) in str(a[0]) else None)
ds, route = T.native()
scenes = [T.scene(i, n, i not in (3, 6), d) for i, (n, d) in enumerate([(12, np.float32), (12, np.float32), (5, np.float64), (9, np.float32), (40, np.float32), (45, np.float64), (0, np.float32)])]
with contextlib.redirect_stdout(io.StringIO()):
    inp, counts = T.inputs(F / 'inputs', ds, route, scenes)
src = T.reader(inp, counts)
entry, _ = T.labels(F / 'right', scenes)
quiet = lambda f: contextlib.redirect_stdout(io.StringIO()).__enter__() and f()
def run(name, e, mod=L, before=None):
    t = T.truth(F / name, src, e)
    seed41.labels41 = mod
    if before: before(t)
    try:
        got = t.take()
    except BaseException as x:
        got = '%s:%s' % (type(x).__name__, x)
    finally:
        seed41.labels41 = L
    return t, got
t, y = run('good', entry)
print('A. a want of memory once, not in reading but in the two steps behind it')
for where in ('states', 'load'):
    left = [1]
    if where == 'states':
        right = L.states
        def broken(tracks):
            if len(tracks) == 6 and left[0]:
                left[0] -= 1; raise MemoryError('made-up')
            return right(tracks)
        L.states = broken
    else:
        right = L.Scene.find_class
        def broken(self, m, n):
            if left[0]:
                left[0] -= 1; raise MemoryError('made-up')
            return right(self, m, n)
        L.Scene.find_class = broken
    t, got = run('memory_' + where, entry)
    if where == 'states': L.states = right
    else: L.Scene.find_class = right
    print('  ', where, '->', got, '| labels opened', t.opened, '| scanned', t.scanned is not None, '| wrong', t.source.wrong, '| read again', t.source.fit['read_again'], '| allowed', ('stage', 'end') if t.scanned is not None else ('end',))
    try: t.take()
    except Refused as x: print('     asked again:', x)
print('B. refusals that Truth.open makes itself: two windows with a frame that is not valid, a third turned')
def three(s):
    out = [pickle.loads(pickle.dumps(x)) for x in s]
    for i in (1, 4): out[i]['tracks'][out[i]['metadata']['sdc_id']]['state']['valid'][35] = False
    T.turned(out[5], 1)
    return out
t, got = run('invalid', T.labels(F / 'invalid_files', scenes, three(scenes))[0])
print('  ', got, '| wrong', t.source.wrong, '| windows compared', t.source.fit['windows'], 'of', len(scenes))
print('C. unreadable for good: what the count says')
get = src.files.get
def never(path, pin):
    if path.endswith('.pkl') and scenes[2]['id'] in path: raise Refused('file_unreadable')
    return get(path, pin)
src.files.get = never
t, got = run('never', entry)
print('  ', got, t.source.wrong, t.source.fit['read_again'])
gone = [0]
def nothing(path, pin):
    if path.endswith('.pkl') and gone[0] >= 2: raise Refused('file_unreadable')
    gone[0] += path.endswith('.pkl')
    return get(path, pin)
src.files.get = nothing
t, got = run('disk_gone', entry)
print('   the disk is gone after two scenes:', got, t.source.wrong, 'read again', t.source.fit['read_again'], 'pauses left', t.source.pauses)
print('D. between two tries the file becomes another one / a file that changes while it is read')
e2, _ = T.labels(F / 'swap', scenes)
p = Path(json.loads(Path(e2['bindings']['path']).read_bytes())['locators'][scenes[2]['id']]['path'])
bytes_ = p.read_bytes(); other = pickle.dumps(scenes[1])
n = [0]
def swap(path, pin):
    if str(path) == str(p):
        n[0] += 1
        if n[0] == 1:
            p.write_bytes(other); raise Refused('file_unreadable')
    return get(path, pin)
src.files.get = swap
t, got = run('swapped', e2)
print('  ', got, 'tries', n[0], t.source.wrong)
p.write_bytes(bytes_); del src.files.get
real = os.lstat
k = [0]
def moving(q, *a, **kw):
    r = real(q, *a, **kw)
    if str(q) == str(p):
        k[0] += 1
        if k[0] == 3: os.utime(p, (1, 1))                 # lstat of there(), of get() before, then behind the reading
    return real(q, *a, **kw) if k[0] == 3 else r
os.lstat = moving
t, got = run('changing', e2)
os.lstat = real
print('   changed while read:', got, 'lstat asked', k[0], t.source.wrong, 'read again', t.source.fit['read_again'])
print('E. order of openings, good read; then once more take() and a stage from memory')
OPENED.clear(); ON[0] = True
t, got = run('order', entry)
first = len(OPENED); again = t.take(); ON[0] = False
names = [Path(x).name if 'labels' in x or 'right' in x or 'admin' in x or 'order' in x else '?' for x in OPENED]
print('  ', names, '| opened by the second take():', len(OPENED) - first, '| same truth', all(np.array_equal(a, b) for a, b in zip(got, y)))
OPENED.clear(); ON[0] = True
t, got = run('order_refused', T.labels(F / 'turned', scenes, T.one(0, lambda s, a: T.turned(s, 1))(scenes))[0])
mark = len(OPENED)
for _ in range(2):
    try: t.take()
    except Refused as x: print('   refused read, asked again:', x)
ON[0] = False
print('  ', got, '| scene files opened', sum(x.endswith('.pkl') for x in OPENED[:mark] if 'turned' in x) , '(written and read)', '| annotation opened for reading', sum('tfrecord' in x for x in OPENED[:mark]), '| opened after the refusal', len(OPENED) - mark, '| kept', t.scanned, t.y, t.selected)
print('F. nothing is given out behind a refusal')
s = L.Converted(src.files, T.labels(F / 'mid', scenes, T.one(3, lambda s, a: T.turned(s, 1))(scenes))[0], T.SEED, L.rows(src)); s.ready()
out = []
try:
    for x in s.scan(L.rows(src)): out.append(x[0])
except Refused as x: print('   given out before', out, '| then', x, '| compared', s.fit['windows'])
print('G. the brake: odd contents, same truth')
pace = F / 'pace'
for text in ('inf', '1e-320', '-1', 'nan', '', '1e9', '\xff\xfe'):
    pace.write_bytes(text.encode('latin-1')); os.environ['FIRST_READ_PACE'] = str(pace)
    slept = []; right = ledger41.sleep; ledger41.sleep = slept.append
    t, got = run('pace_%d' % (len(list(F.iterdir()))), entry)
    ledger41.sleep = right
    print('  ', repr(text), 'same truth' if not isinstance(got, str) and all(np.array_equal(a, b) for a, b in zip(got, y)) else got, 'pauses', sorted(set(round(x, 2) for x in slept))[-3:])
del os.environ['FIRST_READ_PACE']
