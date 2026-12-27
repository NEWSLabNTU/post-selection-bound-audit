import sys, json, copy
from pathlib import Path
F = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields')
W = Path(r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff2')
R = Path(__file__).resolve().parent
sys.path.insert(0, str(F))
import made31 as d
import numpy as np
import fields31, check_statistics31
import staged_r3 as st, mtr_sink31 as sink
import staged as old, mtr_sink29_r2 as oldsink
import mtr_parent29, paper29, run_sink_r1 as base
from fit29 import dual
S6, S7, S8 = d.SEEDS
J = lambda p: json.loads(Path(p).read_bytes())
N = sink.NAMES

def fault(stream, at):
    for i, x in enumerate(stream):
        if i == at: raise ValueError('made-up C fault')
        yield x

def stage(prog, seed, out, large=7, good=True, refuse=(), cfault=None, short=False, cert=True, folder=None):
    reads = {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}
    view, c, order, binding = d.seed_inputs(seed, large, good, reads)
    if cfault is not None: c.stream = fault(c.stream, cfault)
    if short: order = (x for i, x in enumerate(order) if i < 20)
    f = (folder or d.Folder)(out, refuse)
    p = prog.seed_stage(seed, d.ids, range(d.n), view, d.draws, c if cert else None, order, f, binding)
    return p, f, reads

def back(p, folder):
    state = json.loads(json.dumps(st.handed(p)))
    return st.restore(state, lambda arm: (folder / arm).read_bytes(), d.index)

def stored(name):
    return st.restore(J(W / name / 'receipts.json')['handed'], lambda arm: (W / name / arm).read_bytes(), d.index)

def finish(prog, writer, parts, out):
    r = prog.combined(parts, d.ids, d.draws, d.index)
    p = prog.paired(r, parts, d.draws)
    t = iter(range(1000, 2000)); o = base.Origin(out)
    kw = {} if writer is oldsink else dict(paired=p)
    rc = writer.finish(r, dual.COLUMNS, paper29, mtr_parent29, o, base.Store(), lambda: next(t), offered=d.SEEDS, **kw)
    return rc, o.root, r, p

def same(x, y):
    """Own comparison of a raw value with its JSON form; no use of the reviewed code."""
    if isinstance(x, dict): return set(map(str, x)) == set(y) and all(same(v, y[str(k)]) for k, v in x.items())
    if isinstance(x, (list, tuple)): return len(x) == len(y) and all(same(a, c) for a, c in zip(x, y))
    if isinstance(x, (float, np.floating)): return type(y) is float and float(x).hex() == y.hex()
    return x == y

def table_same(raw, got):
    return set(raw) == set(got) and all(got[k] == {'n': v['n']} if v.get('n', 5) <= 4 else same(v, got[k]) for k, v in raw.items())
