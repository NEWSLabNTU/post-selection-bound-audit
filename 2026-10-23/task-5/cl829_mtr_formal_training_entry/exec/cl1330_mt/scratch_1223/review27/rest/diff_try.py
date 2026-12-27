"""One random fault per scene file: what the old and the new labels41 say, and whether the truth given out is the one of the file's own arithmetic. Usage: diff_try.py <new folder>"""
import contextlib, importlib.util, io, json, os, pickle, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'pkg/rehearsal'))
import numpy as np
import labels_try42 as T
import labels41 as L
from store41 import Refused
spec = importlib.util.spec_from_file_location('labels41_old', HERE / 'labels41_old.py'); OLD = importlib.util.module_from_spec(spec); spec.loader.exec_module(OLD)
F = Path(sys.argv[1]).resolve(); F.mkdir()
ds, route = T.native()
base = [T.scene(i, 6, i % 4 != 3, (np.float32, np.float64)[i % 2]) for i in range(8)]
with contextlib.redirect_stdout(io.StringIO()):
    inp, counts = T.inputs(F / 'inputs', ds, route, base)
src = T.reader(inp, counts)
asked = L.rows(src)
right, _ = T.labels(F / 'right', base)
def made(mod, e, files):
    s = mod.Converted(files, e, T.SEED, asked)
    s.ready(); s.used.append('scan')
    return s
class One:
    """The digest was asked elsewhere; here every scene comes from memory."""
    def __init__(self): self.now = None
    def get(self, path, pin): return self.now if str(path).endswith('.pkl') else src.files.get(path, pin)
files = One()
old, new = made(OLD, right, files), made(L, right, files)
rng = np.random.default_rng(27)
ego = lambda s: s['tracks'][s['metadata']['sdc_id']]['state']
def cast(s, f):
    s['metadata']['ts'] = f(np.array(s['metadata']['ts'], np.float64))
def bump(s, a, b, x):
    t = np.array(s['metadata']['ts']); t[a:b] += np.asarray(x, t.dtype); s['metadata']['ts'] = t
other = lambda s: s['tracks'][[k for k in s['tracks'] if k != s['metadata']['sdc_id']][int(rng.integers(0, 6))]]['state']
def value(st, key, a, x):
    v = np.array(st[key]); v[a] = v[a] + np.asarray(x, v.dtype) if v.dtype != bool else ~v[a]; st[key] = v
KINDS = dict(
 ts_future=lambda s: bump(s, int(rng.integers(21, 51)), None, rng.uniform(-.3, .3)),
 ts_future_one=lambda s: s['metadata']['ts'].__setitem__(int(rng.integers(21, 51)), np.float32(rng.choice([np.nan, np.inf, -1, 1e9]))),
 ts_past=lambda s: bump(s, 0, int(rng.integers(1, 21)), rng.uniform(-.3, .3)),
 ts_all=lambda s: bump(s, 0, None, rng.uniform(-1, 1)),
 ts_behind=lambda s: bump(s, int(rng.integers(51, 90)), None, .5),
 ts_short=lambda s: s['metadata'].update(ts=s['metadata']['ts'][:int(rng.integers(20, 60))]),
 ego_pos=lambda s: value(ego(s), 'position', int(rng.integers(0, 91)), rng.uniform(-1, 1)),
 ego_head=lambda s: value(ego(s), 'heading', int(rng.integers(0, 91)), rng.uniform(-1, 1)),
 ego_vel=lambda s: value(ego(s), 'velocity', int(rng.integers(0, 91)), .1),
 ego_valid=lambda s: value(ego(s), 'valid', int(rng.integers(0, 91)), 1),
 ego_nan=lambda s: value(ego(s), 'position', int(rng.integers(0, 91)), np.nan),
 oth_pos=lambda s: value(other(s), 'position', int(rng.integers(0, 91)), rng.uniform(-1, 1)),
 oth_valid=lambda s: value(other(s), 'valid', int(rng.integers(0, 91)), 1),
 roll=lambda s: T.rolled(s, int(rng.choice([-2, -1, 1, 2]))),
 cut=lambda s: [t.update(state={k: v[:int(80 + rng.integers(0, 2))] for k, v in t['state'].items()}) for t in s['tracks'].values()],
 sdc=lambda s: s['metadata'].update(sdc_id=rng.choice([s['metadata']['sdc_id'], '5'])),
 name=lambda s: s.update(id='made9999'),
 lost=lambda s: s['tracks'].pop(list(s['tracks'])[int(rng.integers(0, 7))]),
)
def ask(s, r):
    try:
        with (OLD if s is old else L).closed('label_scene'):
            v, y = s.window(r)
        return ('given' if v.all() and np.isfinite(y).all() else 'refused behind, label_window'), y
    except (Refused, OLD.Refused) as e:
        return str(e), None
seen, wider = Counter(), Counter()
truth = {}
for i, b in enumerate(base):
    files.now = pickle.dumps(b); truth[i] = ask(new, asked[i])[1]
for n in range(6000):
    k, i = list(KINDS)[n % len(KINDS)], int(rng.integers(0, 8))
    s = pickle.loads(pickle.dumps(base[i])); KINDS[k](s); files.now = pickle.dumps(s)
    (a, _), (b, y) = ask(old, asked[i]), ask(new, asked[i])
    moved = '' if y is None or b != 'given' else ' as the right one' if np.array_equal(y, truth[i]) else ' another truth than the right one'
    seen[k, a, b + moved] += 1
    if a != b: wider[k, a, b + moved] += 1
for x, c in sorted(seen.items()): print('%5d  %-14s old: %-30s new: %s' % (c, *x))
print('old and new differ:', dict(wider))
# the line said for a real fault of the disk
L.Converted.PAUSE_S = 0.
e = json.loads(json.dumps(T.labels(F / 'gone', base)[0]))
s = L.Converted(src.files, e, T.SEED, asked); s.ready()
p = Path(s.scenes[asked[2]['scenario_id']]['path']); p.rename(p.with_suffix('.away'))
try: list(s.scan(asked))
except Refused as x: print('a file really gone:', x, s.wrong, s.fit['read_again'])
