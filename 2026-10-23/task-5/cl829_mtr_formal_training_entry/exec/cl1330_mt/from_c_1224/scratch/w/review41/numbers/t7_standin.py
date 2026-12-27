"""Would one label-free pass of the registered reader on a stand-in truth have found my bad inputs before any opening? No label file is opened here.
Stand-in truth = the Top-1 path of S0 plus a made displacement; no window has a selected object. Usage: t7_standin.py <RELEASE.json> [...]"""
import json, sys, time, traceback
from pathlib import Path
from types import SimpleNamespace as NS
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
sys.path[:0] = [str(Q / 'code'), str(Q / 'rehearsal')]
import numpy as np
import common41 as c, ledger41
from fit29 import main
for p in map(Path, sys.argv[1:]):
    doc = json.loads(p.read_bytes())
    rel, seed, t = NS(doc=doc, mode=doc['mode']), 20261006, time.time()
    src = c.reader(rel, 'standin')
    src.roster(); src.histories(); src.open(seed)
    y = []

    def stream():
        for i, (m, raw, side, oside, oarr) in enumerate(src.formal(seed)):
            r = np.random.default_rng([41, i])
            s = (.1 * np.arange(1, 31) / 3)[:, None]
            y.append(raw['traj'][0, raw['top1'][0]].astype(float) + (r.normal(size=2) * [2, .5] + [.4, 0]) * s + r.normal(size=2) * s ** 2)
            m.selected_ids = frozenset()
            n = len(oside['tensor_sha256'])
            yield m, raw, y[i], src.cv[i], oarr['traj'][np.arange(n), oarr['top1']]
    try:
        z = main.summarize_one('MTR', seed, src.ids, src.origin, stream(), src.cuts, ledger41.table(src.files, doc['tables'][str(seed)], seed), c.registered(len(src.ids)),
                               c.second_view(src, seed, y), tuple(map(float, doc['science']['tolerance'])))
        said = 'accepted, gate %s' % z.gate['pass']
    except Exception as e:
        w = traceback.extract_tb(e.__traceback__)[-1]
        said = 'REFUSED %s at %s:%d %s' % (type(e).__name__, Path(w.filename).name, w.lineno, w.name)
    print('%-16s tolerance %s  %s  %.0f s, %d label files opened' % (p.parents[2].name, doc['science']['tolerance'], said, time.time() - t,
          sum(1 for q in ([doc['rehearsal']['args'].get('note')] if doc['rehearsal']['args'] else []) if Path(q).exists() and p.parents[2].name == 'never')), flush=True)
