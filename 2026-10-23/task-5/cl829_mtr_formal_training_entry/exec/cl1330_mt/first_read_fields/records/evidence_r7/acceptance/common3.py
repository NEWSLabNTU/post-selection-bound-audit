"""Shared by the reviewer's scripts. Reads the sealed made-up seeds, writes only below this folder."""
import sys, os, json, shutil, copy, time
from pathlib import Path
SRC = Path(r'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
HERE = Path(__file__).resolve().parent
SEALED = HERE.parent / 'ff7'
sys.path.insert(0, str(SRC))
import made35 as d
import numpy as np
import projection33, profile33, endpoint36, fields31, check_statistics31
import staged_r7 as staged
import mtr_sink34 as sink
import mtr_parent29, paper29, run_sink_r1 as base
import check_records36 as K, check_extra36 as X
from fit29 import dual, native, main
wire = staged.wire
N = sink.NAMES
S = d.SEEDS
J = lambda p: json.loads(Path(p).read_bytes())

def copy_seed(src, dst):
    dst = HERE / dst
    if dst.exists(): raise SystemExit('exists ' + str(dst))
    shutil.copytree(src, dst)
    return dst

def doc(change):
    def inner(b):
        x = json.loads(b); r = change(x['document']); return wire(x)
    return inner
def head(change):
    def inner(b):
        line, _, rest = b.partition(b'\n'); h = json.loads(line); change(h); return wire(h) + rest
    return inner
def arrays(change):
    def inner(b):
        h, v = X.record(b); v = {k: x.copy() for k, x in v.items()}; change(v)
        return wire(dict(h, arrays=[[k, list(x.shape)] for k, x in v.items()])) + b''.join(x.astype('<f8').tobytes() for x in v.values())
    return inner
def edit(folder, arm, change):
    p = Path(folder) / arm
    p.write_bytes(change(p.read_bytes()))

def state_of(folder, name='receipts.json'):
    """The parent's stored state, with receipts renewed for the bytes in the folder (as if the writer had sealed these bytes)."""
    h = J(Path(folder) / name)['handed']
    for arm in list(h['receipts']):
        p = Path(folder) / arm
        if p.exists() and arm not in ('F', 'C'): h['receipts'][arm] = d.H(p.read_bytes())
    return h

def joint(folders, name, states=None):
    parts = {}
    for i, f in enumerate(folders):
        x = staged.restore(states[i] if states else state_of(f), lambda arm: (Path(f) / arm).read_bytes(), d.index)
        parts[x.seed] = x
    r = staged.combined(parts, d.ids, d.draws, d.index)
    staged.beside(r, parts, d.ids)
    p = staged.paired(r, parts, d.draws)
    origin = base.Origin(HERE / name)
    ticks = iter(range(1000, 2000))
    rc, note, pins = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, origin, base.Store(), lambda: next(ticks), offered=S, paired=p)
    return rc, note, origin.root, r, p

def judge(root, folders, n=None):
    code, bad, held = X.verdict(root, n or d.n, [[f] for f in folders])
    st = check_statistics31.verdict(root / N['statistics'])
    return code, bad, held, st

def rebuilt(root, name, changes):
    """Copy of a member folder with one member changed and an exit record that names the new bytes."""
    out = HERE / name
    shutil.copytree(root, out)
    pins = {}
    for k, change in changes.items():
        x = J(out / N[k]); change(x)
        (out / N[k]).write_bytes(sink.wire(x)); pins[k] = d.H((out / N[k]).read_bytes())
    e = J(out / N['exit']); e.update(pins)
    (out / N['exit']).write_bytes(sink.wire(e))
    return out
