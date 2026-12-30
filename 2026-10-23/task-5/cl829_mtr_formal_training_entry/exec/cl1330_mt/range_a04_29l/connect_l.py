"""MTR WOMD A04. Only in-memory objects, no loader, I/O, resampling or sort of windows.

Call with the reviewed Python modules on the import path. The signed batch
and offer bindings are independent inputs from the originating custodian.
This module does not establish their authenticity or grant access.
"""
from dataclasses import dataclass
import json

import mtr_projection_h as mt
import history_d1 as h
import summary_d1 as d
import counts_e as e
import route_h as route


@dataclass(frozen=True)
class Batch:
    scope: route.Scope       # as certified by the source, independent of the target
    original: mt.Receipt
    fields: tuple


@dataclass(frozen=True)
class Result:
    reused: tuple            # logical names only
    pending: tuple           # (logical name, reasons), including unverified offers
    gaps: tuple              # source and coverage notices, never a list of identities
    delta: object            # canonical aggregate bytes, None when no field is new


def _project(source, path, base, extra):
    """Resolve only paths produced by the 28H catalog against the two original layouts."""
    parts = path.split('.')
    if source == '28D01':
        if parts[0] != 'by_womd_count':
            value = base
        else:
            value = base['by_womd_count'][route.COARSE.index(parts[1])]
            parts = parts[2:]
            if parts[-1] == 'speed_bins_n+missing':
                return e.speed_vector(value[parts[0]])
        for part in parts:
            if part == 'valid+q+speed_bins_share':
                return {k:value[k] for k in ('valid', 'q', 'speed_bins_share')}
            value = value[part]
        return value
    h.need(source == '28E' and parts[0] == 'counts', 'producer')
    _, group, axis, status = parts
    labels = extra['coarse_supports'] if group == 'coarse_no_unknown' else extra['supports']
    return dict(extra['counts'][group])[axis][labels.index(status)]


def connect(target, proof, offers, batch=None):
    """Resolve offers first. Produce only the unoffered and supported logical fields.

    A known disagreement raises Invalid/ValueError. Missing inputs hold work.
    Unknown per-window menus and absent per-window speed remain explicit bins
    when the batch definition and its provenance are otherwise established.
    """
    picked = route.choose(target, proof, offers)
    h.need((target.domain, target.model) == ('WOMD', 'MTR'), 'cell')
    reused = tuple(k for k, _, _ in picked.reuse)
    held = dict(picked.pending)
    gaps = set(picked.gaps)
    todo = {}
    common = {'ordered','main_view','all_windows','full_pool','history_only'}
    for (src, path), (name, _, needs) in route.catalog(target).items():
        if name not in picked.missing:
            continue
        reason = gaps.intersection(common.union(needs))
        if reason:
            held[name] = tuple(sorted(reason))
        else:
            todo[name] = (src, path)

    def finish(reason=None, delta=None):
        if reason:
            gaps.add(reason)
            held.update((k, (reason,)) for k in todo)
        return Result(reused, tuple(sorted(held.items())), tuple(sorted(gaps)), delta)

    if not todo:
        return finish()
    if batch is None:
        return finish('history-batch')
    h.exact(batch, Batch)
    route.validate(batch.scope)
    h.need(batch.scope == target, 'input-scope')
    h.exact(batch.original, mt.Receipt)
    h.need(batch.original.batch == target.batch, 'original-batch')
    producers = {src for src, path in todo.values()}
    if '28D01' not in producers:
        # 28E requires the actual intact same-batch base, not accepted descriptors.
        # The descriptor-only interface cannot reconstruct it or order a repeat.
        return finish('intact-base')
    try:
        inputs = mt.adapt(batch.original, batch.fields)
    except mt.Missing as missing:
        return finish(str(missing))
    gaps.update(inputs.missing)
    base = d.report(*inputs)
    extra = None
    if '28E' in producers:
        extra = json.loads(e.increment(*inputs, base))
    fresh = {name:_project(src, path, base, extra)
             for name, (src, path) in todo.items()}
    meta = {k:base[k] for k in ('domain','model','quantile_percent','acc_ge','dist_le',
                                'speed_edges','near_lt','status_order','count_axis',
                                'distance_definition')}
    meta.update(count_unit='windows', pool='pre_truncation_non_ego',
                count_columns=['[0,0.5)','[0.5,5)','[5,inf)','missing'])
    if extra is not None:
        h.need((extra['domain'], extra['model'], extra['unit'], extra['pool'], extra['anchor_mps'])
               == ('WOMD','MTR',meta['count_unit'],meta['pool'],meta['count_columns']), 'layout')
    return finish(delta=e.canonical({'definitions':meta,'fields':fresh}))


def confirm(result, candidate):
    """Compare an outgoing proposal to the in-process result, without recomputing."""
    h.exact(result, Result)
    h.need(type(result.delta) is bytes, 'nothing-new')
    h.need(type(candidate) is bytes and candidate == result.delta, 'aggregate-only')
    return True
