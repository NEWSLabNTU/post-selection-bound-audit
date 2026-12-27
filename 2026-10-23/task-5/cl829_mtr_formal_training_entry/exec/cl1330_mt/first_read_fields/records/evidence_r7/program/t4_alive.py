"""Is the truth dropped when nothing is open; is the kept truth bit for bit the one of the stream; are the caller's arrays protected."""
from common7 import *
import weakref
refs = []
class Watched(NS):
    def __init__(self, **k):
        super().__init__(**k)
        if 'truth' in k: refs.append(weakref.ref(self))
staged.NS = Watched
rowrefs = []
class R(staged.Rows):
    def __init__(self, core): super().__init__(core); rowrefs.append(weakref.ref(self))
staged.Rows = R
for good in (True, False):
    refs.clear(); rowrefs.clear(); gc.collect(); gc.disable()
    z, box, _ = run('t4_clean_%s' % good, good=good)
    print('  nothing open: truth object alive', [r() is not None for r in refs], 'rows alive', [r() is not None for r in rowrefs], '(before any collection)')
    gc.enable(); gc.collect()
    print('  after gc.collect():', [r() is not None for r in refs], [r() is not None for r in rowrefs])
patch('paths_stream'); refs.clear(); rowrefs.clear()
z, box, _ = run('t4_open'); reset()
y = [d.window(20261006, i, 6, True, 'raw')[2] for i in range(d.n)]
t = z.held.truth
print('  truth kept: same bits', all(a.tobytes() == np.asarray(b, float).tobytes() for a, b in zip(t, y)), len(t), {a.dtype.str for a in t}, 'own memory', all(a.base is None for a in t))
left = staged.finish(z, Box(HERE / 'runs/t4_open_later'), d.draws, F2())
gc.collect()
print('  finish ->', left, '| truth alive', [r() is not None for r in refs], 'rows alive', [r() is not None for r in rowrefs])
