"""1 the two constant-velocity rules: where they differ. 2 the history cuts from the roster and from the whole stage list of the made-up set.
3 how many cells an empty set gives a window, by the objects it has. 4 GB of the ledgers that would move. Reads my copies only."""
import json
import sys
from pathlib import Path
F = Path(__file__).resolve().parent
sys.path[:0] = [str(F / 'c/code')]
import numpy as np
import ledger41
from fit29 import items18_k31, statistics_core as SC
from primary_local import paired_feed

rng = np.random.default_rng(1)
seen_19, other, equal_without_19, n = 0, 0, 0, 20000
for _ in range(n):
    xy = rng.normal(size=(21, 2)).astype(np.float32).astype(float)
    ok = rng.random(21) < rng.choice([.3, .6, .9])
    ok[20] = True
    a, b = (ledger41.RULES[k](xy, ok) for k in ('last_two_valid', 'latest_consecutive_pair'))
    differ = (a is None) != (b is None) or a is not None and not np.array_equal(a, b)
    if ok[19]:
        seen_19 += differ
    elif differ:
        other += 1
    else:
        equal_without_19 += 1
print('of', n, 'random windows: differ although frame 19 is there', seen_19, '| differ without frame 19', other, '| equal without frame 19', equal_without_19)

parts = json.loads((F / 'base/varied_ppp/parts.json').read_bytes())
stage = [json.loads(x) for x in Path(parts['inputs']['stage']['path']).read_text('utf-8').splitlines()]
ids = {w['meta']['window_id'] for w in json.loads(Path(parts['inputs']['input']['path']).read_bytes())['windows']}
print('stage rows', len(stage), 'roster', len(ids), '| cuts of the roster', items18_k31.history_tertile_cuts([r for r in stage if r['scenario_id'] in ids]), '| of all', items18_k31.history_tertile_cuts(stage))

kinds = ('VEHICLE', 'PEDESTRIAN', 'CYCLIST')
obj = lambda n: [dict(track_id='t%d' % i, rank=i + 1, history_valid_frames=5 + i, object_type=kinds[i % 3]) for i in range(n)]
for c, o in ((9, 6), (31, 6), (9, 0), (31, 33)):
    fit = dict(beta=rng.normal(size=o), alpha=rng.normal(size=c)) if o else None
    try:
        a = items18_k31.label_values_formal(SC, dict(context=obj(c), outside=obj(o)), frozenset(), fit, (8., 12.), 0, None, rng.normal(size=c), (2, 1) if o else None, True)
        print('context', c, 'outside', o, 'cells', len(a), 'with a value', sum(v is not None for v in a.values()))
    except Exception as e:
        print('context', c, 'outside', o, type(e).__name__, e)
g = dict(F=55.02, C=55.03, O=2.54, O_CERT=2.54)
print('GB: four ledgers of one seed %.1f, F and C of two seeds %.1f, eight ledgers of two seeds %.1f' % (sum(g.values()), 2 * (g['F'] + g['C']), 2 * sum(g.values())))
