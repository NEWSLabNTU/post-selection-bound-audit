"""Fixed estimands: scene Spearman and target gain of source Top-5% actions."""
import numpy as np

TOP_PERCENT = 5
BOOTSTRAP_REPETITIONS = 2000


def finite_flat(values):
    values = np.asarray(values, dtype=np.float64).ravel()
    if not values.size or not np.isfinite(values).all():
        raise ValueError('Expected a complete finite nonempty action domain')
    return values


def midranks(values):
    """Average ranks for exact ties, equivalent to ordinary Spearman midranks."""
    values = finite_flat(values)
    order = np.argsort(values, kind='stable')
    sorted_values = values[order]
    starts = np.r_[0, np.flatnonzero(sorted_values[1:] != sorted_values[:-1]) + 1]
    ends = np.r_[starts[1:], values.size]
    ranks = np.empty(values.size, dtype=np.float64)
    ranks[order] = np.repeat((starts + ends - 1) / 2.0 + 1.0, ends - starts)
    return ranks


def spearman(source, target):
    source, target = finite_flat(source), finite_flat(target)
    if source.shape != target.shape:
        raise ValueError('Spearman requires exactly the same action domain')
    a, b = midranks(source), midranks(target)
    a -= a.mean()
    b -= b.mean()
    den = float(np.linalg.norm(a) * np.linalg.norm(b))
    return float(np.clip(np.dot(a, b) / den, -1., 1.)) if den > 0 else None


def top_actions(source):
    """Ceil(5%*M), target-blind; ties follow canonical out rank then in rank."""
    source = finite_flat(source)
    count = max(1, (source.size * TOP_PERCENT + 99) // 100)
    order = np.argsort(-source, kind='stable')
    selected = order[:count]
    boundary = float(source[selected[-1]])
    tie_total = int((source == boundary).sum())
    tie_selected = int((source[selected] == boundary).sum())
    return selected, dict(top_count=count, actual_top_fraction=count / source.size,
        cutoff_source_gain_m=boundary, cutoff_exact_tie_total=tie_total,
        cutoff_exact_tie_selected=tie_selected, cutoff_splits_exact_tie=tie_selected < tie_total,
        top_set_is_single_action=count == 1)


def scene_metrics(source, target, source_base, target_base, selected, epsilon):
    source, target = finite_flat(source), finite_flat(target)
    if source.shape != target.shape:
        raise ValueError('Source and target action domains differ')
    chosen_target = target[selected]
    gain, random_gain = float(chosen_target.mean()), float(target.mean())
    # Preserve the preceding P1/P2 oracle's epsilon-gated no-op rule for context.
    # Top-5% remains unconditional over the full shell as separately specified.
    top1_active = float(source.max()) > epsilon
    top1 = float(target[int(np.argmax(source))]) if top1_active else 0.
    top1_random = random_gain if top1_active else 0.
    valid_base = target_base > epsilon
    return dict(spearman=spearman(source, target),
        source_baseline_ADE_m=float(source_base), target_baseline_ADE_m=float(target_base),
        top5_gain_m=gain, uniform_gain_m=random_gain, top5_excess_over_uniform_m=gain-random_gain,
        top5_mean_target_ADE_m=float(target_base-gain),
        top5_gain_over_J0=gain/target_base if valid_base else None,
        top5_excess_over_uniform_over_J0=(gain-random_gain)/target_base if valid_base else None,
        normalized_metric_valid=valid_base,
        top5_category='beneficial' if gain > epsilon else 'harmful' if gain < -epsilon else 'numerical_tie',
        top5_target_beneficial_action_fraction=float((chosen_target > epsilon).mean()),
        top1_gain_m=top1, top1_minus_uniform_m=top1-top1_random,
        top1_source_active=top1_active, top1_uniform_gain_m=top1_random,
        top1_gain_over_J0=top1/target_base if valid_base else None,
        source_gain_span_le_epsilon=float(np.ptp(source)) <= epsilon,
        target_gain_span_le_epsilon=float(np.ptp(target)) <= epsilon,
        source_constant=bool(np.all(source == source[0])),
        target_constant=bool(np.all(target == target[0])))


def cluster_mean(rows, key, groups, draws):
    """Equal-scene estimand; resample whole recordings, retaining multiplicity."""
    valid = [r for r in rows if r.get(key) is not None]
    if any(not np.isfinite(r[key]) for r in valid):
        raise ValueError('Nonfinite statistic: ' + key)
    sums = np.asarray([sum(r[key] for r in valid if r['group'] == g) for g in groups])
    counts = np.asarray([sum(r['group'] == g for r in valid) for g in groups])
    group_count = int((counts > 0).sum())
    n = len(valid)
    result = dict(mean=float(sums.sum()/n) if n else None,
        valid_scenes=n, excluded_scenes=len(rows)-n, valid_recording_groups=group_count,
        descriptive_recording_bootstrap_ci95=None, valid_bootstrap_draws=0)
    if group_count < 2:
        result['ci_reason'] = 'Fewer than two valid recording groups'
        return result
    numerators, denominators = sums[draws].sum(axis=1), counts[draws].sum(axis=1)
    ok = denominators > 0
    samples = numerators[ok] / denominators[ok]
    result['valid_bootstrap_draws'] = int(ok.sum())
    result['descriptive_recording_bootstrap_ci95'] = np.percentile(samples, [2.5, 97.5]).tolist()
    return result


MEASURES = ('spearman', 'top5_gain_m', 'top5_excess_over_uniform_m',
    'top5_gain_over_J0', 'top5_excess_over_uniform_over_J0', 'top1_gain_m',
    'top1_minus_uniform_m', 'top1_gain_over_J0')


def direction_summary(rows, groups, draws):
    return dict(scenes=len(rows), recording_groups=len({r['group'] for r in rows}),
        top5_beneficial_scenes=sum(r['top5_category'] == 'beneficial' for r in rows),
        top5_harmful_scenes=sum(r['top5_category'] == 'harmful' for r in rows),
        top5_numerical_tie_scenes=sum(r['top5_category'] == 'numerical_tie' for r in rows),
        top_set_single_action_scenes=sum(r['top_set_is_single_action'] for r in rows),
        source_constant_scenes=sum(r['source_constant'] for r in rows),
        target_constant_scenes=sum(r['target_constant'] for r in rows),
        source_gain_span_le_epsilon_scenes=sum(r['source_gain_span_le_epsilon'] for r in rows),
        target_gain_span_le_epsilon_scenes=sum(r['target_gain_span_le_epsilon'] for r in rows),
        source_boundary_tie_split_scenes=sum(r['cutoff_splits_exact_tie'] for r in rows),
        measures={k: cluster_mean(rows, k, groups, draws) for k in MEASURES})


def paired_contrast(left, right, groups, draws):
    """v2 minus direct on identical valid scenes, with shared cluster draws."""
    a, b = {r['scene_id']: r for r in left}, {r['scene_id']: r for r in right}
    if len(a) != len(left) or len(b) != len(right) or set(a) != set(b):
        raise ValueError('Paired contrast requires unique identical scene IDs')
    result = {}
    for key in ('spearman', 'top5_gain_over_J0', 'top5_excess_over_uniform_over_J0'):
        rows = []
        for sid in a:
            x, y = a[sid], b[sid]
            if x['group'] != y['group']:
                raise ValueError('Paired recording differs: ' + sid)
            delta = x[key]-y[key] if x[key] is not None and y[key] is not None else None
            rows.append(dict(scene_id=sid, group=x['group'], delta=delta))
        result[key] = cluster_mean(rows, 'delta', groups, draws)
    return result
