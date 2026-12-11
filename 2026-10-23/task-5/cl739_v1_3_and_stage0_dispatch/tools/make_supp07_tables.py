"""CL739 supplement 07 rehearsal tooling: two real-shaped SYNTHETIC label tables on the real object-ID structure.
  persist : noise N(0, 40) + a persistent component N(0, 20) per identity (recording, object, role) on Top-1 of D and
            Gdel (slot component on both, candidate component on D); other metrics as labels.make_synthetic.
  cF      : noise N(0, 40) + 2.0 * f on D Top-1 and -1.5 * f_del on Gdel Top-1 (planted.Surfaces, label-free).
Written with labels.write_label_table (synthetic marker).  No real gain is read.
usage: python -I -B make_supp07_tables.py CODE_DIR FEATURES OBJECT_IDS OUT_DIR KIND SEED
"""
import sys

code, feat, ids, out, kind, seed = sys.argv[1:7]
sys.path.insert(0, code)
import numpy as np                       # noqa: E402
from cl162 import core as C              # noqa: E402
from cl162 import labels as LB           # noqa: E402
from cl162 import planted as P           # noqa: E402

dev = C.Dev(feat, load_x=False)
ob = P.ObjectTable(ids, dev)
rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([739, 70, int(seed)])))
D = rng.normal(0.0, 40.0, (3, 3, dev.n_oi))
G = rng.normal(0.0, 30.0, (3, 3, dev.n_o))
if kind == 'persist':
    us, uc = {}, {}
    for w in range(dev.n_repl):
        rec = int(dev.rec[dev.repl_eval[w]])
        L = int(dev.n_rows[w] // 14)
        a = int(dev.row_off[w])
        for p, o in enumerate(ob.slot[w]):
            u = us.setdefault((rec, o), rng.normal(0.0, 20.0, 3))
            G[:, 0, w * 14 + p] += u
            D[:, 0, a + p * L:a + (p + 1) * L] += u[:, None]
        for q, i in enumerate(ob.cand[w]):
            u = uc.setdefault((rec, i), rng.normal(0.0, 20.0, 3))
            D[:, 0, a + q:a + 14 * L:L] += u[:, None]
elif kind == 'cF':
    surf = P.Surfaces(dev)
    D[:, 0, :] += 2.0 * surf.f[None, :]
    G[:, 0, :] += -1.5 * surf.fdel[None, :]
else:
    raise SystemExit('kind')
n = dev.n
J = np.empty((3, 3, n)); S = np.zeros((3, n), np.int8)
J[:] = 800.0
h = LB.write_label_table(out, {'D': D, 'Gdel': G, 'JS0': J, 'switch': S},
                         {'generator': {'kind': 'CL739 supp07 rehearsal ' + kind, 'seed': int(seed),
                                        'object_ids_sha256': ob.sha256}}, feat)
print({k: v['sha256'] for k, v in h['arrays'].items()})
