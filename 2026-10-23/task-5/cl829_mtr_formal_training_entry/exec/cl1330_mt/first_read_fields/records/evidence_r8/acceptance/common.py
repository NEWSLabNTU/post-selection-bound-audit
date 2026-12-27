"""Shared by this reviewer's scripts: copies of sealed made-up seeds, changed in the scratch folder only."""
import sys, json, shutil, copy
from pathlib import Path
SRC = Path(r'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
HERE = Path(__file__).resolve().parent
S = HERE.parent / 'ff8'
sys.path.insert(0, str(SRC))
import numpy as np
import check_records38 as K
wire = lambda x: (json.dumps(x, allow_nan=False, sort_keys=True, separators=(',', ':')) + '\n').encode()
H = K.sha
def head(change):
    def f(b):
        line, _, rest = b.partition(b'\n'); h = json.loads(line); change(h); return wire(h) + rest
    return f
def doc(change):
    def f(b):
        x = json.loads(b); change(x['document']); return wire(x)
    return f
def arrays(change):
    def f(b):
        h, v = K.record(b); v = {k: x.copy() for k, x in v.items()}; change(v)
        return wire(dict(h, arrays=[[k, list(x.shape)] for k, x in v.items()])) + b''.join(x.astype('<f8').tobytes() for x in v.values())
    return f
def rows(blob):
    at = blob.index(b'\n') + 1; yield blob[:at], None
    while at < len(blob):
        end = blob.index(b'\n', at) + 1; r = json.loads(blob[at:end]); z = end + 48 * r['rows'] + 16 * r['order_rows']
        yield r, blob[end:z]; at = z
def case(name, src, _=None, **edits):
    """edits: record -> function of its bytes. Written into a new folder, judged, folder removed."""
    f = HERE / 'case'; shutil.rmtree(f, ignore_errors=True); shutil.copytree(S / src if isinstance(src, str) else src, f)
    for arm, change in edits.items():
        p = f / arm
        if change is None: p.unlink()
        else: p.write_bytes(change(p.read_bytes()) if callable(change) else change)
    if _: _(f)
    c, bad, st, ofc, held, line = K.verdict(f); shutil.rmtree(f)
    print('%-8s exit %d  %-62s F %s | C %s %s' % ('ACCEPTED' if c in (0, 3) else 'refused', c, name, [x[:110] for x in bad[:4]], st, [x[:110] for x in ofc[:3]]), flush=True)
    return c, bad, st, ofc, held
