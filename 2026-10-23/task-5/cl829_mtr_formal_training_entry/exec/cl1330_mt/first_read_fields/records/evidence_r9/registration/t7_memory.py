"""What stays alive after a seed is done, after finish(), and after refused second passes. Weak references to the containers of staged_r9."""
import gc, sys, weakref
from pathlib import Path
import made35 as d
import numpy as np
import projection39 as P, profile39 as Q, staged_r9 as staged
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
out = W / 'ff9_rev1' / ('memory_%d' % len(list((W / 'ff9_rev1').glob('memory_*')))); out.mkdir()
born = []
def watch(module, name):
    real = getattr(module, name)
    class Watched(real):
        def __init__(self, *a, **k):
            super().__init__(*a, **k); born.append((name, weakref.ref(self)))
    setattr(module, name, Watched)
class Seen(list): pass                                       # a list that can be referred to weakly
real_init = staged.Journal.__init__
def init(self, *a, **k):
    real_init(self, *a, **k); self.seen = Seen(); born.append(('seen of ' + a[2], weakref.ref(self.seen))); born.append(('Journal ' + a[2], weakref.ref(self)))
staged.Journal.__init__ = init
for m, k in ((staged, 'Rows'), (P, 'Held'), (Q, 'Held')): watch(m, k)
alive = lambda: (gc.collect(), sorted(n for n, r in born if r() is not None))[1]
def seed(name, fault, gate=True):
    reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
    view, cert, order, binding = d.seed_inputs(d.SEEDS[0], 6, gate, reads)
    keep = P.window
    if fault:
        n = [0]
        def w(*a):
            n[0] += 1
            if n[0] == 10: raise ValueError
            return keep(*a)
        P.window = w
    z = staged.seed_stage(d.SEEDS[0], d.ids, range(d.n), view, d.draws, cert, order, d.Folder(out / name), binding)
    P.window = keep
    return z
F = lambda: ((m, raw) for m, raw, *_ in (d.window(d.SEEDS[0], i, 6, True) for i in range(d.n)))
z = seed('clean', False); print('clean seed: held', z.held, '| alive', alive())
born.clear(); z = seed('refused', False, False); print('gate failed: held', z.held, '| alive', alive())
born.clear(); z = seed('fault', True); print('fault: open', staged.unfinished(z), '| alive', alive())
for k in range(3):
    try: staged.finish(z, d.Folder(out / ('short%d' % k)), d.draws, (x for i, x in enumerate(F()) if i < 24))
    except ValueError: pass
    print('refused second pass %d: alive' % k, alive())
staged.finish(z, d.Folder(out / 'later'), d.draws, F()); print('finished: open', staged.unfinished(z), 'held', z.held, '| alive', alive())
