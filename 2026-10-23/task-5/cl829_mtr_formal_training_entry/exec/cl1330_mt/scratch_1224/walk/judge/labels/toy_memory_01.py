"""Toy checks for finding 8. (a) The fit is stopped inside pass 2, by the program's own memory limit or by a MemoryError: what does the module still hold?
(b) How large are the bindings of 5,858 windows in memory? (c) Which number does the limit look at? Made-up numbers only, no file of the run."""
import gc
import io
import sys
import tracemalloc
import weakref
from types import SimpleNamespace as NS

sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/code')
import numpy as np
from fit29 import cl298_core as X, native

rng = np.random.default_rng(1)
n = 1000
fold, ix, speed = np.arange(n) % 5, np.arange(n), rng.uniform(1, 15, n)
dev = NS(n=n, day=ix, rec=ix, v0=speed, fold=fold, L=np.ones(n, int), repl=np.ones(n, bool), window_id=['w%d' % i for i in ix], superset_index=ix)
kind = np.array([0] + [1] * 31 + [2] * 31)


class Menu(np.ndarray):
    """An array that can be watched."""


def acts():
    out = {}
    for i in ix:
        y = rng.normal(size=(63, 30, 2)).cumsum(1).view(Menu)
        out[int(i)] = dict(Y=y, kind=kind, M6=np.array(y[:6]), k0=0)
    return out


def run(what):
    a = acts()
    seen = weakref.ref(a[0]['Y'])
    y0 = np.stack([np.asarray(a[int(i)]['Y'][0]) for i in ix])
    donor = np.roll(ix, 1)
    right, check, calls = X.pass2_window, X.rss_gb, [0]

    def window(G, k):
        calls[0] += 1
        if what == 'MemoryError' and calls[0] == 700:
            raise MemoryError('made-up')
        return right(G, k)
    X.pass2_window = window
    X.rss_gb = lambda: 12.5 if what == 'ResourceStop' and calls[0] == 500 else 5.
    size = sum(x['Y'].nbytes for x in a.values())
    try:
        X.score_ext(dev, rng.normal(size=(n, 36)), y0, rng.normal(size=(n, 30, 2)), a, donor, native.Grid, native.average, lambda f: fold != f,
                    strict_tables=True, workers=1, log=lambda _: None, n6_1se_units=X.scenario_units)
        said = 'went through'
    except Exception as e:
        said = type(e).__name__
    finally:
        X.pass2_window, X.rss_gb = right, check
    del a
    gc.collect()
    print(what, '->', said, '| windows of pass 2 done', calls[0], '| module still holds the menus:', X._G is not None, '| the first menu is alive:', seen() is not None, '| bytes of menus', size)


run('ResourceStop')
X._G = None
run('MemoryError')
held = sum(x['Y'].nbytes for x in X._G['acts'].values())
print('held until the next fit reaches its own pass 2:', held, 'bytes here; at 3,150,786 actions of 30 x 2 doubles: %.2f GB' % (3150786 * 480 / 1e9))
X._G = None
tracemalloc.start()
scenes = {'%016x' % i: dict(path='/mnt/evo/thsxw/womd_eval/formal_v1/converted/%05d/sd_%016x.pkl' % (i % 100, i), sha256='%064x' % i, scenario_id='%016x' % i, sdc_id=str(i)) for i in range(5867)}
counts = {'%016x' % i: {str(int(k)): 1 for k in range(i, i + 200)} for i in range(5867)}
print('bindings, 200 tracks a scene: %.2f GB; truth of 5,858 windows: %.4f GB' % (tracemalloc.get_traced_memory()[0] / 1e9, 5858 * 480 / 1e9))
status = 'Name:\tx\nVmPeak:\t 99999999 kB\nVmHWM:\t 20971520 kB\nVmRSS:\t 5242880 kB\n'
X.open = lambda p: io.StringIO(status)
print('peak of 20 GB and 5 GB in use now: the limit sees', X.rss_gb())
