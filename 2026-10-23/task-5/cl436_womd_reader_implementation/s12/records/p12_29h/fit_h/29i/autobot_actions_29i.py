"""AutoBot's fitted P12 port. Caller supplies the original projection and shared bank."""

from dataclasses import dataclass
from types import SimpleNamespace

import numpy as np

from autobot_fit_h import _array, _fit_one, _shared_mm, _validate
from autobot_p12 import need


@dataclass(frozen=True)
class ActionFit:
    blocks: tuple
    traces: tuple


def _seed(rows, keys, live, matrix, target, original):
    captured = []

    def corrections(dev, error, keys, train, strict):
        table = original.fit.corrections(dev, error, keys, train, strict)
        captured.append((dev, table, train))
        return table

    base = original.fit
    fit = _fit_one(rows, keys, live, matrix, target, SimpleNamespace(p=base.p, q=base.q, z=base.z,
                                                                    corrections=corrections))
    need(len(captured) == 1, 'correction_pass')
    dev, table, train = captured[0]
    error = fit['native_error_m']
    z, p, k = base.z, base.p, original.k
    layers, basis = {}, {}
    for excl, mask in train.items():
        if len(excl) > 2:
            continue
        layer = p.stratum_p10(dev.v0, p.decile_cuts(dev.v0[mask]))
        ix = np.flatnonzero(mask)
        residual = np.stack([error[i] - table[z.resid_key(excl, dev.fold[i])][i] for i in ix])
        layers[excl] = layer
        basis[excl] = k.n6_fit(residual, layer[ix])
    donors = k.first_donor(fit['speed_p3'], dev.day, dev.v0, keys, dev.repl)
    menus = []
    for row in rows:
        y0 = row.native / 1000.
        y = np.concatenate((y0[None], y0 + row.delta / 1000.), axis=0)
        menus.append((y, np.arange(len(y)) > 0))
    need(all(np.isfinite(v).all() and np.isfinite(m) for fits in basis.values() for v, m in fits.values()), 'n6_basis')
    return SimpleNamespace(fit=fit, table=table, dev=dev, layers=layers, basis=basis, donors=donors, menus=menus)


def _menu_cache(seed, live, priors, residual, parameters, original):
    n = len(live)
    k = original.k
    shape = (len(parameters), n)
    caches = [{field: np.full(shape, v, dtype=d) for field, v, d in
               (('score', np.nan, float), ('pick', -1, np.int64), ('value', np.nan, float))}
              for _ in range(2)]
    for j, i in enumerate(live):
        grid = np.stack([lam * priors[alpha][j] for alpha, lam in parameters])
        for source, cache in zip((i, seed.donors[i]), caches):
            if source < 0:
                continue
            y, swaps = seed.menus[source]
            scores, picks = k.pick_dhat(y, 0, swaps, grid)[0]
            realized = k.window_realized(y, 0, swaps, residual[i:i + 1])[0]
            cache['score'][:, j], cache['pick'][:, j], cache['value'][:, j] = scores, picks, realized[picks]
    return caches


def _gate_grid(original, dev, score, value, live, train, keep, **params):
    return [dict(c, **params) for c in original.grid(original.grid_api, dev, score[train], value[train],
                                                    live[train], keep)]


def _select(seed, rows, live, a, original):
    z, k, b, q, w, dev = original.fit.z, original.k, original.b, original.q, original.w, seed.dev
    keep = dev.fold != a
    train = keep[live]
    if not train.any():
        raise ValueError('selection_training_support')
    keys = [z.model_key(a, f) for f in dev.fold]
    correction = np.stack([seed.table[key][i] for i, key in enumerate(keys)])
    residual = seed.fit['native_error_m'] - correction
    native = np.stack([r.native for r in rows])
    calibrated = native - correction * 1000.
    priors = seed.fit['replaceable_prior_m'][a]
    parameters = tuple((alpha, lam) for alpha in b.ALPHAS_B for lam in b.LAM_GATED_B)
    local, donor = _menu_cache(seed, live, priors, residual, parameters, original)
    direct_c, direct_g, n6_grid, self_grid, donor_grid = [], [], [], [], []
    lookup = [k.n6_lookup(seed.basis[keys[i]], seed.layers[keys[i]][i:i + 1]) for i in live]
    v, med, has = (np.concatenate(parts) for parts in zip(*lookup))

    for alpha in b.ALPHAS_B:
        for lam in b.LAM_C_B:
            values = q.corr_gain(residual[live], lam * priors[alpha])
            full = np.zeros(dev.n)
            full[live[train]] = values[train]
            direct_c.append(dict(alpha=alpha, lam=lam, U=original.agg(dev, full, keep)['mean']))
            if lam:
                sc = w.gate_score(lam * priors[alpha])
                direct_g.extend(_gate_grid(original, dev, sc, values, live, train, keep, alpha=alpha, lam=lam))
        ip = k.n6_inner(priors[alpha], v)
        for step in k.KAPPAS:
            c, sc, ok = k.n6_corr(ip, v, med, has, step)
            n6_grid.extend(_gate_grid(original, dev, k.gate_nan(sc, ok), q.corr_gain(residual[live], c),
                                      live, train, keep, alpha=alpha, p=step))
    for m, (alpha, lam) in enumerate(parameters):
        params = dict(alpha=alpha, lam=lam, parameter=m)
        for cache, candidates in ((local, self_grid), (donor, donor_grid)):
            candidates.extend(_gate_grid(original, dev, cache['score'][m], cache['value'][m], live, train, keep,
                                         **params))
    c = q.select_lam_alpha(direct_c)
    g = b.select_joint3(direct_g, original.tol)
    s = b.select_joint3(self_grid, original.tol)
    d = k.select_s(donor_grid, original.tol)
    h = k.select_step(n6_grid, original.tol)
    ip = k.n6_inner(priors[h['alpha']], v)
    nc, nsc, nok = k.n6_corr(ip, v, med, has, h['p'])
    nh = np.isfinite(k.gate_nan(nsc, nok)) & (nsc > h['tau'])
    cg_score = w.gate_score(g['lam'] * priors[g['alpha']])
    cg = np.isfinite(cg_score) & (cg_score > g['tau'])
    raw = dict(c=c, cg=g, s=s, donor=d, n6=h)
    fields = SimpleNamespace(calibrated=calibrated, speed=seed.layers[frozenset({a})], priors=priors, cg=cg, nh=nh,
                             n6=np.where(nh[:, None, None], -nc * 1000., 0.), local=local, donor=donor)
    return raw, fields


def _choice(cache, spec, j, row):
    score = cache['score'][spec['parameter'], j]
    index = int(cache['pick'][spec['parameter'], j])
    on = bool(np.isfinite(score) and score > spec['tau'])
    if row is None:
        return dict(score=None, pick=None, original_row=None, physical=None, on=False, displacement=None)
    return dict(score=float(score), pick=index, original_row=row.positions[index], physical=row.actions[index], on=on,
                displacement=row.delta[index] if on else np.zeros((30, 2)))


def _pack(tag, a, rows, targets, live, seed, selection, fields, original):
    g, s, d, c = (selection[k] for k in ('cg', 's', 'donor', 'c'))
    a_idx = original.b.ALPHAS_B.index
    arm_map, audit = {}, []
    for j, i in enumerate(live):
        row = rows[i]
        donor_i = int(seed.donors[i])
        source = None if donor_i < 0 else rows[donor_i]
        p_g = -fields.priors[g['alpha']][j] * g['lam'] * 1000.
        p_s = -fields.priors[s['alpha']][j] * s['lam'] * 1000.
        selected = _choice(fields.local, s, j, row)
        common_scores = np.hypot(*p_s.T).mean() - np.hypot(*(p_s - row.delta).transpose(2, 0, 1)).mean(1)
        pick = int(common_scores.argmax())
        need(pick == selected['pick'], 'common_score_physical_winner')
        arm_map[int(i)] = dict(rg=a_idx(g['alpha']), rs=a_idx(s['alpha']), cg10=round(g['lam'] * 10),
                               s10=round(s['lam'] * 10), pg=p_g, ps=p_s, cg=bool(fields.cg[j]), nh=bool(fields.nh[j]),
                               n6=fields.n6[j], score=float(common_scores[pick]), pick=pick, s_on=selected['on'],
                               s=selected['displacement'])
        audit.append(dict(position=int(i), own=selected, donor_position=donor_i if source is not None else None,
                          donor=_choice(fields.donor, d, j, source), t_cross=_choice(fields.donor, s, j, source),
                          s_cross=_choice(fields.local, d, j, row) if source is not None else None,
                          direct_c=-fields.priors[c['alpha']][j] * c['lam'] * 1000.))
    packet = []
    for i, (row, (key, anchor, target)) in enumerate(zip(rows, targets)):
        train = row.fold != a and i in arm_map
        packet.append(dict(key=key, fold=row.fold, anchor=anchor, target=target, cal=fields.calibrated[i],
                           speed=int(fields.speed[i]), train={k: train for k in ('F0', 'N6')},
                           utility={k: row.fold != a for k in ('C', 'CG', 'S', 'S_donor', 'N6')},
                           arms=arm_map.get(i)))
    return (tag, a, tuple(packet)), (tag, a, dict(selection=selection, rows=tuple(audit)))


def fit_actions(cell, bank, rep, original):
    """Return the full common fit packets and the same-pass donor and physical-action audit."""
    _validate(cell, rep)
    target = _shared_mm(cell, bank)
    folds = tuple(r.fold for r in cell.records[0])
    live = np.asarray(cell.live, dtype=np.intp)
    packets, traces = [], []
    for rows, (tag, matrix) in zip(cell.records, rep['seeds']):
        need(tuple(r.key for r in rows) == cell.keys and tuple(r.fold for r in rows) == folds
             and tuple(i for i, r in enumerate(rows) if r.positions) == cell.live, 'fit_axis')
        matrix = _array(matrix, (len(live), 36), 'replaceable_feature_shape')
        seed = _seed(rows, cell.keys, live, matrix, target, original)
        for a in range(5):
            chosen, fields = _select(seed, rows, live, a, original)
            packet, trace = _pack(tag, a, rows, bank, live, seed, chosen, fields, original)
            packets.append(packet)
            traces.append(trace)
    return ActionFit(tuple(packets), tuple(traces))
