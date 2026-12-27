"""Scenarios of the live test. Usage: plan_live.py <out folder> <number of base scenarios> <variants with the two per scenario>"""
import copy
import json
import random
import sys
from pathlib import Path

from lib import BOTH, REG, THREE

R = random.Random(20261226)
PLAIN = dict(other=8, two=4, twoother=2, late=5, lateother=2, late2=3, never=4, dmg=3, gone=1, unread=1)
ANA = dict(PLAIN, bad=8, badever=4)
TWO = ('ok', 'other', 'two', 'twoother', 'late', 'lateother', 'late2', 'never', 'dmg', 'dmghead', 'gone', 'unread', 'otherdmg')


def draw(table, p):
    return 'ok' if R.random() < p else R.choices(list(table), list(table.values()))[0]


def scenario():
    p, n = R.choice((.98, .95, .9, .8)), R.choices((1, 2, 3, 4), (3, 6, 5, 2))[0]
    attempts = []
    for k in range(n):
        end = R.choices(('early', 'fit', 'after', 'C', 'ok'), (1, 1, 4, 5, 4) if k < n - 1 else (1, 1, 1, 3, 9))[0]
        arms = {a: draw(dict(other=6, dmg=2) if a == 'F' else ANA if a in THREE else PLAIN, p if a != 'F_decision' else .6 * p + .2) for a in REG}
        attempts.append(dict(end=end, arms={a: c for a, c in arms.items() if c != 'ok'}, C={a: c for a, c in (('C_product', draw(PLAIN, p)), ('C_profile', draw(ANA, p))) if c != 'ok'}))
    orders = dict(C_failed=['stage'] * R.randrange(0, 4), F_differs=['accept'] if R.random() < .8 else ['end'], stage_failed=['stage'] * 3 + ['end'], records_open=['finish'] * R.randrange(0, 2) + R.choice((['accept'], ['accept'], ['end'])),
                  acceptance_refused=R.choice((['accept'], ['accept'], ['check', 'accept'], ['end'])))
    later = []
    if R.random() < .3:
        later = [[R.randrange(1, n + 1), R.choice(REG[2:]), R.choice(('dmg', 'gone', 'dmghead', 'unread'))]]
    return dict(gate='f' if R.random() < .04 else 'p', spare=R.random() < .4, attempts=attempts, orders=orders, die=R.choice((0, 0, 0, 1, 1, 2, 2, 3, 4)), rc=R.choices(([], [1], [-1], [-1, 1]), (8, 1, 1, 1))[0], later=later,
                finish_breaks=R.choices(([], [1], [1, 2]), (8, 1, 1))[0], unlisted=R.choices((0, 1, 2, 3, 5), (20, 1, 1, 1, 1))[0])


out, n, m = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
basis = [dict(scenario(), id='l%05d' % i) for i in range(n)]
two = []
for s in basis:
    for j in range(m):
        x = copy.deepcopy(s)
        conds = []
        for a in x['attempts']:
            c = {arm: R.choice(TWO) if R.random() < .7 else 'ok' for arm in BOTH}
            a['arms'].update(c)
            conds.append(c)
        if R.random() < .5:
            x['later'] = x['later'] + [[R.randrange(1, len(x['attempts']) + 1), R.choice(BOTH), R.choice(('dmg', 'gone', 'dmghead', 'unread'))]]
        two.append(dict(x, id='%s+%d' % (s['id'], j), of=s['id'], two=conds))
out.mkdir()
for name, rows in (('base', basis), ('two', two)):
    with open(out / (name + '.jsonl'), 'w', newline='\n') as f:
        for x in rows:
            f.write(json.dumps(x, sort_keys=True) + '\n')
    print(name, len(rows))
