"""Independent recomputation on the stand-in (synthetic labels): S_k per scene, not through wmo_core.

Residuals and r-hat come from the registered core itself (cl298_core.score_ext with its _debug references, full tuning),
the greedy is a plain loop over all allowed swaps, the gain is written out, the forwards come from a CPU child.
Compares with SCENE_TOTALS_MAIN.csv of the rehearsal's full run on every STRIDE-th replaceable scene.
usage: recompute.py CONFIG_STANDIN FULL_ROOT OUT.json SEED STRIDE
"""
import csv
import json
import os
import sys
import tempfile

import numpy as np

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CODE)
import wmo_common as U  # noqa: E402
from wmo_pool import ForwardPool  # noqa: E402


def mean_norm(v):
    return 1000.0 * float(np.sqrt((np.asarray(v) ** 2).sum(-1)).mean())


def main():
    cfg = json.load(open(sys.argv[1], encoding='utf-8'))
    root, out, seed, stride = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    import cl240_core as C
    import cl243_core as P
    import cl259_core as K9
    import cl298_core as X8
    import stand_in as SI
    from cl162 import core as PC
    from womdr import inputs as IN
    import wmo_core as W                                           # only f0_matrix (the registered table assembly)
    log = lambda m: print(U.now(), m, flush=True)  # noqa: E731
    I = U.Inputs(cfg, log)
    final = json.load(open(U.bound(cfg['products']['final_ids']), encoding='utf-8'))['ids']
    n = len(final)
    with np.load(U.bound(cfg['standin_truth']), allow_pickle=False) as z:
        at = {str(w): i for i, w in enumerate(z['ids'])}
        gt = np.asarray(z['gt'], np.float64)
    y = np.stack([gt[at[w]] for w in final])
    fold = np.array([I.mapping['fold'][w] for w in final])
    L = [int(I.metas[w]['L_w']) for w in final]
    hist = {r['scenario_id']: r for r in IN.load_table_csv(cfg['history'], 'h')}
    s0f = {r['scenario_id']: r for r in IN.load_table_csv(cfg['s0_features'][str(seed)], 's')}
    dev, X = W.f0_matrix(final, fold, hist, s0f, L, [I.cache.indices[I.cache.pos[w]] for w in final])
    Y0, acts = np.empty((n, 30, 2)), {}
    for i, w in enumerate(final):
        arrays, kind = I.actions(seed, w)
        Y, kk = C.top1_xy(arrays['traj'], arrays['probs'])
        Y0[i] = Y[0]
        if L[i]:
            acts[i] = {'Y': Y, 'kind': kind, 'M6': np.asarray(arrays['traj'][0]).astype(np.float64), 'k0': int(kk[0]), 'row_offset': 0}
    donor = K9.first_donor(P.stratum_p3(dev.v0), dev.day, dev.v0, list(dev.window_id), dev.repl)
    dbg = {}
    log('registered core starts')
    res = X8.score_ext(dev, X, Y0, Y0 - y, acts, donor, PC, SI.scenario_agg, lambda a: ~np.isin(fold, [a]), strict_tables=True, workers=1, _debug=dbg,
                       log=lambda m: log(m))
    log('registered core done')
    ch = {int(x['outer_fold']): x['chosen'] for x in res.per_fold['S|F0']}
    stored = {int(x['outer_fold']): x['chosen'] for x in json.load(open(cfg['products']['seeds'][str(seed)]['aggregates'][0]))['arms']['per_fold']['S|F0']}
    same_choice = all(float(stored[a][k]) == float(ch[a][k]) for a in ch for k in ('alpha', 'lam', 'tau'))
    rows = {r['scenario_id']: r for r in csv.DictReader(open(os.path.join(root, 'SCENE_TOTALS_MAIN.csv'), encoding='utf-8'))}
    sample = [int(k) for k in np.flatnonzero(dev.repl)[::stride]]
    todo, sums = [], {}
    for k in sample:
        a = int(fold[k]); c = ch[a]
        Y, kind = acts[k]['Y'], acts[k]['kind']
        sw = np.flatnonzero(kind == 2)
        prior = float(c['lam']) * dbg['BASEB'][c['alpha']][a][k]
        base, picks, cur, g_cur, gains = mean_norm(prior), [], np.zeros((30, 2)), None, []
        for step in range(5):
            best = None
            for q in range(len(sw)):
                o, i = q // L[k] + 1, q % L[k]
                if any(o == p // L[k] + 1 or i == p % L[k] for p in picks):
                    continue
                g = base - mean_norm(prior + cur + (Y[sw[q]] - Y[0]))
                if best is None or g > best[0] + 1e-12:
                    best = (g, q)
            if best is None or (step and not best[0] > g_cur):
                break
            g_cur = best[0]; picks.append(best[1]); cur = cur + (Y[sw[best[1]]] - Y[0]); gains.append(g_cur)
        for kk in (2, 3, 5):
            g = gains[min(kk, len(gains)) - 1]
            sums[(k, kk)] = None
            if g > float(c['tau']):
                todo.append((k, kk, sorted((p // L[k] + 1, p % L[k]) for p in picks[:kk])))
    tmp = tempfile.mkdtemp(dir=os.environ['TMPDIR'])
    pool = ForwardPool(U.child_configs(dict(cfg, gpu=None), tmp, 'standin'), os.path.join(tmp, 'err'))
    got = {}
    pool.run((((k, kk), I.cache.pos[final[k]], {seed: [((), tuple(sw_))]}) for k, kk, sw_ in todo), lambda tag, pos, r: got.__setitem__(tag, r[str(seed)]))
    pool.close()
    diffs = []
    for k in sample:
        for kk in (2, 3, 5):
            r = dbg['Rout'][k]
            tot = float(res.baseline[k])
            if (k, kk) in got:
                traj, probs = got[(k, kk)]
                delta = traj[0, int(np.argmax(probs[0])), :, :2].astype(np.float64) - Y0[k]
                tot += mean_norm(r) - mean_norm(r + delta)
            diffs.append(abs(tot - float(rows[final[k]]['S_%d_total_mm_%d' % (kk, seed)])))
    d = np.array(diffs)
    doc = {'seed': seed, 'scenes': len(sample), 'values': len(d), 'acted': len(todo), 'stored_choices_equal_full_tuning': same_choice, 'max_abs_diff_mm': float(d.max()),
           'over_0.5_mm': int((d > 0.5).sum()), 'tolerance': 'forward tolerance 1e-3 m; recomputation uses CPU forwards', 'pass': bool(same_choice and d.max() <= 1.0)}
    U.put_json(out, doc)
    print(json.dumps(doc), flush=True)
    return 0 if doc['pass'] else 1


if __name__ == '__main__':
    sys.exit(main())
