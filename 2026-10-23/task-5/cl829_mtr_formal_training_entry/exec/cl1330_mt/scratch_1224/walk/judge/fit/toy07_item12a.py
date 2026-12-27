"""Finding 7. Made-up placebo cells only. The program's own product_record, record, unpack and the acceptance, for empty and nearly empty cells."""
import math
import sys
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS

import numpy as np

CODE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/code')
sys.path.insert(0, str(CODE))
import check_records42 as K
import staged_r11 as S
from fit29 import joint

n, seed = 60, 20261006
r = np.random.default_rng(7)
M = np.random.default_rng(1).integers(0, n, size=(20000, n)).astype(np.int16)
hexa = sha256(b'made-up').hexdigest()


class Memory:
    def begin_exclusive(self, seed, arm):
        self.b = b''

        def write(x):
            self.b += x
            return len(x)
        return NS(write=write, seal_and_verify=lambda token: sha256(self.b).hexdigest())


def cells(left=None, true=None):
    f = {(m, p): 50 + 100 * r.random(n) for m in ('swap', 'native') for p in ('true', 'sign', 'rot', 'donor')}
    for k in f:
        if k[1] == 'true' and true is not None:
            f[k] = np.zeros(n)
            f[k][:true] = 100.
        if k[1] != 'true' and left is not None:
            f[k][left:] = np.nan
    return f


def through(f):
    e = 1000 + r.random(n)
    w = {k: r.normal(size=n) for k in ('W1', 'W2', 'W3', 'W4')}
    main = r.normal(size=(n, 8))
    out = NS(product=NS(gate={'n': n, 'point': -1., 'low': -2., 'high': -.5, 'pass': True}, placebo=(f,), duals=(main, main, 1e-7), **w), errors=e,
             receipts={'F': hexa}, index=hexa, executed={'absent': 'made-up'},
             native27=dict(windows=n, acted=1, abstain_nonempty=1, empty_swap=1, S0_ADE30_mm=math.fsum(e) / n, S0_FDE30_mm=1., S_native_ADE30_mm=1., S_native_FDE30_mm=1.))
    sink = Memory()
    token = S.record(sink, seed, 'F_product', *S.product_record(out, M))
    h, v = S.unpack(sink.b, token, seed, 'F_product')
    bad, held = [], []
    rows = [(None, np.array([[x]])) for x in e]
    K.product(h, v, None, rows, n, bad, held)
    return h['item_12a'], K.unknown('F_product', h), bad, held


for name, f in (('all six full', cells()), ('all six empty', cells(0)), ('one window with a value', cells(1)), ('four', cells(4)),
                ('five: some draws hold none of them', cells(5)), ('forty', cells(40)),
                ('true gain zero in all windows but one', cells(None, 1)), ('true gain zero in every window', cells(None, 0))):
    try:
        got, strange, bad, held = through(f)
        c = got['swap|donor']
        print('%-42s written and read back | cell %s' % (name, {k: (None if x is None else [round(y, 3) for y in x] if isinstance(x, list) else round(x, 3)) for k, x in c.items()}))
        print('%-42s places the acceptance does not know %s | refused %s | HELD lines on item 12a %d' % ('', strange, bad, sum('item 12a' in x for x in held)))
    except Exception as e:
        print('%-42s RAISED %s %s' % (name, type(e).__name__, e))
f = cells()
f['swap', 'true'][3] = np.nan
try:
    through(f)
    print('true gain not a number: written')
except Exception as e:
    print('true gain not a number: RAISED %s (no window of the program leaves it out: native.py calculates true for every row)' % type(e).__name__)
print('chance that a draw of 5858 windows holds none of k windows: ' + ', '.join('k=%d %.1e' % (k, (1 - k / 5858) ** 5858) for k in (5, 10, 20)))
