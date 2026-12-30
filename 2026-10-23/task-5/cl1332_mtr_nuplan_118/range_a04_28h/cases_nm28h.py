"""Three fictional windows and single-field mutations. No files or input streams."""
from dataclasses import replace
import nm28h as N

# Z, A, M is the original order, distinct from lexicographic and workload order.
_NAMES = tuple('u%02d' % i for i in range(31, 0, -1))
_EXT = ('a-out', 'b-out')
_S0 = ('ego',) + _NAMES
_POOL = ('b-out',) + _NAMES + ('a-out',)
_VALID = (True,) * 21
_EMPTY = (False,) * 21
_CLOCK = tuple(range(-2000, 1, 100))


def _edits():
    edits = []
    for o in range(1, 32):
        for i, name in enumerate(_EXT):
            witness = list(_S0)
            witness.pop(o)
            witness.append(name)
            edits.append(N.Edit(o, i, tuple(witness)))
    return tuple(edits)


def fixture():
    z = N.Key('symbol-Z', 'rec-mint', 110, 'ego')
    a = N.Key('symbol-A', 'rec-gold', 220, 'ego')
    m = N.Key('symbol-M', 'rec-mint', 330, 'ego')
    b = 'fixture-NM'
    brief = ('ego', 'red') + (None,) * 30
    refs = (
        N.Build(0, z, 'manifest-z', 'history-z', _S0, _EXT, _POOL, 32, 2, 34),
        N.Build(1, a, 'manifest-a', 'history-a', brief, (), ('red',), 2, 0, 2),
        N.Build(2, m, 'manifest-m', 'history-m', _S0, _EXT, _POOL, 32, 2, 34))
    origin = N.Origin(b, 'nuPlan_dev', 'MTR', True, True, True, True, refs)
    days = (N.CacheDay(b, z, 'day-blue', True), N.CacheDay(b, a, 'day-pink', True),
            N.CacheDay(b, m, 'day-blue', True))
    # Masked slots carry visible distractor coordinates to catch gap filling.
    ego = N.Track('ego', ((-7, 1, 1, 0), (80, 80, 0, 1)) + ((0, 0, 0, 1),) * 19,
                  (True, False) + (True,) * 19)
    s0 = (ego,) + tuple(N.Track(u, ((k, -1),) * 21,
                        (True,) * 20 + (k != 1,)) for k, u in enumerate(_NAMES, 1))
    outside = (N.Track('a-out', ((-9, 4),) * 21, _VALID),
               N.Track('b-out', ((6, 2),) * 21, (False, True) + (False,) * 19))
    short = (ego, N.Track('red', ((1, 7),) * 21, _VALID)) + (
        N.Track(None, (None,) * 21, _EMPTY),) * 30
    histories = (
        N.History(b, z, 'manifest-z', 'history-z', _CLOCK, s0, outside, 7.0),
        N.History(b, a, 'manifest-a', 'history-a', _CLOCK, short, (), None),
        N.History(b, m, 'manifest-m', 'history-m', _CLOCK, s0, outside, 0.0))
    pairs = tuple((name, incoming) for name in _NAMES for incoming in _EXT)
    menus = (N.Replacements(b, z, 'nuPlan_dev', 'MTR', pairs, _edits()),
             N.Replacements(b, a, 'nuPlan_dev', 'MTR', (), ()),
             N.Replacements(b, m, 'nuPlan_dev', 'MTR', None, None))
    return origin, days, histories, menus


def mutations(batch):
    origin, days, history, menus = batch
    b, d, w, m = origin.ordered[0], days[0], history[0], menus[0]

    def source(**kw):
        return replace(origin, **kw), days, history, menus

    def build(**kw):
        return source(ordered=(replace(b, **kw),) + origin.ordered[1:])

    def day(**kw):
        return origin, (replace(d, **kw),) + days[1:], history, menus

    def hist(**kw):
        return origin, days, (replace(w, **kw),) + history[1:], menus

    def menu(**kw):
        return origin, days, history, (replace(m, **kw),) + menus[1:]

    def edit(**kw):
        return menu(edits=(replace(m.edits[0], **kw),) + m.edits[1:])

    yield 'view', source(primary=False)
    yield 'full', source(ordered_all=False)
    yield 'sub', (origin, days, history[:1], menus)
    yield 'index', build(index=1)
    yield 'order', (origin, days, tuple(sorted(history, key=lambda h: h.key.window_id)), menus)
    yield 'dup', source(
        ordered=(b, replace(origin.ordered[1], key=replace(days[1].key, window_id='symbol-Z')), origin.ordered[2]))
    yield 'anchor', hist(key=replace(w.key, anchor_us=111))
    yield 'record', day(key=replace(d.key, recording_id='rec-other'))
    yield 'day', day(vehicle_day='')
    yield 'day-unbound', day(bound=False)
    yield 'batch', day(batch='wrong-batch')
    yield 'mixed', source(history_only=False)
    yield 'manifest', hist(input_token='manifest-a')
    yield 'shard', hist(history_token='history-m')
    yield 'clock', hist(relative_ms=_CLOCK[:-1] + (100,))
    yield 'ego', hist(s0=(replace(w.s0[0], obj_trajs_mask=_VALID[:-1]+(False,)),) + w.s0[1:])
    yield 'native-mask', hist(s0=(w.s0[0], replace(w.s0[1], obj_trajs_mask=_EMPTY)) + w.s0[2:])
    yield 'outside-mask', hist(cand=(w.cand[0], replace(w.cand[1], obj_trajs_mask=_EMPTY)))
    yield 'mask-type', hist(cand=(replace(w.cand[0], obj_trajs_mask=(1,)+_VALID[1:]), w.cand[1]))
    yield 'axis', hist(cand=(replace(w.cand[0], obj_trajs=w.cand[0].obj_trajs[:-1]), w.cand[1]))
    yield 'speed', hist(ego_speed_t0_mps=-1)
    yield 'pool', source(full_pool=False)
    yield 'roster', build(roster=('wrong-id',) + b.roster[1:])
    yield 'ego-count', build(history_valid=33)
    yield 'outside-order', hist(cand=w.cand[::-1])
    yield 'consumed', build(cand_ids=('a-out','u31'))
    yield 'pad', (origin, days, (w, replace(history[1], s0=history[1].s0[:2]+(
        replace(history[1].s0[2], obj_trajs_mask=_VALID),)+history[1].s0[3:]), history[2]), menus)
    yield 'model', menu(model='Wayformer')
    yield 'window', menu(key=menus[2].key)
    yield 'missing-edit', menu(edits=m.edits[:-1])
    yield 'self', edit(o=0)
    yield 'pair', edit(i=1)
    yield 'post', edit(post_ids=_S0)
    yield 'unknown-to-empty', (origin, days, history, menus[:2]+(replace(menus[2], edits=()),))
    yield 'empty-unproved', (origin, days, history, (m, replace(menus[1], bound_pairs=None), menus[2]))
