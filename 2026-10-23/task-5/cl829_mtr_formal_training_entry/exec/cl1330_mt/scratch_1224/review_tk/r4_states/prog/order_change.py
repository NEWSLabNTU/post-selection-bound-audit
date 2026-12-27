"""A closing asks (C is open), a person gives the order with the digest it named, and before the line is given again something changes on the disk. Usage: order_change.py <V|W> <new world folder>"""
import sys
from pathlib import Path

import lib
from closing import Closing
from lib import REG, SEED, wire

version, where = sys.argv[1], Path(sys.argv[2]).resolve()
w = Closing(where, lib.load(version), False)
for states in ('none', 'first'):
    for arm, how in ((None, None), ('F_gain', 'dmg'), ('F_gain', 'unread'), ('F_gain', 'gone'), ('F_pick', 'dmg'), ('F_decision', 'dmg')):
        if version == 'V' and arm in lib.BOTH:
            continue
        arms = dict({a: 'ok' for a in REG}, **({} if version == 'V' else {a: 'ok' for a in lib.BOTH}))
        state = dict(gate='p', spare='none', unl=False, rc=None, states=states, stages=[dict(arms=arms, C=dict(C='unsealed'), fin='main', made=False)])
        w.put(state)
        one = w.once()
        hold = [x['hold'] for x in w.said if 'hold' in x][-1]
        w.slots.write(w.r.orders / ('ORDER_%d_close.json' % SEED), wire(dict(seed=SEED, hold=hold, action='accept', by='test')))
        if arm:
            p, rel = w.records() / 'stage_01' / arm, 'main/stage_01/' + arm
            b = w.now[rel]
            w.slots.back(p)
            if how == 'dmg':
                b = lib.damaged(b, 'body')
                w.slots.write(p, b)
                w.now[rel] = b
            elif how == 'unread':
                w.slots.folder(p)
                w.now[rel] = None
            else:
                del w.now[rel]
            w.whole = {k: v if k[1] != arm else False for k, v in w.whole.items()}
        two = w.once()
        ask = [{k: v for k, v in x.items() if k in ('open', 'changed', 'differs', 'rc', 'state')} for x in w.said if 'hold' in x]
        print('%-6s STATE before: %-5s then %-10s %-6s | first %s | second %s, handed over %s, asked again %s' % (version, states, arm, how, one, two, w.r.path('HANDED', SEED).exists(), ask))
