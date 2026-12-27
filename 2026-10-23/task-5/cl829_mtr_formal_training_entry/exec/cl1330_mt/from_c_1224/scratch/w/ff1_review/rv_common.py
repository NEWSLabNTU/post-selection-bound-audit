import sys, json, hashlib
from pathlib import Path
F = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_fields')
W = Path(r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff1')
R = Path(r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad\w\ff1_review')
sys.path.insert(0, str(F))
import made30 as d
import fields30, check_statistics30
import staged_r2 as st
import mtr_sink30 as sink
import mtr_parent29, paper29
import run_sink_r1 as base
from fit29 import dual
J = lambda p: json.loads(Path(p).read_bytes())

def reads():
    return {'F': 0, 'second view': 0, 'C': 0, 'O_CERT': 0}

def stage(seed, out, large=7, good=True, refuse=(), cert_change=None, folder=None, with_cert=True, order_change=None):
    view, cert, order, binding = d.seed_inputs(seed, large, good, reads())
    if cert_change: cert.stream = cert_change(cert.stream)
    if order_change: order = order_change(order)
    f = (folder or d.Folder)(out, refuse)
    p = st.seed_stage(seed, d.ids, range(d.n), view, d.draws, cert if with_cert else None, order, f, binding)
    return p, f

def back(seed, receipts, folder):
    # through JSON, as between two processes
    rc = json.loads(json.dumps(receipts))
    return st.restore(seed, rc, lambda arm: (folder / arm).read_bytes(), d.index)

def stored(name):
    x = J(W / name / 'receipts.json')
    return st.restore(x['seed'], x['receipts'], lambda arm: (W / name / arm).read_bytes(), d.index)

def finish(parts, out, offered=None):
    r = st.combined(parts, d.ids, d.draws, d.index)
    p = st.paired(r, parts, d.draws)
    t = iter(range(1000, 2000))
    o = base.Origin(out)
    rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, o, base.Store(), lambda: next(t), offered=offered or d.SEEDS, paired=p)
    return rc, o.root, r, p
