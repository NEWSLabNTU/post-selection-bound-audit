"""Toy check, no first-read program is started and no input, record or label is opened.
1 where a read fault of the second pass of F is said to be (common41.fault on independent.review)
2 what seed41.unlike says when a sealed record cannot be read back"""
import sys, os, tempfile
from pathlib import Path
from types import SimpleNamespace as NS
CODE = Path(sys.argv[1]); HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(CODE))
import numpy as np
import common41 as c
import seed41, ledger41
from fit29 import independent, main, three_r3, cl298_core, native
from store41 import Refused

class Files:
    def get(self, path, pin):
        raise Refused('file_unreadable')

class Src:
    ids = ('a',)
    formal = lambda self, seed, order=True: ledger41.Source.feed(self, seed, 'F', None)
    def open(self, seed): pass
    arms = {20261006: dict(F=NS(root=Path('x'), rows=[dict(file='f', sha256='0')], head={}))}
    files = Files(); items = selected = (None,)
    window = ledger41.Source.window
    meta = lambda self, i: None

def show(label, f):
    try:
        f()
    except BaseException as e:
        x = c.fault(e)
        print(label, '| kind', x['kind'], '| category', x['category'])
        print('    where', [w[:3] for w in x['where']])

rows = [NS()]
show('second pass of F, one shard unreadable', lambda: independent.review(rows, c.second_view(Src(), 20261006, [None]), None, 20261006, None, None, 1e-7, 1e-10))
show('two fits apart', lambda: independent.check(False))
def rss():
    cl298_core.rss_gb = lambda: 12.5
    cl298_core.rss_check('pass2', {})
show('own memory above 12 GB', rss)
def big():
    np.empty((1 << 60,), np.float64)
show('numpy finds no memory', big)
show('a gate of native.py', lambda: native.need(False))

base = Path(tempfile.mkdtemp(prefix='toy_', dir=HERE))
one, two = base / 'stage_01', base / 'stage_02'
for d in (one, two):
    d.mkdir()
    (d / 'F').write_bytes(b'{"arm":"F","seed":1}\nsame bytes\n')
print('both readable, equal     ->', seed41.unlike(seed41.sealed([one]), seed41.sealed([two])))
right = seed41.opened
def once(p):
    if Path(p).parent.name == 'stage_01':
        raise OSError(5, 'input/output error')
    return right(p)
seed41.opened = once
print('one cannot be read (EIO) ->', seed41.unlike(seed41.sealed([one]), seed41.sealed([two])), '| no exception, so the three tries are not used')
