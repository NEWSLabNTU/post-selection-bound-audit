"""Where the single coincidence of d_journal.py in F of seed 08 lies: compare with the registered array values of that file."""
from pathlib import Path
import numpy as np
import made35 as d
from d_tools import journal
F = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff6/s08/F')
out = []
for i in range(d.n):
    m, raw, y, cv, o = d.window(20261008, i, 6, True, 'raw')
    for r in (raw, d.certificate(20261008, i, raw)):
        e = 1000 * np.linalg.norm(r['traj'][:, :, 29].astype(float) - y[29], axis=-1)
        t = r['probs'].argmax(1); top = e[np.arange(len(t)), t]
        out += [(e.ravel(), i), (top, i), (top[0] - top, i)]
table = np.concatenate([np.abs(a) for a, _ in out]); own = np.concatenate([np.full(a.size, i) for a, i in out])
order = np.argsort(table); table, own = table[order], own[order]
where = []
for i, (r, x, o) in enumerate(journal(F)[1]):
    for name, b in (('action', x), ('order', o)):
        v = np.abs(b).ravel(); k = np.clip(np.searchsorted(table, v), 1, len(table) - 1)
        for kk in (k, k - 1):
            hit = np.flatnonzero((np.abs(table[kk] - v) <= 1e-11 * np.maximum(v, 1)) & (v > 1e-3))
            where += [dict(window=i, block=name, column=int(j % b.shape[1]), value=float(v[j]), fde=float(table[kk][j]), fde_of_window=int(own[kk][j])) for j in hit]
