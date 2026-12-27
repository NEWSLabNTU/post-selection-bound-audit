"""Batch effect of the forwards behind the readings (supplement CL1020-33 section 1 item 2).  Descriptive, no gate.

Scenes: those of the stop report, chosen again by the same rule and the same forwards (free_v3 requests: six or fewer
one-action combinations plus three random deletions per batch): per seed the 12 scenes with the largest difference from
the ledger, plus every 100th scene.
Combinations: every combination of two or more actions that the analysis would request there: S_k, H_k, H'_k per donor,
deletions (true, donor, random), and S_k before the threshold tau ('S_all', so that non-acting scenes count too).
The choice of S_k, H_k ... needs labels, so it is made here with the SYNTHETIC labels of stand-in A; the forwards are
the real models on the real scenes.
Layouts: 'formal' = the request the label process / label-free stage sends (S of one scene and seed; the descriptive
arms of one scene and seed; the three random deletions); 'full' = all of the scene's combinations in one request, filled
up with one-action combinations to a multiple of 128.
Reported: mean over 30 frames of |Top-1 path (formal) - Top-1 path (full)| in mm per scene and distinct combination.
usage: batch_effect.py CONFIG_STANDIN OUT.json
"""
import json
import os
import sys
import tempfile
import time

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CODE)
import wmo_common as U  # noqa: E402
from wmo_free import all_keys  # noqa: E402
from wmo_pool import ForwardPool  # noqa: E402


def singles(arrays, kind, n_occ, L):
    """Row numbers of the v3 check: S0; D(1), D(last); R(1,0), R(last,last), R(middle,middle)."""
    nv = n_occ + 1
    want = [(0, None, None)] + ([(1, o, None) for o in sorted({1, nv - 1})] if nv > 1 else []) + \
        (sorted({(2, 1, 0), (2, nv - 1, L - 1), (2, (nv + 1) // 2, L // 2)}) if L else [])
    o_, i_ = np.asarray(arrays['o_slot']).astype(int), np.asarray(arrays['i_index']).astype(int)
    return [int(np.flatnonzero((kind == t) & ((o_ == o) if t else True) & ((i_ == i) if t == 2 else True))[0]) for t, o, i in want]


def stats(v, ch):
    v = np.asarray(v, float)
    if not len(v):
        return {'n': 0}
    return {'n': len(v), 'median_mm': float(np.median(v)), 'p99_mm': float(np.percentile(v, 99)), 'max_mm': float(v.max()), 'top1_mode_changes': int(np.sum(ch))}


def main():
    cfg = json.load(open(sys.argv[1], encoding='utf-8'))
    if cfg['mode'] != 'standin':
        raise SystemExit('synthetic labels only')
    U.check_code(cfg)
    import cl240_core as C
    import cl1005_core as M
    import wmo_core as W
    from womdr import inputs as IN
    log = lambda m: print(U.now(), m, flush=True)  # noqa: E731
    I = U.Inputs(cfg, log)
    ids = I.cache.ids
    fin = json.load(open(U.bound(cfg['products']['final_ids']), encoding='utf-8'))['ids']
    f_at = {w: i for i, w in enumerate(fin)}
    with np.load(U.bound(cfg['standin_truth']), allow_pickle=False) as z:
        at = {str(w): i for i, w in enumerate(z['ids'])}
        y = np.asarray(z['gt'], np.float64)[[at[w] for w in fin]]
    n = len(fin)
    fold = np.array([I.mapping['fold'][w] for w in fin])
    Ls = [int(I.metas[w]['L_w']) for w in fin]
    hist = {r['scenario_id']: r for r in IN.load_table_csv(cfg['history'], 'h')}
    tmp = tempfile.mkdtemp(dir=os.environ['TMPDIR'])
    pool = ForwardPool(U.child_configs(cfg, tmp, 'standin'), os.path.join(tmp, 'err'), on_event=lambda nm, **k: log('child %s %s' % (nm, json.dumps(k))))
    pool.ensure()
    if pool.at != 0:
        raise SystemExit('the GPU child is needed')
    out = {'seeds': {}, 'units': 'mm, mean over 30 frames of the Top-1 path difference', 'labels': 'synthetic (choice of the combinations only)',
           'delta_W_mm_registered': 3.7892810716184755}
    pooled = {}
    for si, s in enumerate(U.SEEDS):
        # ------------------------------------------------------------ the stop report's scenes, by the same rule
        worst = np.zeros(len(ids))

        def jobs1():
            for p, w in enumerate(ids):
                arrays, kind = I.actions(s, w)
                meta = I.metas[w]
                rows = singles(arrays, kind, int(meta['n_occ']), int(meta['L_w']))
                ks = all_keys(arrays, kind)
                rd = []
                if int(meta['L_w']) >= 1:
                    dr = M.random_deletions(si + 1, int(meta['superset_index']), int(meta['n_occ']))
                    rd = [M.combo_key([int(o) for o in dr[k]], ()) for k in M.KS]
                yield (rows, arrays), p, {s: [ks[r] for r in rows] + rd}

        def deliver1(tag, p, res):
            rows, arrays = tag
            worst[p] = np.abs(res[str(s)][0][:len(rows)].astype(np.float64) - np.asarray(arrays['traj'])[rows].astype(np.float64)).max()
        pool.run(jobs1(), deliver1)
        pick = sorted(set(np.argsort(-worst)[:12].tolist()) | set(range(0, len(ids), 100)))
        log('seed %d: %d scenes, v3 layout max %.6f mm, over 1 mm %d' % (s, len(pick), worst.max() * 1e3, (worst > 1e-3).sum()))
        # ------------------------------------------------------------ selections with synthetic labels
        s0f = {r['scenario_id']: r for r in IN.load_table_csv(cfg['s0_features'][str(s)], 's')}
        dev, X = W.f0_matrix(fin, fold, hist, s0f, Ls, [I.cache.indices[I.cache.pos[w]] for w in fin])
        Y0, acts = np.empty((n, 30, 2)), {}
        for i, w in enumerate(fin):
            arrays, kind = I.actions(s, w)
            Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
            Y0[i] = Y[0]
            if Ls[i]:
                acts[i] = (Y, kind)
        with open(U.bound(cfg['products']['seeds'][str(s)]['aggregates']), encoding='utf-8') as f:
            pf = json.load(f)['arms']['per_fold']['S|F0']
        st = W.SeedState(si, dev, X, acts, Y0, y, pf, I.mapping['lexical'])
        use = [p for p in pick if ids[p] in f_at and Ls[f_at[ids[p]]] >= 1]
        st.r_idx = np.array([f_at[ids[p]] for p in use])
        st.select_decision()
        st.select_hindsight()
        rec, reqs, sizes = {}, [], {'S': [], 'descriptive': [], 'random': [], 'S_all': []}
        for p in use:
            k = f_at[ids[p]]
            L = Ls[k]
            dj, hj = W.decision_jobs(st, k), W.hindsight_jobs(st, k)
            meta = I.metas[ids[p]]
            dr = M.random_deletions(si + 1, int(meta['superset_index']), int(meta['n_occ']))
            swr = np.flatnonzero(acts[k][1] == 2)
            sa = []
            for kk in W.KS:
                qs = M.prefix(st.S[k][0], kk)
                sa.append(('S_all_%d' % kk, 0, W.swap_key(qs, L), [int(swr[q]) for q in qs]))
            rj = [('DEL_rand_%d' % kk, 0, M.combo_key([int(o) for o in dr[kk]], ()), [0] * kk) for kk in W.KS]
            groups = {'S': W.need_keys(dj), 'descriptive': W.need_keys(hj), 'random': [j[2] for j in rj], 'S_all': W.need_keys(sa)}
            fams = {g: {} for g in groups}
            for g, js in (('S', dj), ('descriptive', hj), ('random', rj), ('S_all', sa)):
                for nm, _, key, rows in js:
                    if len(rows) >= 2:
                        fams[g].setdefault(key, set()).add(nm)
            every = sorted({key for ks in groups.values() for key in ks})
            if not every:
                continue
            fill = all_keys(*I.actions(s, ids[p]))
            full = every + [fill[j % len(fill)] for j in range(-len(every) % 128)]
            for g, ks in groups.items():
                if ks:
                    sizes[g].append(len(ks))
                    reqs.append(((p, g, ks, fams[g]), p, {s: ks}))
            reqs.append(((p, 'full', every, None), p, {s: full}))
            rec[p] = {}

        def deliver2(tag, p, res):
            _, g, ks, fm = tag
            Yx, md = C.top1_xy(res[str(s)][0][:len(ks)], res[str(s)][1][:len(ks)])
            rec[p][g] = (dict(zip(ks, zip(Yx, md))), fm)
        pool.run(iter(reqs), deliver2)
        acc = {}
        for p, r in rec.items():
            ref = r['full'][0]
            for g, (vals, fm) in r.items():
                if g == 'full':
                    continue
                for key, (Yx, md) in vals.items():
                    d = 1000.0 * float(np.linalg.norm(Yx - ref[key][0], axis=-1).mean())
                    for nm in sorted(fm[key]) + ['all_combinations' if g != 'S_all' else 'S_all']:
                        acc.setdefault(nm, ([], []))
                        acc[nm][0].append(d); acc[nm][1].append(int(md != ref[key][1]))
        for nm, (v, c) in acc.items():
            pooled.setdefault(nm, ([], []))
            pooled[nm][0].extend(v); pooled[nm][1].extend(c)
        out['seeds'][str(s)] = {'scenes': len(pick), 'scenes_with_combinations': len(rec), 'scenes_without_candidates': len(pick) - len(use),
                                'v3_layout_max_mm': float(worst.max() * 1e3), 'v3_layout_scenes_over_1mm': int((worst > 1e-3).sum()), 'picked_positions': pick,
                                'formal_request_sizes': {g: {'min': int(min(v)), 'median': float(np.median(v)), 'max': int(max(v))} for g, v in sizes.items() if v},
                                'effect': {nm: stats(*x) for nm, x in sorted(acc.items())}}
        log('seed %d effect all: %s' % (s, json.dumps(out['seeds'][str(s)]['effect'].get('all_combinations'))))
        del st, acts, X
    pool.close()
    out.update(pooled={nm: stats(*x) for nm, x in sorted(pooled.items())}, child=pool.identities, child_failures=pool.failures, finished=U.now())
    U.put_json(sys.argv[2], out)
    log('done')
    return 0


if __name__ == '__main__':
    sys.exit(main())
