"""In-memory A04 join for the three synthetic WOMD ports.

Use one history_d1 module across all imports. No loaders or receipt creation.
The target, independent binding and previous offers come from the custodian.
Only run() is a handoff. Internal calculations contain pending aggregates.
"""
from dataclasses import dataclass, replace
import json

import adapt_h as a
import route_h as r
import wf_a04_28h as w
import summary_d1 as d
import counts_e as e

need = r.require
_CORE = {'ordered', 'main_view', 'all_windows', 'full_pool', 'history_only'}
_NAMES = ('AutoBot', 'NDPNet', 'Wayformer')


@dataclass(frozen=True)
class WayBatch:
    scope: r.Scope
    # The two different symbolic namespaces are linked by the upstream keeper.
    paper_batch: str
    evidence: w.Evidence
    frames: w.Stream
    options: w.Stream


def _adapt(scope, proof, batch):
    r.validate(scope)
    need(scope.domain == 'WOMD' and scope.model in _NAMES, 'WOMD-port')
    gaps = r.absent(proof)
    if _CORE.intersection(gaps):
        return a.Intake(scope, proof, gaps, None)
    r.exact(batch, WayBatch if scope.model == 'Wayformer' else a.Batch)
    need(batch.scope == scope, 'scope')
    if scope.model != 'Wayformer':
        return a.adapt(scope, proof, batch)
    ev = batch.evidence
    need(type(ev) is w.Evidence and type(ev.cell) is w.Cell and
         ev.cell == w.Cell(scope.domain, scope.model, batch.paper_batch), 'way-crosswalk')
    try:
        contract, hist, menus = w.adapt(ev, batch.frames, batch.options)
    except w.MissingEvidence as exc:
        gap = str(exc)
        flag = {'original_order':'ordered', 'full_support':'all_windows',
                'history_only':'history_only', 'full_pool':'full_pool', 'axis':'ordered'}[gap]
        p = replace(proof, **{flag: False})
        return a.Intake(scope, p, r.absent(p)+('way-'+gap,), None)
    need(proof.anchor_source or all(t.anchor_mps is None for t in hist), 'anchor-source')
    if not proof.legal_basis:
        menus = tuple(replace(m, legal=None) for m in menus)
    if any(m.legal is None for m in menus):
        proof = replace(proof, legal_basis=False)
    gaps = r.absent(proof)
    if any(t.anchor_mps is None for t in hist):
        gaps += ('missing-speed',)
    return a.Intake(scope, proof, gaps, (contract, hist, menus))


def _field(path, base, inc):
    parts = path.split('.')
    if parts[0] == 'counts':
        _, block, axis, state = parts
        names = inc['coarse_supports' if block == 'coarse_no_unknown' else 'supports']
        return dict(inc['counts'][block])[axis][names.index(state)]
    obj = base
    if parts[0] == 'by_womd_count':
        obj = base['by_womd_count'][r.COARSE.index(parts[1])]
        parts = parts[2:]
    for name in parts:
        if name == 'speed_bins_n+missing':
            return obj['speed_bins_n'] + [obj['missing']]
        if name == 'valid+q+speed_bins_share':
            return {k: obj[k] for k in ('valid', 'q', 'speed_bins_share')}
        obj = obj[name]
    return obj


def _prepare(scope, proof, batch, offers):
    intake = _adapt(scope, proof, batch)
    # Resolve received fields alone. A newly calculated D/E field is not a receipt.
    choice = r.choose(scope, intake.proof, offers)
    if intake.inputs is None:
        return intake.gaps, choice, None, None
    base = d.report(*intake.inputs)
    inc = json.loads(e.increment(*intake.inputs, base))
    need(base['model'] == inc['model'] == scope.model and
         base['domain'] == inc['domain'] == scope.domain, 'mixed-cell')
    return intake.gaps, choice, base, inc


def _finish(scope, gaps, choice, base, inc):
    pending = dict(choice.pending)
    reused = {k: src for k, src, _ in choice.reuse}
    out = {'model':scope.model, 'domain':scope.domain, 'gaps':gaps,
           'reuse':reused, 'pending':pending, 'missing':choice.missing, 'add':{}}
    if base is None:
        return out
    need(base['model'] == inc['model'] == scope.model and
         base['domain'] == inc['domain'] == scope.domain, 'mixed-cell')
    out['units'] = {key:base[key] for key in (
        'quantile_percent','acc_ge','dist_le','speed_edges','near_lt',
        'status_order','count_axis','distance_definition')}
    out['units']['count_order'] = inc['anchor_mps']
    out['units']['pool'] = inc['pool']
    add = out['add']
    # Only the original D/E paths materialize values. A32 is never a base.
    for (src, path), (key, _, extra) in r.catalog(scope).items():
        if src == 'A32' or key in reused or key in pending:
            continue
        reasons = tuple(sorted(set(gaps).intersection(extra)))
        if reasons:
            pending[key] = reasons
            continue
        need(key not in add, 'duplicate')
        add[key] = _field(path, base, inc)
    out['missing'] = tuple(sorted(set(choice.missing)-add.keys()-pending.keys()))
    return out


def run(scope, proof, batch, offers=()):
    """One cell, one batch. No identity, window values or raw proof in output."""
    return _finish(scope, *_prepare(scope, proof, batch, offers))
