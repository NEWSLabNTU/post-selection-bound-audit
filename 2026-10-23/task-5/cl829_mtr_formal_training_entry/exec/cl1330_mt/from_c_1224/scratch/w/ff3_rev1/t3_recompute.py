"""Reviewer's check 3: own recomputation of the stored records of seeds 06..08 from the made-up windows, from the text only."""
import json, sys
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
sys.path[:0] = [str(F)]
import made32 as d
import numpy as np
R = Path(sys.argv[1])
doc = lambda f, a: json.loads((f / a).read_bytes().split(b'\n', 1)[0])['document']
nn = lambda v: np.sqrt((v ** 2).sum(-1))
for tag in ('s06', 's07', 's08'):
    f = R / tag
    seed, large, good, kind = json.loads((f / 'receipts.json').read_bytes())['args']
    pairs = json.loads((f / 'test_only.json').read_bytes())['pairs']
    P, G = doc(f, 'F_projection'), doc(f, 'F_profile')
    W, dirs = [], {'top1': [], 'min6': []}
    prof, tier = [], []
    for i in range(d.n):
        m, raw, y, cv, _ = d.window(seed, i, large, good == 'good', kind)
        k = [j for j, t in enumerate(m.physical) if t[0] != 2]
        q, p, kept = raw['traj'][k].astype(float), raw['probs'][k].astype(float), raw['kept_ids'][k]
        J = 1000 * nn(q - y).mean(-1)
        sel = dict(top1=[int(np.flatnonzero(p[r] == p[r].max())[0]) for r in range(len(k))],
                   min6=[min((J[r, z], z) for z in kept[r])[1] for r in range(len(k))])
        W.append((q, y, J, sel, kept, len(m.outs)))
        for v in dirs:
            e = q[0, sel[v][0]] - y
            l = nn(e)[:, None]
            dirs[v].append(np.divide(e, l, out=np.zeros_like(e), where=l > 0))
        t = [9, 19, 29]
        mean = sum(p[0, z] * q[0, z][t, 0] for z in range(64))
        prof.append([mean - y[t, 0], q[0, sel['top1'][0]][t, 0] - y[t, 0], np.full(3, np.nan) if cv is None else cv[t, 0] - y[t, 0]])
        h = m.history['s0_obj_trajs'][0]
        s = np.hypot(h[20, 35], h[20, 36])
        ok = m.history['s0_obj_trajs_mask'][0][10:21].all()
        a0 = 2 * np.polyfit(np.arange(-10, 1) * .1, h[10:21, 0], 2)[0] if ok else None
        tier.append((0 if s < .5 else 1 if s < 5 else 2, -1 if a0 is None else 0 if a0 < -.5 else 2 if a0 > .5 else 1))
    out = {}
    for v in dirs:
        c = np.zeros(5, int); tv = np.zeros((2, 2, 3), int); ids = dict(switched=0, entered=0, left=0, out=0)
        for i, (q, y, J, sel, kept, L) in enumerate(W):
            s = sel[v]
            for r in range(1, len(q)):
                D = J[0, s[0]] - J[r, s[r]]
                dl = q[r, s[r]] - q[0, s[0]]
                g = -1000 * (dirs[v][i] * dl).sum(-1).mean()
                e, u = nn(q[0, s[0]] - y), nn(dl)
                b = 1000 * np.mean([min(uu * uu / (2 * ee), 2 * uu) if ee > 0 else 2 * uu for ee, uu in zip(e, u)])
                ids['switched'] += s[r] != s[0]; ids['entered'] += s[r] not in kept[0]; ids['left'] += s[0] not in kept[r]
                ids['out'] += s[r] not in kept[r]
                if abs(D) > 1:
                    c += [D < -1 and g < 0, D < -1, g < 0 or g > b, 1, np.sign(D) == np.sign(g)]
                    if len(pairs[i]):
                        tv[0, int(D < 0), int(np.sign(g)) + 1] += 1
                        for z in pairs[i]:
                            tv[1, int(D < 0), int(np.sign(-(dirs[v][z] * dl).sum(-1).mean())) + 1] += 1
        out[v] = c, tv, ids
    pr = P['point']
    a = [pr['primary'][k] for k in ('loss_hits', 'losses', 'certified', 'actions', 'agreement_hits')]
    b = [pr['variants']['top1'][k] for k in ('loss_hits', 'losses', 'certified', 'actions', 'agreement_hits')]
    print(tag, 'min6 counts', a == out['min6'][0].tolist(), a, '| top1', b == out['top1'][0].tolist(), b)
    dn = pr['donor']
    print('   donor table', [[dn[s][k + '_sign_counts'] for k in ('gain', 'loss')] for s in ('own', 'donor')] == out['min6'][1].tolist())
    x = P['raw_id']
    print('   raw ids', (x['switched']['actions'], x['entered']['actions'], x['left']['actions'], x['deletion_top1_outside_its_six']['actions'])
          == (out['min6'][2]['switched'], out['min6'][2]['entered'], out['min6'][2]['left'], out['top1'][2]['out']))
    # donor sign cell of the Top-1 companion uses the donors' own Top-1 directions
    t1 = P['companion']['top1']['delete']['sign']['1']['all']['action']['donor']
    tv = out['top1'][1][1]
    print('   top1 companion donor rate', t1, (tv[0, 2] + tv[1, 0]) / tv.sum())
    E, T = np.array(prof), np.array(tier)
    bad, cnt = [], 0
    for li, l in enumerate(('mean64', 'top1', 'CV')):
        for ti, t in enumerate((10, 20, 30)):
            for c in ['all'] + ['p%d' % z for z in range(3)] + ['p%da%d' % (z, w) for z in range(3) for w in range(3)]:
                m = np.ones(d.n, bool) if c == 'all' else (T[:, 0] == int(c[1])) & ((T[:, 1] == int(c[3])) if len(c) == 4 else True)
                e = E[:, li, ti]; m = m & np.isfinite(e); got = G['cells']['%s_%d_%s' % (l, t, c)]
                if m.sum() <= 4:
                    ok = got == {'n': int(m.sum())}
                else:
                    with np.errstate(all='ignore'):
                        z = np.array([np.where(m, e, 0)[r].sum() / m[r].sum() for r in d.draws])
                    band = None if np.isnan(z).any() else np.quantile(z, [.025, .975])
                    ok = abs(got['mean_m'] - e[m].mean()) < 1e-12 and abs(got['median_m'] - np.median(e[m])) < 1e-12 and got['undefined'] == int(np.isnan(z).sum()) and ((band is None) == (got['A95'] is None)) and (band is None or np.abs(band - got['A95']).max() < 1e-12)
                    cnt += 1
                if not ok: bad.append((l, t, c))
    print('   12b cells: with values', cnt, 'different', bad, 'a0 missing', G['a0_missing'], int((T[:, 1] < 0).sum()))
