"""Helpers of this reviewer: a joint step from seed folders, and records with changed content."""
import json, sys, shutil
from pathlib import Path
import made40 as d
import numpy as np
import check_extra40, check_records40 as K
import staged_r10 as staged
import mtr_sink40 as sink, mtr_parent29, paper29
import run_sink_r1 as base
from fit29 import dual
R = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff10_rev1')
T40 = R.parent / 't40'
J = lambda p: json.loads(Path(p).read_bytes())

def joint(folders, name, states=None, offered=d.SEEDS, ids=None):
    parts, st = {}, []
    for k, f in enumerate(folders):
        h = (states or {}).get(k) or J(f / 'receipts.json')['handed']
        x = staged.restore(h, lambda arm: (f / arm).read_bytes(), d.index)
        parts[x.seed] = x
        st.append((h, [f]))
    r = staged.combined(parts, d.ids, d.draws, d.index)
    staged.beside(r, parts, ids or d.ids)
    p = staged.paired(r, parts, d.draws)
    t = iter(range(1000, 2000))
    o = base.Origin(R / name)
    rc = sink.finish(r, dual.COLUMNS, paper29, mtr_parent29, o, base.Store(), lambda: next(t), offered=offered, paired=p)
    return r, o.root, st, rc
