"""Apply CL439 §6.3–6.6 to ordered, already-qualified label-free rows."""

from collections import defaultdict
from dataclasses import dataclass

import numpy as np

from handoff import HandoffError, digest, validate_binding_values


@dataclass(frozen=True)
class Batch:
    keys: tuple
    recording: tuple
    day: tuple
    city: tuple
    vehicle: tuple
    date: tuple
    speed: np.ndarray
    excess: np.ndarray


def ridge(arrays, arm, features):
    normalized = (features - arrays[f'{arm}.mu']) / arrays[f'{arm}.safe_sd']
    normalized[:, arrays[f'{arm}.keep'] == 0] = 0.0
    return (arrays[f'{arm}.ybar'] + normalized @ arrays[f'{arm}.beta']).reshape(-1, 30, 2)


def cmed(arrays, speed):
    if not np.isfinite(speed).all():
        raise HandoffError('unavailable speed for required calibration')
    p10 = np.searchsorted(arrays['cmed.p10_cuts'], speed, side='right')
    p3 = np.searchsorted(arrays['cmed.p3_cuts'], speed, side='right')
    fallback = arrays['cmed.p10_occupied'][p10] == 0
    if np.any(fallback & (arrays['cmed.p3_occupied'][p3] == 0)):
        raise HandoffError('both calibration layers are empty')
    correction = arrays['cmed.p10_median'][p10].copy()
    correction[fallback] = arrays['cmed.p3_median'][p3[fallback]]
    if not np.isfinite(correction).all():
        raise HandoffError('unavailable calibration')
    return correction, p10, p3, fallback


def donor_map(first_donor, batch, p3, rhat):
    replaceable = batch.excess > 0
    speed_ok = np.isfinite(batch.speed)
    eligible = replaceable & speed_ok & np.isfinite(rhat).all(axis=(1, 2))
    day_names = list(dict.fromkeys(zip(batch.city, batch.day)))
    day_order = {key: i for i, key in enumerate(day_names)}
    day = [day_order[key] for key in zip(batch.city, batch.day)]
    args = (p3, day, batch.speed, batch.keys)
    # Every eligible donor already belongs to its own requested mask.
    mapping = first_donor(*args, eligible)
    for recipient in np.flatnonzero(replaceable & speed_ok & ~eligible):
        admissible = eligible.copy()
        admissible[recipient] = True
        mapping[recipient] = first_donor(*args, admissible)[recipient]
    _, usage = np.unique(mapping[mapping >= 0], return_counts=True)
    counts = {'unassigned': int(np.sum(replaceable & (mapping < 0))),
              'invalid_speed_unassigned': int(np.sum(replaceable & ~speed_ok)),
              'distinct_donors': len(usage), 'max_reuse': int(usage.max(initial=0))}
    return mapping, digest(mapping.astype('<i8', copy=False).tobytes()), counts


def matching(batch, scores, ungated, acted):
    pool = np.flatnonzero(ungated & np.isfinite(scores))
    order = sorted(pool, key=lambda i: (-float(scores[i]), batch.keys[i].encode('utf-8')))
    by_recording = defaultdict(list)
    for i in order:
        by_recording[batch.recording[i]].append(i)
    quotas = dict.fromkeys(batch.recording, 0)
    for i in np.flatnonzero(acted):
        quotas[batch.recording[i]] += 1

    def choose(indices, requested):
        available = len(indices)
        deficit = max(0, requested - available)
        return {'requested': requested, 'available': available, 'shortfall': deficit,
                'selected': None if deficit else np.asarray(indices[:requested], dtype=np.int64)}

    within = {rec: choose(by_recording[rec], n) for rec, n in quotas.items()}
    return {'pool': pool, 'system': choose(order, sum(quotas.values())), 'recordings': within,
            'recording_match_available': all(record['selected'] is not None for record in within.values())}


def quintiles(scores, excess):
    replaceable = excess > 0
    support = replaceable & np.isfinite(scores)
    q = np.full(len(scores), -1, dtype=np.int8)
    counts = np.zeros((5, 3), dtype=np.int64)
    band = np.where(replaceable, np.searchsorted([19, 44], excess, side='left'), -1)
    cuts = np.quantile(scores[support], [.2, .4, .6, .8], method='linear') if support.any() else None
    if cuts is not None:
        q[support] = np.searchsorted(cuts, scores[support], side='left') + 1
        np.add.at(counts, (q[support] - 1, band[support]), 1)
    return {'cuts': cuts, 'quintile': q, 'L_band': band, 'counts': counts,
            'unavailable': int(np.sum(replaceable & ~support)),
            'status': ('empty' if cuts is None else 'degenerate' if np.ptp(scores[support]) == 0 else 'defined')}


def pdiff_scores(arrays, features, pc):
    import torch

    values = features[:, :20].copy()
    finite = np.isfinite(values).all(axis=1)
    constant = arrays['pdiff.const_mask'].astype(bool)
    standardizer = pc.Standardizer(arrays['pdiff.mean'], arrays['pdiff.sd'], constant)
    net = pc.make_net(20, 0)
    state = {key.removeprefix('pdiff.state.'): torch.from_numpy(value.copy())
             for key, value in arrays.items() if key.startswith('pdiff.state.')}
    net.load_state_dict(state, strict=True)
    net.eval()
    result = np.full(len(values), np.nan)
    with torch.inference_mode():
        result[finite] = net(torch.from_numpy(standardizer.transform(values[finite]))).numpy().astype(np.float64) * 100.0
    return result


def pool_code(repl, has_axis, ip):
    # 0 is outside the replaceable denominator. Both signed zeros map to 3.
    return np.select([~repl, ~has_axis, ~np.isfinite(ip), ip == 0.0],
                     [0, 1, 2, 3], default=4).astype(np.int8)


def gate_meta(arrays):
    out = {}
    for name in ('n6','s','n6_1se'):
        fields = ('grid','row','tau')
        if name == 'n6_1se':
            fields += ('defined','m','se_mm','reason')
        # Preserve typed one-element arrays, including original nulls and infinities.
        out[name] = {k: arrays[name+'.'+k].copy() for k in fields}
    return out


def apply_system(batch, arrays, features, native, ledger, core, pc, *, cg):
    """`ledger(i)` returns the window's bound action kinds, modes and probabilities."""
    validate_binding_values(arrays)
    n = len(batch.keys)
    repl = batch.excess > 0
    idx = np.flatnonzero(repl)
    for arm in ('n6', 's'):
        for name in ('mu', 'safe_sd', 'ybar', 'beta', 'alpha'):
            if not np.isfinite(arrays[f'{arm}.{name}']).all():
                raise HandoffError(f'nonfinite required parameter {arm}.{name}')
        if np.isnan(arrays[f'{arm}.tau'][0]):
            raise HandoffError(f'unavailable required gate {arm}.tau')
    for name in ('n6.kappa', 'n6.V', 'n6.b_mm', 's.lam', 'pdiff.mean', 'pdiff.sd'):
        if not np.isfinite(arrays[name]).all():
            raise HandoffError(f'nonfinite required parameter {name}')

    if not np.array_equal(arrays['cmed.p3_cuts'], [0.5,5.0]):
        raise HandoffError('P3 cuts')
    correction, p10, p3, fallback = cmed(arrays, batch.speed)
    baseline = native - correction
    n6_rhat = np.full((n, 30, 2), np.nan)
    n6_rhat[idx] = ridge(arrays, 'n6', features)
    s_rhat = ridge(arrays, 's', features)

    def continuous(base, prior, lam, tau):
        # The continuous gate measures the whole correction, not a menu gain.
        step = lam * prior
        score = np.full(n, np.nan)
        score[idx] = 1000.0 * np.linalg.norm(step, axis=-1).mean(axis=-1)
        acted = repl & np.isfinite(score) & (score > tau)
        output = base.copy()
        output[idx[acted[idx]]] -= step[acted[idx]]
        return {'score': score, 'acted': acted, 'output': output}

    cg_s = continuous(baseline, s_rhat, arrays['s.lam'][0], arrays['s.tau'][0])
    cg_correction, _, _, _ = cmed(cg, batch.speed)
    cg_f0 = continuous(native - cg_correction, ridge(cg, 'cg', features),
                       cg['cg.lam'], cg['cg.tau'])

    axis = arrays['n6.V'][p10]
    has_axis = (arrays['n6.layer_occupied'][p10] != 0) & repl
    scale = arrays['n6.b_mm'][p10]
    kappa, tau = arrays['n6.kappa'][0], arrays['n6.tau'][0]

    def projection(field, available):
        ip = core.n6_inner(field, axis)
        valid = available & np.isfinite(ip) & (ip != 0)
        c, score, _ = core.n6_corr(np.where(valid, ip, 0.0), axis, scale, valid, kappa)
        return c, score, valid, ip

    n6_step, n6_gate, n6_ready, ip = projection(n6_rhat, has_axis)
    n6_acts = n6_ready & (n6_gate > tau)
    n6_output = baseline - np.where(n6_acts[:, None, None], n6_step, 0.0)
    one = None
    if arrays['n6_1se.defined'][0] == 1:
        on = n6_ready & (n6_gate > arrays['n6_1se.tau'][0])
        one = {'acted': on, 'output': baseline - np.where(on[:, None, None], n6_step, 0.0)}
    g = 1000.0 * np.linalg.norm(n6_rhat, axis=-1).mean(axis=-1)
    m1 = n6_step.copy()
    full_direction = n6_acts & (g > 0.0)
    m1[full_direction] = ((kappa * (scale[full_direction] / g[full_direction]))[:, None, None]
                          * n6_rhat[full_direction])
    m1_output = baseline - np.where(n6_acts[:, None, None], m1, 0.0)

    mapping, map_sha, map_counts = donor_map(core.first_donor, batch, p3, n6_rhat)
    donor_step, donor_gate, donor_ready, _ = projection(n6_rhat[mapping], has_axis & (mapping >= 0))
    donor_acts = donor_ready & (donor_gate > tau)
    m2_output = baseline - np.where(donor_acts[:, None, None], donor_step, 0.0)

    s_gate = np.full(n, np.nan)
    best_swap = np.full(n, -1, dtype=np.int64)
    s_modes = np.zeros((n, 6, 30, 2))
    s_probs = np.zeros((n, 6))
    s0_modes = np.empty_like(s_modes)
    s0_probs = np.empty_like(s_probs)
    menus = [np.empty(0, dtype=np.int64) for _ in range(n)]
    feature_position = dict(zip(idx, range(len(idx))))
    for i in range(n):
        kind, modes, probs = ledger(i)
        s0_modes[i], s0_probs[i] = modes[0], probs[0]
        if not repl[i]:
            continue
        j = feature_position[i]
        chosen = np.argmax(probs.astype(np.float64), axis=1)
        top1 = modes[np.arange(len(modes)), chosen].astype(np.float64)
        swaps = kind == core.C.A_REP
        modes_idx = np.flatnonzero(swaps)
        [(score, best)] = core.pick_dhat(top1, 0, swaps, s_rhat[j:j+1] * arrays['s.lam'][0])
        s_gate[i] = score[0]
        menus[i] = modes_idx
        if np.isfinite(score[0]):
            best_swap[i] = modes_idx[best[0]]
            s_modes[i], s_probs[i] = modes[best_swap[i]], probs[best_swap[i]]
    s_ready = repl & np.isfinite(s_gate)
    s_acts = s_ready & (s_gate > arrays['s.tau'][0])
    s_output = baseline.copy()
    i = np.flatnonzero(s_acts)
    s_output[i] += s_modes[i, np.argmax(s_probs[i], axis=1)] - native[i]

    diff = np.full(n, np.nan)
    diff[idx] = pdiff_scores(arrays, features, pc)
    displacement = {'rows': np.where(s_acts, best_swap, -1), 'acted': s_acts, 'n6_acted': n6_acts,
                    'selected_modes': s_modes, 'selected_probs': s_probs, 's0_modes': s0_modes, 's0_probs': s0_probs,
                    's_output': s_output, 'n6_output': n6_output}
    private = {'S0': native, 'C_med': baseline, 'calibration_fallback': fallback,
               'N6': {'score': np.where(n6_ready, n6_gate, np.nan), 'ungated_step': n6_step,
                      'acted': n6_acts, 'output': n6_output},
               'N6_1se': one, 'M1': {'acted': n6_acts, 'output': m1_output},
               'M2': {'mapping': mapping, 'map_sha256': map_sha, 'counts': map_counts,
                      'score': np.where(donor_ready, donor_gate, np.nan), 'acted': donor_acts, 'output': m2_output},
               'S': {'score': s_gate, 'ungated_row': best_swap, 'acted': s_acts, 'output': s_output},
               'CG(F0)': cg_f0, 'CG_S': cg_s,
               'W_N6': matching(batch, diff, n6_ready, n6_acts), 'W_S': matching(batch, diff, s_ready, s_acts),
               'A_S': {'acted': s_acts, 'menus': [menus[i] if s_acts[i] else np.empty(0, dtype=np.int64) for i in range(n)]},
               'P_diff': diff, 'cells': quintiles(diff, batch.excess),
               'n6_pool_counts': {'all_replaceable': len(idx), 'empty_layer': int(np.sum(repl & ~has_axis)),
                                  'nonfinite': int(np.sum(has_axis & ~np.isfinite(ip))),
                                  'signed_zero': int(np.sum(has_axis & (ip == 0.0))),
                                  'finite_nonzero': int(n6_ready.sum())},
               's_nonfinite': int(np.sum(repl & ~s_ready))}
    private.update(v0=batch.speed, window_id=batch.keys,
                   gate_meta=gate_meta(arrays), n6_pool_code=pool_code(repl,has_axis,ip))
    return private, displacement
