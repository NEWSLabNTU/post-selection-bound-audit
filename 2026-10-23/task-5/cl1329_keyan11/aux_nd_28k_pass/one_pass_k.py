"""One model, one original batch, no I/O or proof generation.

The custodian supplies independent bindings and enforces the original guards.
take(fields) is called at most once. Return the three stable per-seed packet
descriptors expected by cell_k.assemble, with independent one-use row streams
and optional keyed count maps. Never pass a live cursor shared between seeds.
The scope is a projection of the upstream permit, not a permit issued here.
"""
from dataclasses import dataclass
import numpy as np
import cell_k as K

need = K.need
same = K.J.same


@dataclass(frozen=True)
class Bound:
    batch: str                 # upstream identity including original version
    axis: object               # original Axis, including draw IDs and positions


@dataclass(frozen=True)
class Scope:
    bound: Bound
    items: frozenset
    fields: frozenset


@dataclass(frozen=True)
class Source:
    bound: Bound
    held: frozenset
    take: object               # decoder-side projection, never a file name


@dataclass(frozen=True)
class Masks:
    bound: Bound
    common4: object            # original ordered four-cell masks
    other: object


@dataclass(frozen=True)
class SameSet:
    bound: Bound
    reference: str             # already verified old equivalence, not inferred


# Decoder projection names. WF columns refer to the original indexed view.
# ND nR/outside are a keyed pair. No speed, trajectory or new draw is needed.
# Each row: common columns, H columns, count columns, optional recorded bits.
_COLUMNS = {
    'AutoBot': (
        'scenario_id fold C_eval_minus_S0_mm S_F0_increment_mm N6_F0_increment_mm S_F0_total_mm N6_F0_total_mm',
        'CG_F0_total_mm replaceable', 'nR', 'S_F0_action_row'),
    'NDPNet': (
        'id fold F0-29.C_eval F0-29.S F0-29.N6 F0-29.W1 F0-29.W4 F0-29.W2',
        'F0-29.other_totals.CG|F0', 'nR outside_length', 'F0-29.S_abstain F0-29.N6_abstain'),
    'Wayformer': (
        'b7.key b7.L arms[2] arms[12]', 'arms[1] baseline', 'nR', ''),
}


def _match(expected, actual):
    need(type(expected.batch) is str and expected.batch and
         same(expected.batch,actual.batch), 'batch')
    a,b = expected.axis,actual.axis
    a.validate()
    b.validate()
    for name in ('model','keys','seeds','draw_ids'):
        need(same(getattr(a,name),getattr(b,name)), 'axis-'+name)
    for name in ('passed','draws'):
        need(np.array_equal(getattr(a,name),getattr(b,name)), 'axis-'+name)


def reduce_once(scope, source, items, *, support=None):
    """Return only requested A25/N6, A26, A27 summaries or a local missing reason.

    A26: pass ONE previously chosen Masks or SameSet, or None if unavailable.
    No fallback, reopening or recovery on a contradiction. Absences are known
    from the field inventory before touching the one-shot decoder.
    """
    _match(scope.bound,source.bound)
    a = scope.bound.axis
    need(same(a.seeds,K.SEEDS),'seed-list')
    items = frozenset(items)
    need(items and items <= {'A25','A26','A27'} and items <= scope.items, 'purpose')
    need('A26' not in items or a.model=='AutoBot','split-model')
    if support is not None:
        need('A26' in items and type(support) in (Masks,SameSet),'support')
        _match(scope.bound,support.bound)
        if isinstance(support,SameSet):
            need(type(support.reference) is str and support.reference.strip(),'same-set-reference')
    base,cg,count,bits = (frozenset(s.split()) for s in _COLUMNS[a.model])
    projected = isinstance(support,SameSet)
    required = {'A25':base|bits, 'A26':base|cg|(count if projected else frozenset()),
                'A27':base|cg|count}
    out = {}
    fields = set()
    for item in sorted(items):
        if item=='A26' and support is None:
            out[item] = dict(missing='original-H-or-bound-same-set')
        elif required[item] - source.held:
            out[item] = dict(missing=tuple(sorted(required[item]-source.held)))
        else:
            fields.update(required[item])
    live = items - out.keys()
    if not live:
        return out
    if 'A27' in live:
        # Missing action bits affect only their own rates. Never request extras.
        fields.update(bits & source.held & scope.fields)
    need(fields <= scope.fields, 'field-scope')
    by_count = 'A27' in live or ('A26' in live and projected)
    pairs = K.assemble(a,source.take(frozenset(fields)),
                       cg=bool(live & {'A26','A27'}),
                       flags=bool(live & {'A25','A27'}),by_count=by_count)
    if live & {'A25','A27'}:
        # A declared recorded column cannot disappear or arrive unrequested.
        for bit in bits:
            name = 'nact' if bit.endswith('N6_abstain') else 'sact'
            need(all((name in c.a)==(bit in fields) for _,c in pairs),'flag-inventory')
    if by_count:
        n,lay = K.layers(pairs)
    if 'A25' in live:
        out['A25'] = K.J.from_g(a,pairs,'N6')
    if 'A26' in live:
        if projected:
            out['A26'] = K.H.from_old_projection(a,pairs,a.keys,n,lay,(n>0)&(lay!=0))
        else:
            out['A26'] = K.J.from_h_split(a,pairs,support.bound.axis.keys,
                                           support.common4,support.other)
    if 'A27' in live:
        out['A27'] = K.J.from_h_layers(a,pairs,a.keys,lay)
    return out
