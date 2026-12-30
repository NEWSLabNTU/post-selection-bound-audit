"""29L A04 development. In-memory projections only. All evidence comes from the caller."""
import json
from dataclasses import replace
import history_d1 as H
import route_h as R
import summary_d1 as D
import counts_e as E


def _start(model, scope, proof, original, offers):
    R.validate(scope)
    H.need((scope.domain, scope.model) == ('nuPlan_dev', model), 'development-cell')
    gaps = R.absent(proof)
    if any(name in gaps for name in ('ordered', 'main_view', 'all_windows',
                                     'full_pool', 'history_only')):
        choice = R.choose(scope, proof, offers)
        return _pack(scope, choice, {}, {}, gaps, choice.missing, {})
    H.exact(original, H.Contract)
    H.need((original.domain, original.model) == ('nuPlan_dev', model)
           and original.history_only is True and original.tick_s == .1
           and type(original.history_n) is int and original.history_n == 21
           and type(original.ordered) is tuple and original.ordered, 'original-contract')
    days = {}
    for r in original.ordered:
        H.exact(r, H.Ref)
        H.need(H.text(r.recording) and H.text(r.vehicle_day) and
               days.setdefault(r.recording, r.vehicle_day) == r.vehicle_day, 'recording-day')


def _pack(scope, choice, meta, fresh, gaps, unavailable, coverage):
    # No batch, field bindings, references, histories or per-window menu leaves.
    return E.canonical(dict(domain=scope.domain, model=scope.model, meta=meta,
                            fields=fresh, coverage=coverage, gaps=sorted(set(gaps)),
                            reuse=[k for k, _, _ in choice.reuse], pending=dict(choice.pending),
                            unavailable=sorted(unavailable)))


def _finish(scope, proof, original, offers, data):
    c, history, menus = data
    H.exact(c, H.Contract)
    H.need(c == original, 'original-order')
    H.need(proof.anchor_source or all(w.anchor_mps is None for w in history), 'speed-evidence')
    H.need(proof.legal_basis or all(m.legal is None for m in menus), 'menu-evidence')
    known = sum(m.legal is not None for m in menus)
    complete = known == len(menus)
    effective = replace(proof, legal_basis=proof.legal_basis and complete)
    choice = R.choose(scope, effective, offers)
    gaps = list(choice.gaps)
    if any(w.anchor_mps is None for w in history):
        gaps.append('missing-speed')
    # Keep the original contract and the full 28D-01 dictionary, even on a partial reuse.
    base = D.report(original, history, menus)
    extra = json.loads(E.increment(original, history, menus, base))
    H.need(tuple(extra['supports']) == R.STATUS and set(extra['counts']) == {'actual'}
           and base['count_axis'] == 'actual', 'development-axis')
    meta = {k: base[k] for k in ('quantile_percent', 'acc_ge', 'dist_le', 'speed_edges',
            'near_lt', 'status_order', 'count_axis', 'distance_definition')}
    meta.update({k: extra[k] for k in ('unit', 'pool', 'anchor_mps')})
    coverage = {'eligibility': 'complete' if complete else ('known_only' if known else 'unavailable'),
                'speed': 'valid_only' if 'missing-speed' in gaps else 'complete'}
    if not base['all']['metrics']['speed']['valid']:
        coverage['speed'] = 'unavailable'
    fresh = {}
    unavailable = []
    for name in choice.missing:
        if name.startswith('count.actual.'):
            status = name.split('.')[-1]
            if not known and status in ('eligible', 'no'):
                unavailable.append(name)
                continue
            j = R.STATUS.index(status)
            fresh[name] = [[n, values[j]] for n, values in extra['counts']['actual']]
        else:
            group, *path = name.split('.')
            parent = base[group.split('_')[0]]
            if ((group.startswith('near') and coverage['speed'] == 'unavailable')
                    or (group.endswith('eligible') and (not known or (parent['n'] and not any(
                        sum(row[1:3]) for row in parent['pool_x_status']))))):
                unavailable.append(name)
                continue
            v = base[group]
            for key in path:
                v = v[key]
            fresh[name] = v
    return _pack(scope, choice, meta, fresh, gaps, unavailable, coverage)


def autobot(scope, proof, original, batch, *, offers=()):
    """batch is adapt_h.Batch, with one Dev row per reference including empty pools."""
    gap = _start('AutoBot', scope, proof, original, offers)
    if gap is not None:
        return gap
    import adapt_h
    result = adapt_h.adapt(scope, proof, batch)
    H.need(result.inputs is not None, 'no-adaptation')
    return _finish(scope, proof, original, offers, result.inputs)


def wayformer(scope, proof, original, eval_windows, windows_index, history, menus,
              *, same_batch, speed_source, offers=()):
    """Do not substitute windows_index for the independently attested all-window order."""
    gap = _start('Wayformer', scope, proof, original, offers)
    if gap is not None:
        return gap
    import nw28h
    data = nw28h.adapt(original, eval_windows, windows_index, history, menus,
                       original_order=proof.ordered, same_batch=same_batch,
                       full_pool=proof.full_pool, speed_source=speed_source).inputs()
    return _finish(scope, proof, original, offers, data)


def mtr(scope, proof, original, origin, days, histories, replacements, *, offers=()):
    """Origin and the independent common contract must agree, including recording and day."""
    gap = _start('MTR', scope, proof, original, offers)
    if gap is not None:
        return gap
    import nm28h
    H.exact(origin, nm28h.Origin)
    H.need(origin.batch == scope.batch, 'origin-batch')
    data = nm28h.adapt_nm(origin, days, histories, replacements)
    return _finish(scope, proof, original, offers, data)
