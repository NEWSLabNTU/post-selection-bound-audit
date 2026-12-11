"""Exact controls and orthogonal decomposition; no fitting or model imports."""
import numpy as np

from ._legacy.statistics import cluster_mean, spearman, top_actions

EPSILON = 1e-5
# This tolerance concerns floating-point reconstruction, not benefit decisions.
ALGEBRA_TOL = 1e-12
# An RMS below 1e-12 m has no numerically meaningful component direction.
CONSTANT_RMS_FLOOR = 1e-12


def matrix(values):
    x = np.asarray(values, dtype=np.float64)
    if x.ndim != 2 or not x.size or not np.isfinite(x).all():
        raise ValueError('Require a full, finite, nonempty 2D gain matrix')
    return x


def decomposition(values):
    x = matrix(values)
    mu = float(x.mean())
    row = x.mean(axis=1) - mu
    col = x.mean(axis=0) - mu
    residual = x - mu - row[:, None] - col[None, :]
    if x.shape[1] == 1:
        # These are structural zero components, not empirical evidence.
        col[:] = 0.
        residual[:] = 0.
    centered = x - mu
    energies = np.array([np.mean(row ** 2), np.mean(col ** 2),
                         np.mean(residual ** 2)], dtype=np.float64)
    total = float(np.mean(centered ** 2))
    error = float(np.max(np.abs(x - (mu + row[:, None] + col[None, :] + residual))))
    energy_error = abs(float(energies.sum()) - total)
    if error > ALGEBRA_TOL or energy_error > ALGEBRA_TOL * max(1., total):
        raise ValueError('Orthogonal matrix decomposition did not reconstruct')
    constant = total <= CONSTANT_RMS_FLOOR ** 2
    fractions = [None] * 3 if constant else (energies / total).tolist()
    return dict(mu=mu, row=row, col=col, residual=residual, energy=energies,
                centered=centered, total_energy=total, fractions=fractions,
                reconstruction_error=error, energy_error=energy_error,
                effectively_constant=constant, one_outside=x.shape[1] == 1)


def pearson(x, y):
    x, y = np.asarray(x, dtype=np.float64).ravel(), np.asarray(y, dtype=np.float64).ravel()
    if x.shape != y.shape or not x.size or not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError('Pearson requires matching finite nonempty domains')
    x, y = x - x.mean(), y - y.mean()
    if np.sqrt(np.mean(x*x)) <= CONSTANT_RMS_FLOOR or np.sqrt(np.mean(y*y)) <= CONSTANT_RMS_FLOOR:
        return None
    return float(np.clip(np.dot(x, y) / (np.linalg.norm(x)*np.linalg.norm(y)), -1., 1.))


def association(x, y):
    # Exclude structurally or numerically constant components from rank statistics.
    if pearson(x, y) is None:
        return None
    return spearman(x, y)


def conditional_metrics(source, target, base, selected):
    source, target = matrix(source), matrix(target)
    if source.shape != target.shape:
        raise ValueError('Source and target must share canonical token axes')
    selected = np.asarray(selected, dtype=np.int64)
    if selected.ndim != 1 or not selected.size or len(set(selected.tolist())) != selected.size:
        raise ValueError('Invalid Top-5% action indices')
    if np.any(selected < 0) or np.any(selected >= source.size):
        raise ValueError('Top-5% action outside full shell')
    outgoing, incoming = np.unravel_index(selected, target.shape)
    d = decomposition(target)
    chosen = target[outgoing, incoming]
    U, R = float(chosen.mean()), d['mu']
    # Includes the original action, as exact uniform expectation over legal domain.
    fixed_out = float(target.mean(axis=1)[outgoing].mean())
    fixed_in = float(target.mean(axis=0)[incoming].mean())
    out_lift = float(d['row'][outgoing].mean())
    in_lift = float(d['col'][incoming].mean())
    pair_lift = float(d['residual'][outgoing, incoming].mean())
    E = U-R
    err = abs(E-out_lift-in_lift-pair_lift)
    if err > ALGEBRA_TOL:
        raise ValueError('Selected-set lifts do not reconstruct E')
    valid = base > EPSILON
    values = dict(U_m=U, R_m=R, E_m=E, R_fixed_out_m=fixed_out,
        R_fixed_in_m=fixed_in, E_fixed_out_m=U-fixed_out, E_fixed_in_m=U-fixed_in,
        outgoing_lift_m=out_lift, incoming_lift_m=in_lift, pairing_lift_m=pair_lift)
    values.update({k[:-2]+'_over_J0': v/base if valid else None for k,v in list(values.items())})
    return dict(**values, target_baseline_ADE_m=float(base), target_ADE_after_top5_m=base-U,
        category='beneficial' if U>EPSILON else 'harmful' if U < -EPSILON else 'numerical_tie',
        E_identity_error_m=err, fixed_out_identity_error_m=abs((U-fixed_out)-(in_lift+pair_lift)),
        fixed_in_identity_error_m=abs((U-fixed_in)-(out_lift+pair_lift)),
        top5_target_beneficial_action_fraction=float((chosen>EPSILON).mean()),
        fixed_out_domain_size=int(target.shape[1]), fixed_in_domain_size=int(target.shape[0]),
        one_outside=d['one_outside'], normalized_metric_valid=valid)


def component_metrics(values, base):
    d = decomposition(values)
    result = dict(uniform_gain_m=d['mu'], baseline_ADE_m=float(base),
        total_centered_energy_m2=d['total_energy'], total_RMS_m=float(np.sqrt(d['total_energy'])),
        one_outside=d['one_outside'], effectively_constant=d['effectively_constant'],
        gain_span_le_epsilon=bool(np.ptp(values)<=EPSILON),
        reconstruction_error_m=d['reconstruction_error'], energy_reconstruction_error_m2=d['energy_error'])
    for j,name in enumerate(('outgoing', 'incoming', 'pairing')):
        result[name+'_energy_m2'] = float(d['energy'][j])
        result[name+'_RMS_m'] = float(np.sqrt(d['energy'][j]))
        result[name+'_variance_fraction'] = d['fractions'][j]
        # This is an interpretive flag only, never an exclusion rule.
        result[name+'_RMS_le_epsilon'] = bool(np.sqrt(d['energy'][j])<=EPSILON)
    return result


def cross_component_metrics(source, target):
    a, b = decomposition(source), decomposition(target)
    if matrix(source).shape != matrix(target).shape:
        raise ValueError('Component correlations require matching token axes')
    # Pearson numerator, unlike Spearman, has an orthogonal decomposition.
    denom = np.sqrt(a['total_energy'] * b['total_energy'])
    valid = not (a['effectively_constant'] or b['effectively_constant'])
    contribution = []
    result = dict(full_spearman=spearman(source,target), full_pearson=pearson(source,target),
                  one_outside=a['one_outside'])
    for name,component in (('outgoing','row'),('incoming','col'),('pairing','residual')):
        x,y = a[component],b[component]
        covariance = float(np.mean(x*y))
        result[name+'_spearman'] = association(x,y)
        result[name+'_pearson'] = pearson(x,y)
        result[name+'_cross_covariance_m2'] = covariance
        value = covariance/denom if valid else None
        result[name+'_pearson_contribution'] = value
        contribution.append(value)
    err = abs(sum(contribution)-result['full_pearson']) if valid else None
    if err is not None and err>ALGEBRA_TOL:
        raise ValueError('Pearson components did not reconstruct full Pearson')
    result['pearson_reconstruction_error'] = err
    return result


def summarize_rows(rows, keys, groups, draws):
    return {k: cluster_mean(rows,k,groups,draws) for k in keys}


def paired_rows(left, right, keys):
    a,b={r['scene_id']:r for r in left},{r['scene_id']:r for r in right}
    if len(a)!=len(left) or len(b)!=len(right) or set(a)!=set(b):
        raise ValueError('Paired targets require identical unique scenes')
    rows=[]
    for sid,x in a.items():
        y=b[sid]
        if x['group']!=y['group']:
            raise ValueError('Paired targets have different recording IDs')
        r=dict(scene_id=sid,group=x['group'])
        for k in keys:
            r[k]=x[k]-y[k] if x[k] is not None and y[k] is not None else None
        rows.append(r)
    return rows
