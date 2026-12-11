"""OOF scene-equal metrics; seed-averaged scene bootstrap, not500 independent scenes."""
from pathlib import Path
import numpy as np
from .common import read, write, write_csv, require, digest, verify_commit, sha
from .panel import panel, require_alignment
from .gains import verified_gain


def metrics(rows, eps=1e-5):
    u = np.asarray([r['U'] for r in rows])
    j0 = np.asarray([r['J0'] for r in rows])
    g1 = np.asarray([r['G1'] for r in rows])
    swapped = np.asarray([r['swapped'] for r in rows], bool)
    return dict(N=len(rows), baseline_ADE=float(j0.mean()), selected_ADE=float((j0 - u).mean()),
                mean_U=float(u.mean()), mean_E=float(np.mean([r['E'] for r in rows])),
                relative_improvement_pct=float(100 * u.mean() / j0.mean()) if j0.mean() else None,
                beneficial_scene_pct=float(100 * (u > eps).mean()),
                neutral_scene_pct=float(100 * (np.abs(u) <= eps).mean()),
                worsened_scene_pct=float(100 * (u < -eps).mean()), swap_scene_pct=float(100 * swapped.mean()),
                beneficial_among_swaps_pct=float(100 * (u[swapped] > eps).mean()) if swapped.any() else None,
                mean_G1=float(g1.mean()), capture_pct=float(100 * u.mean() / g1.mean()) if g1.mean() > 0 else None,
                worst_U=float(u.min()), p10_U=float(np.quantile(u, .1)))


def bootstrap_scene_means(u, draws=5000, seed=20261020):
    """u:[seeds,scenes]; average seeds first, then resample scenes once per draw."""
    x = np.asarray(u).mean(0)
    rng = np.random.default_rng(seed)
    boot = np.asarray([x[rng.integers(0, len(x), len(x))].mean() for _ in range(draws)])
    return np.quantile(boot, [.025, .975]).tolist()


def evaluate(c):
    p = panel(c)
    alignment = require_alignment(c)
    same_pool = set(alignment['relevance_same_membership_scenes'])
    root = Path(c['run_root'])
    all_rows, summary, fold_table, seed_table, strata = [], {}, [], [], []
    for model in ('SF', 'WF'):
        rows = []
        for seed in c['training']['seeds']:
            for f in range(5):
                folder = root / 'training' / model / str(seed) / str(f)
                record = read(folder / 'complete.json')
                contract = digest([p['contract'], model, seed, f, record['runtime']])
                verify_commit(folder / 'complete.json', contract)
                for sid, h in record['train_gain_files'].items():
                    require(sha(root / 'gains' / model / (sid + '.npz')) == h, 'Training labels changed after decisions')
                decision = read(folder / 'decisions.json')
                require(decision['heldout_gain_read_for_selection'] is False and decision['contract'] == contract, 'Uncommitted or leaked decisions')
                for action in decision['rows']:
                    sid = action['scene_id']
                    g = verified_gain(c, model, sid)
                    d = g['D'].ravel()
                    ix = action['action_index']
                    u = 0. if ix is None else float(d[ix])
                    r = dict(model=model, seed=seed, fold=f, scene_id=sid,
                             candidate_membership_matches_other_backbone=sid in same_pool,
                             J0=float(g['J0']), selected_ADE=float(g['J0']) - u, U=u,
                             E=0. if ix is None else u - float(d.mean()),
                             G1=max(0., float(d.max())) if d.size else 0.,
                             swapped=ix is not None, action_index=ix)
                    rows.append(r)
            seed_rows = [r for r in rows if r['seed'] == seed]
            require(len(seed_rows) == len({r['scene_id'] for r in seed_rows}) == 100, 'Incomplete OOF100')
            seed_table.append(dict(model=model, seed=seed, **metrics(seed_rows)))
        all_rows.extend(rows)
        means = [r['mean_U'] for r in seed_table if r['model'] == model]
        u = np.asarray([[next(r['U'] for r in rows if r['seed'] == seed and r['scene_id'] == sid)
                         for sid in p['scene_order']] for seed in c['training']['seeds']])
        ci = bootstrap_scene_means(u, c['bootstrap']['draws'], c['bootstrap']['seed'])
        folds = []
        for f in range(5):
            fr = metrics([r for r in rows if r['fold'] == f])
            fr['unique_scenes'] = 20
            folds.append(fr)
            fold_table.append(dict(model=model, fold=f, **fr))
        result = metrics(rows)
        result.update(unique_scenes=100, seeds=c['training']['seeds'], seed_mean_U=means,
                      multi_seed_U_mean=float(np.mean(means)), multi_seed_U_std=float(np.std(means, ddof=1)),
                      conditional_scene_bootstrap_CI95_m=ci, folds=folds,
                      mean_max_scene_contribution_m=float(np.max(u.mean(0))),
                      stable_improvement=(all(x > 0 for x in means) and ci[0] > 0
                                          and sum(fr['mean_U'] > 0 for fr in folds) >= 4))
        summary[model] = result
        for name, members in (('same_membership94', same_pool), ('different_membership6', set(p['scene_order'])-same_pool)):
            subset = [r for r in rows if r['scene_id'] in members]
            strata.append(dict(model=model, stratum=name, unique_scenes=len(members), **metrics(subset)))
    require(summary['SF']['unique_scenes'] == summary['WF']['unique_scenes'] == 100, 'Cross-model panel differs')
    expected = c['sf_reproduction']['fold_U']
    baseline_seed = c['sf_reproduction']['seed']
    observed = [float(np.mean([r['U'] for r in all_rows if r['model'] == 'SF' and r['seed'] == baseline_seed and r['fold'] == f])) for f in range(5)]
    reproduction = dict(seed=baseline_seed, expected=expected, observed=observed,
                        passed=max(abs(a - b) for a, b in zip(expected, observed)) <= c['sf_reproduction']['tolerance_m'])
    write(root / 'audit/SF_baseline_reproduction.json', reproduction)
    report = dict(contract=p['contract'], models=summary, SF_historical_baseline_reproduced=reproduction['passed'],
                  main_scope='All100 scenes; independently evaluate within each native pool',
                  different_native_pool_scenes=sorted(set(p['scene_order']) - same_pool), pool_strata=strata,
                  phase1_both_stably_improved=(reproduction['passed'] and all(s['stable_improvement'] for s in summary.values())),
                  inference_limit='Exploratory observed Val100; CI conditional on fitted OOF models, not retraining uncertainty.',
                  relevance_universal_claim=False,
                  stability_rule='all seed meanU>0, >=4/5 seed-averaged folds positive, conditionalCI lower>0')
    write(root / 'tables/summary.json', report)
    write_csv(root / 'tables/per_scene.csv', all_rows)
    write_csv(root / 'tables/per_seed.csv', seed_table)
    write_csv(root / 'tables/per_fold.csv', fold_table)
    write_csv(root / 'tables/pool_strata.csv', strata)
    write_csv(root / 'tables/main.csv', [dict(model=name, K=c['K'][name], **{k: v for k, v in s.items()
                  if k not in ('folds', 'seeds', 'seed_mean_U')}) for name, s in summary.items()])
    print('Phase1 both stably improved:', report['phase1_both_stably_improved'], flush=True)
    return report
