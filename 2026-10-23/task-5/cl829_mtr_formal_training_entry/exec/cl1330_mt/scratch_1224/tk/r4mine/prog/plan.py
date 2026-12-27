"""The states of the closing test, one JSON line each: base states (without the two) and, below each of some, the same with the two in some condition.
Usage: plan.py <out folder> <scale>      deterministic"""
import copy
import itertools
import json
import random
import sys
from pathlib import Path

import lib
from closing import VARIANTS
from lib import REG, THREE

R = random.Random(20261225)
NATURAL = ('never', 'absent', 'ok', 'other', 'two', 'twoother', 'late', 'lateother', 'dmg', 'otherdmg', 'dmghead', 'unread', 'twodmg', 'latedmg', 'unlogged', 'unlother', 'gone', 'unsealed')
BYHAND = ('swap', 'dupe')
PLAIN = dict(ok=0, other=8, two=5, twoother=3, late=5, lateother=2, absent=6, dmg=4, dmghead=1, unread=1, unlogged=4, unlother=1, gone=3, never=3, unsealed=1)
FJ = dict(ok=0, other=5, dmg=2, unlogged=2, gone=1, unread=1)
PROD = dict(ok=0, other=4, two=5, late=5, absent=4, dmg=2, unlogged=3, gone=1, never=2)
ANA = dict(PLAIN, bad=8, badlate=6)
CS = [dict(C='unsealed')] * 5 + [dict()] * 2 + [dict(C='ok')] + [dict(C='ok', C_product='ok', C_profile='ok')] * 8 + [
    dict(C='ok', C_product='ok', C_profile='bad'), dict(C='ok', C_product='ok', C_profile='badlate'), dict(C='ok', C_product='absent', C_profile='ok'), dict(C='dmg', C_product='ok', C_profile='ok'),
    dict(C='ok', C_product='dmg', C_profile='ok'), dict(C='unlogged', C_product='ok', C_profile='ok'), dict(C='ok', C_product='unlogged'), dict(C='ok', C_product='late', C_profile='ok'), dict(C='ok', C_product='two', C_profile='two'),
    dict(C='other', C_product='ok', C_profile='ok'), dict(C='gone', C_product='ok', C_profile='ok')]


def draw(table, p):
    if R.random() < p:
        return 'ok'
    k = [a for a in table if a != 'ok']
    return R.choices(k, [table[a] for a in k])[0]


def random_base():
    p = R.choice((.97, .9, .75, .55))
    gate = 'f' if R.random() < .06 else 'p'
    stages = []
    for _ in range(R.choices((1, 2, 3), (3, 6, 2))[0]):
        arms = {}
        for a in REG:
            arms[a] = draw(FJ if a == 'F' else PROD if a == 'F_product' else ANA if a in THREE else PLAIN, .5 * p if a == 'F_decision' else p)
        if R.random() < .06:                             # broke off early: a run of records at the end is not there
            for a in REG[R.randrange(1, len(REG)):]:
                arms[a] = 'never'
        stages.append(dict(arms=arms, C={} if gate == 'f' else dict(R.choice(CS)), fin=R.choice(('main', 'spare')), made=R.random() < .4))
    spare = R.choices(('none', 'there', 'gone'), (3, 2, 2))[0]
    if spare == 'none':
        for s in stages:
            s['fin'] = 'main'
    return dict(gate=gate, spare=spare, stages=stages, states=R.choice(VARIANTS), unl=R.random() < .3, rc=-1 if R.random() < .02 else None)


def with_two(state, conds):
    s = copy.deepcopy(state)
    for st, c in zip(s['stages'], conds):
        st['arms'].update({a: k for a, k in c.items() if k != 'never'})
    return s


def may(stage, hand=False):
    """The conditions the two can be in there: _3 in the finish folder only where that stage has one."""
    fin = stage['made'] or any('late' in v for v in list(stage['arms'].values()) + list(stage['C'].values()))
    return [k for k in NATURAL + BYHAND * hand if fin or 'late' not in k and k != 'dupe']


out, scale = Path(sys.argv[1]), float(sys.argv[2])
n = lambda k: max(1, int(k * scale))
base, two = [], []
# 1  every combination of a few conditions in two stages
grid = list(itertools.product(itertools.product(('ok', 'absent', 'other', 'dmg', 'unlogged', 'two'), repeat=2), itertools.product(('ok', 'other', 'absent', 'dmg'), repeat=2),
                              itertools.product((dict(C='unsealed'), dict(C='ok'), dict(C='ok', C_product='ok', C_profile='ok')), repeat=2), ('none', 'first', 'last', 'both', 'bothcut')))
kept = sorted(R.sample(range(len(grid)), n(len(grid) * .3)))        # in the order of the grid: neighbours share most files
for i, (d, s, c, v) in ((i, grid[i]) for i in kept):
    base.append(dict(id='g%05d' % i, gate='p', spare='none', unl=False, rc=None, states=v,
                     stages=[dict(arms=dict({a: 'ok' for a in REG}, F_decision=d[k], F_statistics=s[k]), C=c[k], fin='main', made=False) for k in (0, 1)]))
# 2  drawn at random over all records, one to three stages, finish folders, a spare disk
for i in range(n(8000)):
    base.append(dict(random_base(), id='r%05d' % i))
# 3  the two at random on a part of all base states
some = [base[i] for i in sorted(R.sample(range(len(base)), n(4000)))]
for s in some:
    for j in range(5):
        hand = j == 4 and R.random() < .3
        c = [{a: R.choice(may(st, hand)) for a in lib.BOTH} for st in s['stages']]
        two.append(dict(with_two(s, c), id='%s+%d' % (s['id'], j), of=s['id'], two=c))
# 4  every pair of conditions of F_gain in two stages, on base states in which something is decided
OK = {a: 'ok' for a in REG}
ALLC = dict(C='ok', C_product='ok', C_profile='ok')
key = []
for a1, c1, a2, c2 in ((OK, dict(C='unsealed'), OK, ALLC), (OK, {}, OK, ALLC), (OK, dict(C='unsealed'), dict(OK, F_statistics='other'), ALLC), (OK, dict(C='unsealed'), dict(OK, F_decision='other'), ALLC),
                       (OK, dict(C='unsealed'), dict(OK, F_decision='absent'), ALLC), (dict(OK, F_acted='absent'), dict(C='unsealed'), OK, ALLC), (dict(OK, F_endpoint='bad'), dict(C='unsealed'), dict(OK, F_endpoint='badlate'), ALLC),
                       (OK, {}, dict(OK, F_acted='never', F_endpoint='never'), {}), (dict(OK, F_product='never', F_statistics='never'), {}, OK, ALLC), (OK, ALLC, dict(OK, F_statistics='other'), {})):
    for v in ('none', 'first', 'both', 'bothcut'):
        key.append(dict(id='k%02d' % len(key), gate='p', spare='none', unl=False, rc=None, states=v, stages=[dict(arms=dict(a1), C=dict(c1), fin='main', made=True), dict(arms=dict(a2), C=dict(c2), fin='main', made=True)]))
base += key
pick = [('ok', 'ok'), ('other', 'ok'), ('dmg', 'gone')]
for s in key:
    pairs = list(itertools.product(NATURAL + BYHAND, repeat=2))
    for j, g in enumerate(pairs if scale >= 1 else R.sample(pairs, 12)):
        for q, p in [R.choice(list(enumerate(pick)))]:
            c = [dict(F_gain=g[k], F_pick=p[k]) for k in (0, 1)]
            two.append(dict(with_two(s, c), id='%s+%03d.%d' % (s['id'], j, q), of=s['id'], two=c))
out.mkdir()
for name, rows in (('base', base), ('two', two)):
    with open(out / (name + '.jsonl'), 'w', newline='\n') as f:
        for x in rows:
            f.write(json.dumps(x, sort_keys=True) + '\n')
    print(name, len(rows))
