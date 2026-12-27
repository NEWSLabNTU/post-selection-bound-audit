"""The stage with the set's own constant velocity and with the far one, on the same stand-in truth: which bytes differ, and is Source as before?
Usage: far.py <code folder>"""
import copy, json, sys
from pathlib import Path
from types import SimpleNamespace as NS
sys.path[:0] = [sys.argv[1]]
import numpy as np
import common41 as c, prelabel41, ledger41
from store41 import sha, wire
parts = json.loads(Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/run41/v2/varied_ppp/parts.json').read_text())
doc = dict(parts, science=dict(tolerance=[1e-8, 1e-9], cv_rule='latest_consecutive_pair', annotation_absent='empty_set'))
S = 20261006
src = c.reader(NS(doc=doc, mode='made-up'), 'x'); src.roster(); src.histories(); src.open(S)
table = ledger41.table(src.files, doc['tables'][str(S)], S); draws = c.registered(len(src.ids))
made = [prelabel41.stand_in(m, raw, False) for m, raw, *_ in src.formal(S, order=False)]
class Hold:
    def __init__(self): self.b = {}
    def begin_exclusive(self, seed, arm):
        self.b[arm] = bytearray()
        def write(x): self.b[arm] += x; return len(x)
        return NS(write=write, seal_and_verify=lambda t: t, abandon=lambda: None)
    def failed(self, *w): print('failed', w)
def look(s): return sha(b''.join(b'-' if x is None else x.tobytes() for x in s.cv) + wire([s.index, s.ids, s.origin, sorted(s.__dict__)]) + b''.join(h.tobytes() + m.tobytes() for h, m in s.history))
before, ids_of = look(src), [id(x) for x in src.cv]
def run(source, tol):
    h = Hold(); z = c.stage(source, doc, S, table, draws, lambda: zip(*made), h, tol)
    print('gate', z.product.gate, '| C', 'C' in z.receipts, '| open', c and __import__('staged_r10').unfinished(z)); return h.b
near = run(src, (1e-9, 1e-9))
far = copy.copy(src); far.cv = [None if x is None else x + 100. for x in src.cv]
away = run(far, (1e-9, 1e-9))
print('Source as before:', look(src) == before and [id(x) for x in src.cv] == ids_of, '| history shared and read-only:', far.history is src.history and not src.history[0][0].flags.writeable)
def rows(b):                                             # journal: descriptor lines and arrays
    out, i = [], b.index(b'\n') + 1
    while i < len(b):
        j = b.index(b'\n', i); d = json.loads(b[i:j]); n = 8 * (6 * d['rows'] + 2 * d['order_rows'])
        out.append((d, bytes(b[j + 1:j + 1 + n]))); i = j + 1 + n
    return out
def diff(a, b, at=''):
    if type(a) is dict and type(b) is dict:
        return [y for k in sorted(set(a) | set(b)) for y in diff(a.get(k), b.get(k), at + '/' + k)]
    return [] if a == b else [at]
for arm in near:
    a, b = bytes(near[arm]), bytes(away[arm])
    if a == b: print(arm, 'same bytes'); continue
    if arm in ('F', 'C'):
        x, y = rows(a), rows(b)
        print(arm, 'numbers same', [p[1] for p in x] == [p[1] for p in y], '| fields that differ', sorted({k for p, q in zip(x, y) for k in p[0] if p[0][k] != q[0][k]}))
        continue
    (h1, _, r1), (h2, _, r2) = a.partition(b'\n'), b.partition(b'\n')
    print(arm, 'arrays same', r1 == r2, '| header entries that differ', diff(json.loads(h1), json.loads(h2)))
