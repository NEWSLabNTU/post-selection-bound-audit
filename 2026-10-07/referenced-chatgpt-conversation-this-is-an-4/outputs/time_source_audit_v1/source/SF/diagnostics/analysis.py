"""Post-search structural and convergent analysis. No feature enters search."""
from pathlib import Path
import numpy as np

from .common import load_pool, read_json, write_csv, write_json, sha256


def column_permutation(blocks, repetitions=999, seed=42):
    """Scene-centered feature/gain covariance, permuting WHOLE feature rows.

    A feature row represents one outside-agent column of D. Statistics use its
    mean conditional gain; all K responses stay attached to that column.
    This is an unconditional structural test, NOT a conditional-rank test.
    """
    if repetitions < 1:
        raise ValueError('Permutation repetitions must be positive')
    usable = []
    for gains, features in blocks:
        keep = np.isfinite(features).all(axis=1)
        x, y = features[keep], gains[:, keep].mean(axis=0)
        if len(y) < 2:
            continue
        usable.append((x-x.mean(axis=0), y-y.mean()))
    if not usable:
        return dict(status='insufficient_complete_columns')
    scale = np.sqrt(sum((x*x).sum(axis=0) for x, y in usable) *
                    sum((y*y).sum() for x, y in usable))
    def statistic(parts):
        numerator = sum(x.T @ y for x, y in parts)
        return np.divide(numerator, scale, out=np.full_like(numerator, np.nan), where=scale > 0)
    observed = statistic(usable)
    rng = np.random.default_rng(seed)
    null = np.array([statistic([(x[rng.permutation(len(x))], y) for x, y in usable])
                     for _ in range(repetitions)])
    p = (1+(np.abs(null) >= np.abs(observed)).sum(axis=0))/(repetitions+1)
    p[~np.isfinite(observed)] = np.nan
    # Familywise max-stat adjustment across these feature statistics.
    valid = np.isfinite(observed)
    adjusted = np.full_like(observed, np.nan)
    if valid.any():
        maximum = np.max(np.abs(null[:, valid]), axis=1)
        adjusted[valid] = (1+(maximum[:, None] >= np.abs(observed[valid])).sum(axis=0))/(repetitions+1)
    return dict(status='ok', observed=observed, p_two_sided=p,
                p_max_stat=adjusted, repetitions=repetitions,
                scenes=len(usable), complete_columns=sum(len(y) for x, y in usable))


def fixed_effect_regression(blocks, feature_indices):
    """Within scene x out-agent OLS, nonlinear log-rank terms, scene-cluster SE.

    Each block is (D[K,m], rank[m], physical[m,p]); listwise deletion is only
    for analysis, never pool construction. Rank deficiency fails explicitly.
    """
    xs, ys = [], []
    for gains, rank, features in blocks:
        features = features[:, feature_indices]
        keep = np.isfinite(features).all(axis=1)
        if keep.sum() < 2:
            continue
        r = np.log1p(rank[keep])
        design = np.column_stack([r, r*r, features[keep]])
        design -= design.mean(axis=0)
        response = gains[:, keep]
        response = response - response.mean(axis=1, keepdims=True)
        xs.append(np.tile(design, (len(gains), 1)))
        ys.append(response.reshape(-1))
    if not xs:
        return dict(status='insufficient_complete_columns')
    x, y = np.concatenate(xs), np.concatenate(ys)
    scale = np.sqrt((x*x).sum(axis=0))
    if np.any(scale == 0):
        return dict(status='rank_deficient', scenes=len(xs))
    scaled = x/scale
    if np.linalg.matrix_rank(scaled) < scaled.shape[1]:
        return dict(status='rank_deficient', scenes=len(xs))
    beta = np.linalg.lstsq(scaled, y, rcond=None)[0]/scale
    bread = np.linalg.inv(scaled.T@scaled)/scale[:, None]/scale[None, :]
    meat = np.zeros((x.shape[1], x.shape[1]))
    for xx, yy in zip(xs, ys):
        score = xx.T@(yy-xx@beta)
        meat += np.outer(score, score)
    covariance = bread@meat@bread
    if len(xs) > 1:
        covariance *= len(xs)/(len(xs)-1)
        se = np.sqrt(np.maximum(0, covariance.diagonal()))
    else:
        se = np.full_like(beta, np.nan)
    return dict(status='ok', beta=beta, scene_cluster_se=se,
                scenes=len(xs), swaps=len(y), condition_number=float(np.linalg.cond(scaled)),
                note='Scene-cluster asymptotic SE; no independent-swap p-values. Few scenes are unreliable.')


def skill_summary(rows):
    output = []
    for method in sorted(set(row['method'] for row in rows)):
        group = [row for row in rows if row['method'] == method]
        for prefix, pkey, gkey in [('raw', 'z_pred', 'z_gt'), ('norm', 'z_pred_norm', 'z_gt_norm')]:
            available = [row for row in group if pkey in row]
            if not available:
                continue
            pred = np.array([row[pkey] for row in available])
            gt = np.array([row[gkey] for row in available])
            for skill in range(pred.shape[1]):
                error = pred[:, skill]-gt[:, skill]
                corr = None
                if len(pred) > 1 and np.std(pred[:, skill]) > 0 and np.std(gt[:, skill]) > 0:
                    corr = float(np.corrcoef(pred[:, skill], gt[:, skill])[0, 1])
                output.append(dict(method=method, scale=prefix, skill=skill, scenes=len(pred),
                                   MAE=float(np.abs(error).mean()), RMSE=float(np.sqrt((error**2).mean())),
                                   Corr=corr))
    return output


def summarize(results, pools, output, physics=None, legacy=None, tiers=None, permutations=999, seed=42):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    legacy_rows = read_json(legacy) if legacy else []
    legacy_index = {}
    for row in legacy_rows:
        # Repository's legacy output is iteration=0 only and omits that field.
        key = f"{row['scenario_token']}__{row.get('iteration', 0)}"
        if key in legacy_index:
            raise ValueError('Duplicate legacy scene+iteration')
        legacy_index[key] = row
    tier_index = read_json(tiers) if tiers else {}
    scenes, outside_rows, swap_rows, search_rows, random_rows, skills, ordering = [], [], [], [], [], [], []
    regression_blocks, permutation_blocks = [], []
    missing_physics = 0
    for file in sorted(Path(results).glob('*/result.json')):
        result = read_json(file)
        scene_id = result['scene_id']
        arrays, meta = load_pool(Path(pools)/(scene_id+'.npz'))
        if result['pool_sha256'] != meta['npz_sha256']:
            raise ValueError('Results and pool hashes differ')
        if sha256(file.parent/'gains.npz') != result['gains_sha256']:
            raise ValueError('Gain matrix hash mismatch')
        with np.load(file.parent/'gains.npz', allow_pickle=False) as z:
            gains = z['D']
        if gains.shape != (min(meta['K'], meta['N']), max(0, meta['N']-meta['K'])):
            raise ValueError('Gain matrix shape mismatch')
        n = meta['N']
        bucket = '<20' if n < 20 else '20-40' if n < 40 else '40-60' if n < 60 else '60+'
        old = legacy_index.get(scene_id, {})
        tier = tier_index.get(scene_id, 'unavailable')
        if tier not in ('Excellent', 'Good', 'Medium', 'Poor', 'Range', 'unavailable'):
            raise ValueError('Unrecognized external performance tier')
        scene = dict(scene_id=scene_id, N=n, K=meta['K'], status=result['status'],
                     J0=result['baseline']['J'], pool_bucket=bucket, performance_tier=tier,
                     legacy_matched=bool(old), **result.get('stats', {}))
        for key in ('M', 'M_oracle', 'critical_miss_rate', 'critical_coverage_rate', 'total_critical', 'spearman_rho'):
            scene['legacy_'+key] = old.get(key)
        scenes.append(scene)
        for row in result.get('search', []):
            search_rows.append(dict(scene_id=scene_id, **row))
            scene[f"G{row['r']}_{row['cutoff']}"] = row['G']
        random_rows.extend(dict(scene_id=scene_id, **row) for row in result.get('random', []))
        ordering.extend(dict(scene_id=scene_id, **row) for row in result.get('ordering', []))
        skills.extend(dict(scene_id=scene_id, **row) for row in result['selected_metrics'])
        sidecar = Path(physics)/(scene_id+'.json') if physics else None
        phys = read_json(sidecar)['agent_features'] if sidecar and sidecar.exists() else {}
        features = []
        for col, conditional in enumerate(result.get('outside', [])):
            i = meta['K']+col
            token = meta['agent_tokens'][i]
            entry = phys.get(token, {})
            # Legacy fallback only after the search, joined by actual token.
            if not entry:
                entry = old.get('agent_details', {}).get(token, {})
            future = entry.get('d_future_min')
            velocity = entry.get('future_avg_speed')
            hist = float(np.sqrt(arrays['dist2'][i]))
            delta = hist-future if future is not None else None
            values = [hist, future, delta, velocity]
            features.append([np.nan if value is None else value for value in values])
            missing_physics += future is None or velocity is None
            agent = dict(scene_id=scene_id, in_token=token, in_rank=i+1, d_hist=hist,
                         d_future_min=future, delta_d=delta, future_avg_speed=velocity,
                         **conditional)
            outside_rows.append(agent)
            for o in range(gains.shape[0]):
                swap_rows.append(dict(scene_id=scene_id, in_token=token, in_rank=i+1,
                                      out_token=meta['agent_tokens'][o], out_rank=o+1,
                                      D=float(gains[o, col]), d_hist=hist,
                                      d_future_min=future, delta_d=delta, future_avg_speed=velocity))
        if features:
            f = np.array(features, dtype=float)
            for feature_index, name in enumerate(('d_hist', 'd_future_min', 'delta_d', 'future_avg_speed')):
                finite = f[np.isfinite(f[:, feature_index]), feature_index]
                scene['outside_mean_'+name] = float(finite.mean()) if len(finite) else None
            regression_blocks.append((gains, np.arange(meta['K']+1, n+1), f))
            permutation_blocks.append((gains, f))
    if not scenes:
        raise ValueError('No completed result.json files')
    # Different runs/checkpoints cannot be silently pooled.
    fingerprints = {read_json(f)['run_signature'] for f in Path(results).glob('*/result.json')}
    if len(fingerprints) != 1:
        raise ValueError('Mixed run signatures; summarize each experiment separately')
    for name, rows in [('scenes', scenes), ('outside_agents', outside_rows), ('swaps', swap_rows),
                       ('cutoff_search', search_rows), ('matched_random', random_rows),
                       ('ordering', ordering), ('skill_metrics', skill_summary(skills)),
                       ('selected_trajectory_metrics', [{k:v for k,v in row.items() if not k.startswith('z_')} for row in skills])]:
        write_csv(output/(name+'.csv'), rows)
    grouped = []
    for dimension in ('pool_bucket', 'performance_tier'):
        for label in sorted(set(row[dimension] for row in scenes)):
            group = [row for row in scenes if row[dimension] == label and row['status'] == 'complete']
            numeric_keys = sorted({key for row in group for key in row if key.startswith(('G', 'P_beneficial'))})
            for key in numeric_keys:
                values = [row[key] for row in group if row.get(key) is not None]
                if values:
                    grouped.append(dict(dimension=dimension, group=label, metric=key,
                                        scenes=len(values), mean=float(np.mean(values)), median=float(np.median(values))))
    write_csv(output/'convergent_groups.csv', grouped)
    associations = []
    feature_keys = ['legacy_critical_miss_rate', 'legacy_critical_coverage_rate',
                    'legacy_total_critical', 'outside_mean_delta_d', 'outside_mean_d_future_min']
    for key in feature_keys:
        pairs = np.array([[row['G1'], row[key]] for row in scenes
                          if row.get('G1') is not None and row.get(key) is not None], dtype=float)
        corr = None
        if len(pairs) > 1 and np.isfinite(pairs).all() and (pairs.std(axis=0) > 0).all():
            corr = float(np.corrcoef(pairs.T)[0, 1])
        associations.append(dict(outcome='G1', feature=key, scenes=len(pairs),
                                 descriptive_pearson=corr))
    write_csv(output/'convergent_associations.csv', associations)
    baseline_index = {row['scene_id']: row for row in skills if row['method'] == 'baseline'}
    trajectory_summary = []
    for method in sorted(set(row['method'] for row in skills)):
        rows = [row for row in skills if row['method'] == method]
        for key in ('minADE', 'minFDE', 'miss'):
            trajectory_summary.append(dict(method=method, metric=key, scenes=len(rows),
                mean=float(np.mean([row[key] for row in rows])),
                paired_baseline_mean=float(np.mean([baseline_index[row['scene_id']][key] for row in rows])),
                paired_improvement=float(np.mean([baseline_index[row['scene_id']][key]-row[key] for row in rows]))))
    write_csv(output/'trajectory_summary.csv', trajectory_summary)
    write_json(output/'structural_analysis.json', dict(
        feature_order=['d_hist', 'd_future_min', 'delta_d', 'future_avg_speed'],
        missing_physics_columns=missing_physics,
        permutation=column_permutation(permutation_blocks, permutations, seed),
        regression_delta=dict(columns=['log_rank', 'log_rank_squared', 'delta_d', 'future_avg_speed'],
                              **fixed_effect_regression(regression_blocks, [2, 3])),
        regression_future=dict(columns=['log_rank', 'log_rank_squared', 'd_future_min', 'future_avg_speed'],
                               **fixed_effect_regression(regression_blocks, [1, 3]))))
