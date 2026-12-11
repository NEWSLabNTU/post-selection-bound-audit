"""CL739 supplement 02 r2: predicted z of the family-1 must-fail case of P17, computed BEFORE the P17 rerun.

On the P17 fixture (tests.test_cl739_r2.make_fixture_739, seed 7; synthetic object IDs seed 1) and its adjacent pairs:
  E2 = D * sum |W1 & W2|^2 / |W1 | W2|            (family-2 expectation, supplement 01)
  E1 = D * sum |W1 & W2|^2 / (|W1| |W2|)           (family-1 expectation, supplement 02 r2 s1)
SE of the family-1 summed count: sd of family-1 per-draw totals simulated with a DIFFERENT seed prefix (73900, not
739), n_sim draws, times sqrt(D).  Predicted z = (E1 - E2) / SE.  Also reported for the alternative fixture `--keep`.
usage: python -I -B tools/predict_p17_z.py CODE_DIR OUT_JSON [n_sim] [keep]
"""
import json
import math
import os
import shutil
import sys
import tempfile

code, out = sys.argv[1], sys.argv[2]
n_sim = int(sys.argv[3]) if len(sys.argv) > 3 else 400
keep = float(sys.argv[4]) if len(sys.argv) > 4 else None
sys.path.insert(0, code)
import numpy as np                                       # noqa: E402
from cl162 import core as C                              # noqa: E402
from cl162 import object_ids as OI                       # noqa: E402
from cl162 import planted as P                           # noqa: E402
from cl162 import stage0 as S0                           # noqa: E402
from tests.test_cl739_r2 import make_fixture_739         # noqa: E402

D = 19
tmp = tempfile.mkdtemp(prefix='cl739pred_')
try:
    feat, lab, ids = make_fixture_739(tmp)
    if keep is not None:
        ids = os.path.join(tmp, 'ids_keep.json')
        OI.synthetic(feat, ids, seed=1, keep=keep)
    dev = C.Dev(feat)
    ob = P.ObjectTable(ids, dev)
    pairs, stop = S0.adjacent_pairs(dev, ob)
    assert stop is None
    res = {'fixture': 'make_fixture_739(seed 7)', 'object_ids': 'synthetic seed 1' + ('' if keep is None else ', keep=%g' % keep),
           'object_ids_sha256': ob.sha256, 'D': D, 'n_sim': n_sim, 'sim_seed_prefix': 73900, 'roles': {}}
    work = []
    for e, e2 in pairs:
        if dev.repl[e] and dev.repl[e2]:
            work.append((int(dev.widx[e]), int(dev.widx[e2])))
    for role in (0, 1):
        s2 = s1 = 0.0
        com = []
        for w, w2 in work:
            a, b = ob.ids(w, role), ob.ids(w2, role)
            i = len(set(a) & set(b))
            u = len(set(a) | set(b))
            if u:
                s2 += i * i / u
                s1 += i * i / (len(a) * len(b))
            com.append([(a.index(x), b.index(x)) for x in set(a) & set(b)])
        # simulate family-1 per-draw totals with the different seed prefix
        tot = []
        for j in range(1, n_sim + 1):
            t = 0
            for (w, w2), cm in zip(work, com):
                if not cm:
                    continue
                L1 = len(ob.ids(w, role)); L2 = len(ob.ids(w2, role))
                r1 = np.random.Generator(np.random.PCG64(np.random.SeedSequence([73900, 1, j, w])))
                r2 = np.random.Generator(np.random.PCG64(np.random.SeedSequence([73900, 1, j, w2])))
                p1 = r1.permutation(14); q1 = r1.permutation(int(dev.n_rows[w] // 14))
                p2 = r2.permutation(14); q2 = r2.permutation(int(dev.n_rows[w2] // 14))
                m1, m2 = (p1, p2) if role == 0 else (q1, q2)
                ida, idb = ob.ids(w, role), ob.ids(w2, role)
                t += sum(1 for x, y in cm if ida[int(m1[x])] == idb[int(m2[y])])
            tot.append(t)
        m = sum(tot) / n_sim
        sd = math.sqrt(sum((x - m) ** 2 for x in tot) / (n_sim - 1))
        se = sd * math.sqrt(D)
        E1, E2 = D * s1, D * s2
        res['roles'][P.ROLES[role]] = {'E_family2': E2, 'E_family1': E1, 'difference_E1_minus_E2': E1 - E2,
                                       'sim_mean_per_draw': m, 'exact_per_draw_E1': s1, 'sim_sd_per_draw': sd,
                                       'se_of_sum_D': se, 'predicted_z': (E1 - E2) / se if se > 0 else None}
finally:
    shutil.rmtree(tmp, ignore_errors=True)
if os.path.exists(out):
    raise SystemExit('output exists')
json.dump(res, open(out, 'w', encoding='utf-8'), indent=1)
print(json.dumps(res['roles'], indent=1))
