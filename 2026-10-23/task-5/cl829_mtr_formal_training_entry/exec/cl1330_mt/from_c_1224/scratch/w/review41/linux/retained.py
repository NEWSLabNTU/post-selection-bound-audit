"""What the fit and the three analyses keep per action and per window, counted over whole buffers (a view keeps its base). The 12 GB stop
of fit29/cl298_core.py reads /proc/self/status and so can only strike on Linux, after the labels."""
import json, sys
from pathlib import Path
import numpy as np
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
sys.path[:0] = [str(Q / 'code')]
import common41 as c, ledger41, projection39, staged_r10 as staged
from fit29 import main, native
parts = json.loads((Path(__file__).resolve().parents[2] / 'run41/v2/varied_ppp/parts.json').read_bytes())
src = ledger41.Source(ledger41.Files(), parts['inputs'], parts['ledgers'], parts['counts'], 'last_two_valid')
src.roster(); src.histories()
lib, rows, more = main.library(), [], staged.Rows(projection39.ready())
y = np.zeros((30, 2))


def size(x, seen):
    if isinstance(x, np.ndarray):
        while isinstance(x.base, np.ndarray):
            x = x.base
        if id(x) in seen:
            return 0
        seen[id(x)] = x
        return x.nbytes + 112
    if id(x) in seen or isinstance(x, (str, bytes, int, float, type(None), type)) or callable(x) and not hasattr(x, '__dict__'):
        return 0
    seen[id(x)] = x
    kids = list(x.values()) + list(x) if isinstance(x, dict) else list(x) if isinstance(x, (list, tuple, set, frozenset)) else list(vars(x).values()) if hasattr(x, '__dict__') and type(x).__module__ != 'builtins' else []
    return sys.getsizeof(x) + sum(size(k, seen) for k in kids if not isinstance(k, type(sys)))


orders = []
pair = c.paired(src, parts, 20261006)
for i, (m, raw, _, cv, o) in enumerate(c.formal(src, 20261006, pair, [y] * len(src.ids), [frozenset()] * len(src.ids))):
    rows.append(native.reduce_window(lib, 'MTR', m, raw, y, cv, o, src.cuts, i))
    more.add(m, native.decode('MTR', m.slots, m.outs, m.physical, raw), y, 1.)
seen = {}
history = size(src.history, seen)
fit = size(rows, seen)
beside = size([more.paths.rows, more.bias.rows, more.ends.rows], seen)
actions, orderrows, n = parts['counts'][1], parts['counts'][2], len(rows)
Ybytes = sum(r.Y.nbytes for r in rows)
print('made-up set: windows %d, actions %d; Y alone %.0f B per action' % (n, actions, Ybytes / actions))
print('rows of the fit %.0f B per action, history %.0f B per window, three analyses %.0f B per order row' % (fit / actions, history / n, beside / orderrows))
print('at 5,858 windows, 3,150,786 actions, 148,468 order rows: fit %.2f GB, history %.2f GB, analyses %.2f GB' % (fit / actions * 3150786 / 1e9, history / n * 5858 / 1e9, beside / orderrows * 148468 / 1e9))
