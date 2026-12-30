"""28H: test only the new NW routing. No invocation of metrics, summary or counter."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
API = ROOT / 'cl1329_keyan11/range_a04_28d_distance/history_d1.py'
checks = []


def check(name, observed, expected):
    print(name, "observed=", repr(observed), "expected=", repr(expected), flush=True)
    if observed != expected:
        raise AssertionError(name)
    checks.append(name)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def pin(label):
    for p, value in (
        (API, '7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281'),
        (HERE / 'nw28h.py', 'e8aa04a768156abd9a469680e262db57670abe0f7e74d5f87a269b2338afd5cc'),
    ):
        check(label + '/' + p.name, digest(p), value)


def example():
    slots = tuple("s%02d" % i for i in range(1, 32))
    poses = ((0., 0., None),) * 21
    grid = tuple((i-20)/10 for i in range(21))
    # These are fictional symbols. Ground truth for the two key sequences and
    # the scalar projection is written separately in the expectations below.
    rows = (
        ('w1', 'recA', 'dayA', ('x', 'y'), 3.),
        ('w10', 'recA', 'dayA', (), None),
        ('w2', 'recB', 'dayB', ('z',), 0.),
        ('窗', 'recC', 'dayB', ('u',), None),
    )
    refs, evals, histories, actions = [], [], [], []
    for key, rec, day, extra, speed in rows:
        # Original roster need not be the slot order.
        pool = extra + slots
        refs.append(H.Ref(key, 'ego', pool, rec, day))
        evals.append(NW.Eval(key, rec, day, ('ego',) + slots, extra, speed))
        others = tuple((x, ((1., 1.),) * 20 + (None,)) for x in pool)
        histories.append(H.Window(key, 'ego', grid, poses, speed, others))
        pairs = tuple((a, b) for b in extra for a in reversed(slots))
        actions.append(H.Menu(key, 'nuPlan_dev', 'Wayformer', len(pool), slots, extra, pairs))
    return dict(c=H.Contract('nuPlan_dev', 'Wayformer', .1, 21, tuple(refs)),
                eval_windows=tuple(evals), windows_index=('w1', 'w2', '窗'),
                history=tuple(histories), menus=tuple(actions), original_order=True,
                same_batch=True, full_pool=True, speed_source='ego_speed_t0_mps')


def changed(seq, i, **one_field):
    assert len(one_field) == 1
    return seq[:i] + (replace(seq[i], **one_field),) + seq[i+1:]


def reject(name, expected, **one):
    assert len(one) == 1
    # Only the exact declared synthetic rejection is expected.
    try:
        NW.adapt(**{**base, **one})
    except H.Invalid as exc:
        observed = str(exc)
    else:
        observed = 'ACCEPTED'
    check(name, observed, expected)


if __name__ == '__main__':
    print("local synthetic NW", sys.version, "check_sha256", digest(Path(__file__)))
    pin('before')
    sys.path[:0] = [str(HERE), str(API.parent)]
    import history_d1 as H
    import nw28h as NW
    check('loaded-history', Path(H.__file__).resolve() == API, True)
    check('loaded-adapter', Path(NW.__file__).resolve() == HERE / 'nw28h.py', True)
    base = example()
    c, es, hs, ms = (base[k] for k in ('c', 'eval_windows', 'history', 'menus'))
    b = NW.adapt(**base)
    check('full', tuple(w.key for w in b.history), ('w1', 'w10', 'w2', '窗'))
    check('index', b.eligible_keys, ('w1', 'w2', '窗'))
    check('no-unknown', b.unknown_keys, ())
    check('scalar', tuple(w.anchor_mps for w in b.history), (3., None, 0., None))
    check('same-inputs', tuple(x is y for x, y in zip(b.inputs(), (c, hs, ms))), (True, True, True))
    check('candidate-mask', (b.history[0].others[0][0], b.history[0].others[0][1][-1]), ('x', None))
    check('physical-order', (b.menus[0].legal[0], b.menus[0].legal[-1]), (('s31', 'x'), ('s01', 'y')))
    check('group', tuple((r.recording, r.vehicle_day) for r in b.contract.ordered),
          (('recA','dayA'), ('recA','dayA'), ('recB','dayB'), ('recC','dayB')))
    unknown = NW.adapt(**{**base, 'menus':changed(ms, 2, legal=None)})
    check('no-proof', (unknown.unknown_keys, unknown.eligible_keys, unknown.menus[2].legal),
          (('w2',), ('w1', '窗'), None))

    reject('ref-repeat','reference-unique',c=replace(c, ordered=changed(c.ordered,1,key='w1')))
    reject('eval-repeat','eval-unique',eval_windows=changed(es,1,window_id='w1'))
    reject('eval-order','eval-order',eval_windows=es[:1]+(es[2],es[1])+es[3:])
    reject('omit-no','full-support',eval_windows=es[:1]+es[2:])
    reject('other-key','key-alignment',eval_windows=changed(es,1,window_id='w11'))
    reject('history-key','key-alignment',history=changed(hs,2,key='w10'))
    reject('menu-key','key-alignment',menus=changed(ms,0,key='w10'))
    reject('index-repeat','index-unique',windows_index=('w1','w1','窗'))
    reject('index-reorder','index-order',windows_index=('w2','w1','窗'))
    reject('index-outside','index-support',windows_index=('w1','w3','窗'))
    reject('index-miss','index-members',windows_index=('w1','窗'))
    reject('index-extra','index-members',windows_index=('w1','w10','w2','窗'))
    reject('no-order','support-proof',original_order=None)
    reject('no-pool','support-proof',full_pool=False)
    reject('other-batch','support-proof',same_batch=False)
    reject('wrong-domain','cell',c=replace(c,domain='WOMD'))
    reject('not-isolated','history-contract',c=replace(c,history_only=False))
    reject('wrong-day','coverage',eval_windows=changed(es,1,vehicle_day='dayB'))
    reject('wrong-recording','coverage',eval_windows=changed(es,1,recording_id='recB'))
    reject('chord','speed-source',speed_source='last_two_points')
    reject('scalar-swap','speed-mismatch',eval_windows=changed(es,0,ego_speed_t0_mps=0.))
    reject('missing-filled','speed-mismatch',history=changed(hs,3,anchor_mps=0.))
    reject('invalid-anchor','ego-anchor',history=changed(hs,0,pose=hs[0].pose[:-1]+(None,)))
    reject('overlap','slot-candidate',eval_windows=changed(es,0,candidate_ids=('x','s01')))
    reject('missing-outside','history-pool-order',history=changed(hs,0,others=hs[0].others[1:]))
    pairs = ms[0].legal
    reject('incomplete','menu-coverage',menus=changed(ms,0,legal=pairs[:-1]))
    reject('repeat-pair','menu-duplicate',menus=changed(ms,0,legal=pairs[:-1]+pairs[:1]))
    reject('wrong-pair','menu-endpoints',menus=changed(ms,0,legal=pairs[:-1]+(('ego','y'),)))
    pin('after')
    print("PASS checks", len(checks), "local fictional fields only")
