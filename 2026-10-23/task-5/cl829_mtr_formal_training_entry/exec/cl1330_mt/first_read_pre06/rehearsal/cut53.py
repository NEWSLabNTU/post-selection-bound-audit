"""One pass over F of 06 through the reader of the read: what the fits are given of every window except the truth goes into one file, so that trials of made-up truths need not
ask the disk again. No label: the places the label-free release names are closed in this process before anything is opened (labels41.close); O and C are not opened.
The row of each window is made by the program's own native.reduce_window with a stand-in truth; only what does not depend on it is kept.
Usage: cut53.py <label-free RELEASE.json or parts.json or generated:<root>:<n>> <seed> <new file.npz>"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'code')]
import common41 as c
import labels41
import ledger41
from fit29 import main, native
from store41 import wire

if __name__ == '__main__':
    what, seed, out = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3])
    files, t0 = None, time.time()
    if what.startswith('generated:'):
        import generated41
        _, root, n = what.rsplit(':', 2) if what.count(':') == 2 else (None, what[len('generated:'):].rsplit(':', 1)[0], what.rsplit(':', 1)[1])
        files = generated41.Generated(root, n=int(n))
        doc = files.entries()
    else:
        doc = json.loads(Path(what).read_bytes())
        labels41.close(doc['labels'].get('closed', []))
    src = ledger41.Source(files or ledger41.Files(), doc['inputs'], doc['ledgers'], doc['counts'], 'latest_consecutive_pair')
    src.roster()
    src.histories()
    src.open(seed)
    lib, rows, paths = main.library(), [], []
    for i, (m, raw, *_) in enumerate(src.formal(seed, order=False)):
        m.selected_ids, m.has_annotation = None, False
        s0 = np.array(raw['traj'][0, int(raw['top1'][0])], np.float64)
        r = native.reduce_window(lib, 'MTR', m, raw, s0 + 1., src.cv[i], np.zeros((sum(x is not None for x in m.slots) - 1, 30, 2)), src.cuts, i)
        y = r.Y.astype(np.float32)
        assert np.array_equal(y.astype(np.float64), r.Y) and r.kind[0] == 0 and (np.diff(r.kind) >= 0).all() and np.array_equal(r.Y[0], s0)
        paths.append(np.concatenate([y[:1], y[r.kind == 2]]))
        rows.append((r.key, r.lex, r.L, r.v, r.X, r.M6, -1 if r.k0 is None else r.k0))
        if i % 500 == 0:
            print(time.strftime('%F %T'), 'window', i, 'of', len(src.ids), '%.0f s' % (time.time() - t0), flush=True)
    keys, lex, L, v, X, M6, k0 = zip(*rows)
    assert list(keys) == list(src.ids)
    np.savez(out, ids=np.array(keys), lex=np.array(lex), L=np.array(L), v=np.array(v), X=np.array(X), M6=np.array(M6), k0=np.array(k0), count=np.array([len(p) - 1 for p in paths]),
             paths=np.concatenate(paths), index=np.array(src.index), pins=np.array(wire(doc['ledgers'][str(seed)]['F']['pins']).decode()))
    print(time.strftime('%F %T'), 'kept', len(rows), 'windows,', sum(len(p) - 1 for p in paths), 'replacements,', out.stat().st_size, 'bytes, %.0f s' % (time.time() - t0),
          '| files', getattr(src.files, 'files', None), 'bytes', getattr(src.files, 'bytes', None))
