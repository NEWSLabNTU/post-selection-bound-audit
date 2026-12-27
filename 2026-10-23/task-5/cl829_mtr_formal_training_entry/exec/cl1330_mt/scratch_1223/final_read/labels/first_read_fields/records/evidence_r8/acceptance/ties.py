"""Can the F journal alone tie F_projection and the table of F_statistics to this seed? Recomputed from gain columns, compared with the records."""
from common import *
for src in ('s06', 's07', 's08', 's06_menus', 's07_refused', 'many06'):
    f = S / src; bad = []; h, R = K.journal((f / 'F').read_bytes(), bad, 'F'); n = len(R)
    m = [r['order_rows'] for r, _ in R]
    dele = [x[1:1 + k] for (_, x), k in zip(R, m)]; swap = [x[1 + k:] for (_, x), k in zip(R, m)]
    t = json.loads((f / 'F_statistics').read_bytes().split(b'\n', 1)[0])['table']
    pos = lambda v: max(0., float(v.max())) if len(v) else 0.
    H = np.array([pos(x[:, 3]) for x in swap]); Hd = np.array([pos(a[:, 3]) if len(b) else 0. for a, b in zip(dele, swap)]); E = np.array([x[0, 0] for _, x in R])
    cv = np.array([np.nan if r['cv_mm'] is None else r['cv_mm'] for r, _ in R]); Hda = np.array([pos(a[:, 3]) for a in dele]); W = np.array([pos(-x[:, 3]) for x in swap])
    out = {'H': H.mean(), 'Hdel': Hd.mean(), 'Hdelall': Hda.mean(), 'W': W.mean(), 'CV': np.nanmean(cv), 'model_minus_CV': np.nanmean(E - cv)}
    print(src, 'table, largest difference mm %.1e' % max(abs(out[k] - t[k]['mean']) for k in out), end=' | ')
    p = json.loads((f / 'F_projection').read_bytes())['document']
    if p['status'] == 'complete':
        a, q = np.concatenate([x[:, 5] for x in dele]), p['point']; b = np.concatenate([x[:, 3] for x in dele])
        print('projection', (int((a < -1).sum()), int((abs(a) > 1).sum()), int((b < -1).sum()), int((abs(b) > 1).sum()), len(a)) ==
              (q['primary']['losses'], q['primary']['actions'], q['variants']['top1']['losses'], q['variants']['top1']['actions'], p['raw_id']['deletions']), end='')
    print()
