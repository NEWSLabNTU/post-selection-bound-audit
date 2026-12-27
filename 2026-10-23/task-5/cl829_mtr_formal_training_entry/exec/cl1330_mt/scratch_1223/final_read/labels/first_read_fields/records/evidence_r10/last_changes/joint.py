import copy, itertools, json, sys
from collections import Counter
from pathlib import Path
import numpy as np
import check_extra40 as X
import check_records40 as K
import endpoint40 as P4
from projection39 import C
W = Path(sys.argv[1]); T = W / 't43'
say = lambda *a: print(*a, flush=True)
doc = lambda s, a: K.record((T / s / a).read_bytes())[0]['document']
ids = [r['sid'] for r, _ in K.journal((T / 's06' / 'F').read_bytes(), [], 'F')[1]]
SE = C.SEEDS
good = dict(zip(SE, (doc('s06', 'F_endpoint'), doc('s07', 'F_endpoint'), doc('s08', 'F_endpoint'))))
swapped = C.ids_digest([ids[1], ids[0], *ids[2:]])
say('--- B together()')
def states(d, passed, s):
    d = copy.copy(d)
    if not passed:
        d['cells'] = {k: v for k, v in d['cells'].items() if k in P4.NATIVE}
    yield 'good', d
    yield 'none', None
    yield 'failed', P4.not_run(s, 'made up')
    yield 'other list', {**d, 'order_sha256': swapped}
    yield 'fewer', {**d, 'windows': len(ids) - 1, 'cells': {k: dict(v, support=len(ids) - 1) for k, v in d['cells'].items()}}
    yield 'wrong seed', {**d, 'seed': SE[(SE.index(s) + 1) % 3]}
    yield 'no list stated', {k: v for k, v in d.items() if k != 'order_sha256'}
    yield 'cells gone', {**d, 'cells': {}}
    yield 'replicates short', {**d, 'replicates': d['replicates'][:-1]}
count, wrong = Counter(), []
for k in range(4):
    for passers in itertools.combinations(SE, k):
        for joint in (ids, [ids[1], ids[0], *ids[2:]]):
            for trio in itertools.product(*[list(states(good[s], s in passers, s)) for s in SE]):
                names = [a for a, _ in trio]
                try:
                    x = P4.together({s: d for s, (_, d) in zip(SE, trio)}, joint, passers)
                except Exception as e:
                    wrong.append(('raises ' + type(e).__name__, passers, names)); continue
                f, p, r, st = x['failure'], x['pooled'], x['reason'], x['status']
                same = joint is ids
                cond = [(st == 'complete') == (f is None), (p is None) == (r is not None), st in ('complete', 'failed')]
                bad_any = any(n in ('wrong seed', 'cells gone') for n in names)      # refused before anything is pooled
                pn = [n for s, n in zip(SE, names) if s in passers]
                want_pool = k >= 2 and not bad_any and same and all(n == 'good' for n in pn)
                cond.append((p is not None) == want_pool)
                if k < 2: cond.append(r.startswith('fewer than two'))
                if f and f['category'] == 'window_lists_differ': cond.append(p is None and r.startswith('the passing'))
                if f and k >= 2 and p is None and f['category'] != 'window_lists_differ': cond.append(r == 'no pooled value: ' + f['category'])
                gone = [n in ('none', 'failed') for n in names]
                if any(gone) and not bad_any: cond.append(st == 'failed' and f['category'] in ('seed_record_absent', 'window_lists_differ', 'unexpected_KeyError', 'unexpected_ValueError'))
                count[(st, f and f['category'], p is not None, (r or 'None')[:34])] += 1
                if not all(cond): wrong.append((cond, k, passers, same, names, st, f, r))
for a, b in sorted(count.items(), key=str): say('  ', b, a)
say('against expectation:', len(wrong), wrong[:3])

say('--- C joint folders')
state = lambda f: json.loads((f / 'receipts.json').read_bytes())['handed']
for first, rest in (('s06', ['s07', 's08']), ('s06_flat', ['s07', 's08']), ('s06_still', ['s07', 's08']), ('s06_flat', ['s07_refused', 's08'])):
    fs = [T / x for x in (first, *rest)]
    seeds = [(state(f), [f]) for f in fs]
    files = X.rebuild(seeds, [s for s, (st, _) in zip(SE, seeds) if 'C' in st['receipts']])
    f = W / 'ff10_rev3' / ('joint ' + ' '.join((first, *rest))); f.mkdir()
    for k, b in files.items():
        if k: (f / k).write_bytes(b)
    code, bad, held = X.verdict(f, seeds, files)
    d = json.loads(files[X.N['projection']])
    long_lists = sorted({(k, len(v)) for k, v in X.every(d) if isinstance(v, list) and len(v) > 3})
    say(first, rest, 'exit', code, bad, 'held', len(held), 'lists longer than 3 in the projection:', long_lists, 'reason', d['site']['reason'])
    for how, change in (('flags as marker list', lambda x: x['site'].update(suppressed=x['site']['suppressed'] + ['w%d' % i for i in range(9)])),
                        ('numbers in the list', lambda x: x['site'].update(suppressed=list(range(9)))),
                        ('one reason out', lambda x: x['absent'].pop('fixed6'))):
        y = copy.deepcopy(d); change(y)
        say('     ', how, X.contents('projection', y, set(ids)))
