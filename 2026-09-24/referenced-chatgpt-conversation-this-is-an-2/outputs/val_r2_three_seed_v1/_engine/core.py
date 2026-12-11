"""Oracle and transfer statistics on the shared full r=1 action domain."""
import numpy as np


def action(D, epsilon=1e-5):
    D = np.asarray(D, dtype=float)
    if D.ndim != 2 or not D.size or not np.isfinite(D).all():
        raise ValueError('Oracle requires a complete finite nonempty 1-swap matrix')
    best = float(D.max())
    raw_headroom = max(0., best)
    if best <= epsilon:
        return None, raw_headroom
    # Canonical out rank first, then canonical in rank; exact ties deterministic.
    return tuple(int(i) for i in np.unravel_index(int(D.argmax()), D.shape)), raw_headroom


def transfer_row(source, target, A, B, base_a, base_b, entry, metadata, epsilon=1e-5):
    chosen, ga = action(A, epsilon)
    target_choice, gb = action(B, epsilon)
    active = chosen is not None
    value = float(B[chosen]) if active else 0.
    random = float(B.mean()) if active else 0.
    conditional_out = float(B[chosen[0], :].mean()) if active else 0.
    conditional_in = float(B[:, chosen[1]].mean()) if active else 0.
    if value > gb + epsilon:
        raise ValueError('Transferred action exceeds target full-domain oracle')
    # Do not clamp harmful transfer or inflate a near-zero denominator.
    retention = value / gb if gb > epsilon else None
    if active:
        o, c = chosen
        out_token = metadata['agent_tokens'][o]
        in_token = metadata['agent_tokens'][metadata['K'] + c]
    else:
        o = c = None
        out_token = in_token = None
    category = 'beneficial' if value > epsilon else 'harmful' if value < -epsilon else 'numerical_tie'
    return dict(scene_id=entry['scene_id'], group=entry['group'], source=source, target=target,
                N=entry['N'], K=entry['K'], swaps=int(B.size), source_active=active,
                source_baseline_ADE=float(base_a), target_baseline_ADE=float(base_b),
                source_G1=ga, target_G1=gb, transferred_ADE=float(base_b - value),
                T=value, category=category, T_over_J0=value / base_b if base_b > epsilon else None,
                retention=retention, target_headroom_usable=gb > epsilon,
                uniform_swap_expected_T=random, T_minus_uniform=value-random,
                fixed_out_random_in_expected_T=conditional_out,
                fixed_in_random_out_expected_T=conditional_in,
                T_minus_fixed_out_random_in=value-conditional_out,
                T_minus_fixed_in_random_out=value-conditional_in,
                source_out_token=out_token, source_in_token=in_token,
                source_out_rank=(o+1) if active else None,
                source_in_rank=(metadata['K']+c+1) if active else None,
                exact_action_agreement=chosen == target_choice)


def aggregate(rows):
    if not rows:
        return dict(n=0)
    t = np.array([r['T'] for r in rows], dtype=float)
    g = np.array([r['target_G1'] for r in rows], dtype=float)
    b = np.array([r['target_baseline_ADE'] for r in rows], dtype=float)
    excess = np.array([r['T_minus_uniform'] for r in rows])
    def maybe_mean(name):
        xs = [r[name] for r in rows if r[name] is not None]
        return float(np.mean(xs)) if xs else None
    usable_denominator = any(r['target_headroom_usable'] for r in rows)
    rs = [r['retention'] for r in rows if r['retention'] is not None]
    return dict(n=len(rows), recording_groups=len({r['group'] for r in rows}),
                source_active=sum(r['source_active'] for r in rows),
                mean_T=float(t.mean()), mean_target_ADE=float(b.mean()),
                mean_transferred_ADE=float((b-t).mean()),
                relative_reduction_of_mean_ADE=float(t.sum()/b.sum()) if b.sum() > 0 else None,
                mean_scene_relative_T=maybe_mean('T_over_J0'),
                beneficial=sum(r['category']=='beneficial' for r in rows),
                harmful=sum(r['category']=='harmful' for r in rows),
                numerical_tie=sum(r['category']=='numerical_tie' for r in rows),
                beneficial_rate=sum(r['category']=='beneficial' for r in rows)/len(rows),
                mean_T_minus_uniform=float(excess.mean()),
                mean_T_minus_fixed_out_random_in=maybe_mean('T_minus_fixed_out_random_in'),
                mean_T_minus_fixed_in_random_out=maybe_mean('T_minus_fixed_in_random_out'),
                aggregate_retention=float(t.sum()/g.sum()) if usable_denominator else None,
                target_headroom_sum=float(g.sum()),
                target_near_zero_headroom=sum(not r['target_headroom_usable'] for r in rows),
                median_scene_retention=float(np.median(rs)) if rs else None,
                exact_action_agreement=sum(r['exact_action_agreement'] for r in rows)/len(rows))


def cluster_summary(rows, cluster_draws, groups):
    """Whole-recording paired bootstrap; same cluster draws for all directions."""
    answer = dict(all=aggregate(rows), source_active=aggregate([r for r in rows if r['source_active']]))
    by_group = {g: [r for r in rows if r['group']==g] for g in groups}
    if len(groups) < 2:
        answer['descriptive_ci95'] = None
        answer['ci_reason'] = 'Fewer than two recording groups'
        return answer
    samples = [aggregate([r for index in indices for r in by_group[groups[index]]])
               for indices in cluster_draws]
    measures = ('mean_T', 'mean_T_minus_uniform', 'aggregate_retention', 'beneficial_rate',
                'relative_reduction_of_mean_ADE', 'mean_T_minus_fixed_out_random_in',
                'mean_T_minus_fixed_in_random_out')
    answer['descriptive_ci95'] = {}
    answer['valid_bootstrap_draws'] = {}
    for name in measures:
        values = [x[name] for x in samples if x.get(name) is not None]
        answer['descriptive_ci95'][name] = np.percentile(values, [2.5,97.5]).tolist() if values else None
        answer['valid_bootstrap_draws'][name] = len(values)
    return answer
