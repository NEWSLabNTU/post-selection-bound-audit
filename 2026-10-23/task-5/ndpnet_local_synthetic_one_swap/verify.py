"""Single in-memory synthetic scene. No arguments, file readers, model or device API."""
import math
from dataclasses import dataclass, replace


SLOTS = (102, 109, 115, 124, 131, 143, 152, 163, 174, 183, 195, 208, 219, 233)
CANDIDATES = (305, 407)
SDC, A, B = 160, 143, 407
# Hand-enumerated oracle, independent of edit().
EXPECTED = {
    'native': SLOTS,
    'swap': (102,109,115,124,131,152,163,174,183,195,208,219,233,407),
    'delete': (102,109,115,124,131,152,163,174,183,195,208,219,233),
    'order': (102,109,115,124,131,152,163,174,183,195,208,219,233,143),
}
WORLD_TRUTH = tuple((100, -30 + t) for t in range(1, 31))
FUTURE_VALID = (True,) * 30
FRAME = tuple(range(21, 51))
ROAD = ((99, -34), (101, 45))
SIGNALS = tuple(int(f >= 15) for f in range(21))
DEFAULT_TARGETS = (102,)


def original(track):
    history = []
    for f in range(21):
        xy = (100, -50 + f) if track == SDC else (track + f / 10, track / 10 - f)
        valid = track == SDC or f == 20 or (track + f) % 7 != 0
        history.append((f, xy, valid))
    return tuple(history)


BANK = {track: original(track) for track in (*SLOTS, *CANDIDATES, SDC)}


def edit(slots, action, outgoing=A, incoming=B):
    if action == 'native':
        return slots
    index = slots.index(outgoing)
    kept = slots[:index] + slots[index + 1:]
    if action == 'delete':
        return kept
    if action == 'order':
        return kept + (outgoing,)
    if action == 'swap' and incoming in CANDIDATES and incoming not in slots:
        return kept + (incoming,)
    raise ValueError(action)


@dataclass(frozen=True)
class Input:
    slots: tuple
    ids: tuple
    slot_rows: tuple
    histories: tuple
    road: tuple
    signals: tuple
    anchor: tuple


def adapt(slots):
    # Pack by stable track ID; context order is an explicit, separate index.
    ids = tuple(sorted((*slots, SDC)))
    return Input(slots, ids, tuple(ids.index(i) for i in slots),
                 tuple(BANK[i][10:21] for i in ids), ROAD, SIGNALS[10:21],
                 (*BANK[SDC][20][1], math.pi / 2))


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError((label, actual, expected))


def contract(action, x):
    expected = EXPECTED[action]
    check('occupancy', len(x.slots), len(expected))
    check('removed', set(SLOTS) - set(x.slots), {A} if action in ('swap','delete') else set())
    check('inserted', set(x.slots) - set(SLOTS), {B} if action == 'swap' else set())
    check('slot order', x.slots, expected)
    check('row roster', x.ids, tuple(sorted((*expected, SDC))))
    check('slot to row', tuple(x.ids[r] for r in x.slot_rows), expected)
    check('history and validity', x.histories, tuple(BANK[i][10:21] for i in x.ids))
    check('common info', (x.road, x.signals, x.anchor),
          (ROAD, SIGNALS[10:21], (100, -30, math.pi/2)))


# The trajectory head below is a hand-built scoring fixture. Every non-SDC row
# is a decoy. Future steps 31..80 deliberately carry very large errors.
PROBS = {'native': (.55,.15,.1,.1,.05,.05), 'swap': (.15,.55,.1,.1,.05,.05),
         'delete': (.1,.1,.35,.35,.05,.05), 'order': (.05,.1,.1,.1,.55,.1)}
ERROR = {'native': (3,4), 'swap': (0,1), 'delete': (6,8), 'order': (0,0)}
HAND_MODE = {'native': 0, 'swap': 1, 'delete': 2, 'order': 4}


def stub(x, action):
    rows = []
    for track in x.ids:
        modes = []
        for m in range(6):
            traj = []
            for t in range(1,81):
                dx, dy = ERROR[action] if m == HAND_MODE[action] else (0,0)
                if action == 'order' and m == 4 and t == 30:
                    dy = 3
                if t > 30 or track != SDC:
                    dx += 1000
                traj.append((t + dx, dy))
            modes.append(tuple(traj))
        rows.append((modes, PROBS[action]))
    return rows


def to_world(point, anchor):
    u,v = point
    x,y,theta = anchor
    return (x + math.cos(theta)*u - math.sin(theta)*v,
            y + math.sin(theta)*u + math.cos(theta)*v)


def score(x, outputs, frames, truth, valid):
    check('eligible frames', (tuple(frames), tuple(valid)), (tuple(range(21,51)), (True,)*30))
    row = x.ids.index(SDC)
    modes, prob = outputs[row]
    mode = max(range(len(prob)), key=prob.__getitem__)
    points = [to_world(modes[mode][f-21], x.anchor) for f in frames]
    ade = 1000 * math.fsum(math.dist(p,q) for p,q in zip(points, truth)) / len(frames)
    return row, mode, points, ade


def reject(label, action, x, expected_rule):
    try:
        contract(action, x)
    except AssertionError as err:
        rule, actual, expected = err.args[0]
        check('negative case rejection reason', rule, expected_rule)
        print('EXPECTED_REJECT', label, 'rule=', rule, 'observed=', actual, 'expected=', expected)
        return
    raise AssertionError(('accepted violation',label))


def main():
    # Hand oracle: (3,4) -> 5 m; (0,1) -> 1 m; (6,8) -> 10 m.
    # Order: 29 zero errors, then 3 m, so 100 mm.
    hand = {'native': (7,0,5000,0), 'swap': (6,1,1000,4000),
            'delete': (6,2,10000,-5000), 'order': (7,4,100,4900)}
    first_last = {'native': ((96,-26),(96,3)), 'swap': ((99,-29),(99,0)),
                  'delete': ((92,-23),(92,6)), 'order': ((100,-29),(97,0))}
    print('SCENE SDC', SDC, 'targets', DEFAULT_TARGETS, 'outside ranked', CANDIDATES,
          'remove', A, 'insert', B, 'requested slot (1-based)', SLOTS.index(A)+1)
    native = None
    for action in hand:
        x = adapt(edit(SLOTS,action))
        contract(action,x)
        row, mode, points, ade = score(x,stub(x,action),FRAME,WORLD_TRUTH,FUTURE_VALID)
        if native is None:
            native = ade
        gain = native - ade
        r,m,j,g = hand[action]
        check('ego row and mode', (row,mode), (r,m))
        for value, target in ((ade,j),(gain,g)):
            check('mm within 1e-8', abs(value-target) < 1e-8, True)
        for point, target in zip((points[0],points[-1]),first_last[action]):
            check('world xy within 1e-10 m', math.dist(point,target) < 1e-10, True)
        print('PASS',action,'expected slots',EXPECTED[action],'observed',x.slots,
              'nodes',x.ids,'slot rows',x.slot_rows, 'removed',sorted(set(SLOTS)-set(x.slots)),
              'added',sorted(set(x.slots)-set(SLOTS)), 'expected(row,mode,J,gain)',hand[action],
              'observed',(row,mode,ade,gain),'first/last',points[0],points[-1],
              'history 10..20 ; score 21..50 (30 valid) ; history/validity/map/signal/anchor MATCH')
    reject('wrong candidate','swap',adapt(edit(SLOTS,'swap',incoming=305)),'inserted')
    wrong_slot = tuple(B if i == A else i for i in SLOTS)
    reject('in-place replacement','swap',adapt(wrong_slot),'slot order')
    reject('delete refilled','delete',adapt(edit(SLOTS,'swap',incoming=305)),'occupancy')
    print('RESULT: PASS (in-memory adapter + scoring fixture only)')


if __name__ == '__main__':
    main()
