"""On made-up ledgers: the rows against the shards opened by numpy alone, and a label place that must not be accepted. Usage: test_read_mtr.py <parts.json> <code folder>"""
import copy
import json
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).resolve().parent), sys.argv[2]]
import labels41
import read_mtr
doc, bad = json.loads(Path(sys.argv[1]).read_text('utf-8')), []


def ok(name, seen, want):
    print('ok  ' if seen == want else 'FAIL', name, '| observed', seen, '| expected', want)
    bad.extend([] if seen == want else [name])


seed, notes = 20261006, []
root = Path(doc['ledgers'][str(seed)]['F']['root'])
lines = [json.loads(x) for x in (root / 'LEDGER.jsonl').read_text('utf-8').splitlines()]
n = same = acts = 0
for w, row in zip(read_mtr.windows(doc, seed, said=notes.append), lines):
    with np.load(root / row['file'], allow_pickle=False) as z:
        p, q, k, keys = z['probs'], z['traj'], z['kept_ids'], np.stack([z['a_type'], z['o_slot'], z['i_index']], 1)
    first = [int(np.flatnonzero(x == x.max())[0]) for x in p]
    fits = (w.window == row['window_id'], all(np.array_equal(w.top1[a], q[a, first[a]]) for a in range(len(p))), all(np.array_equal(w.six[a, b], q[a, k[a, b]]) and w.scores[a, b] == p[a, k[a, b]]
            for a in range(0, len(p), 7) for b in range(6)), w.top1.shape[1:] == (30, 2), np.array_equal(w.kind, keys[:, 0]), np.array_equal(w.slot[1:], keys[1:, 1]), np.array_equal(w.entrant, keys[:, 2]),
            int((w.kind == 2).sum()) == int((w.kind == 1).sum()) * len(w.outs))
    n, same, acts = n + 1, same + all(fits), acts + len(p)
ok('windows whose rows are those of the shard', (same, n), (len(lines), len(lines)))
ok('actions', acts, sum(x['n_actions'] for x in lines))
print('     ', notes)
place = Path(sys.argv[1]).parent / 'labels'
shut = dict(copy.deepcopy(doc), labels=dict(closed=[str(place)]))
shut['ledgers'][str(seed)]['F']['root'] = str(place)
try:
    next(read_mtr.windows(shut, seed))
    said = 'accepted'
except labels41.Called as e:
    said = str(e)
ok('a ledger folder that is a label place', said, 'label_source_in_a_label_free_run')
next(read_mtr.windows(dict(doc, labels=dict(closed=[str(place)])), seed))      # the true ledgers, with the label place closed
try:
    open(next(x for x in place.iterdir() if x.is_file()), 'rb')
    said = 'accepted'
except labels41.Called as e:
    said = str(e)
ok('a label file asked for afterwards in the same process', said, 'label_source_in_a_label_free_run')
print('failed', bad)
sys.exit(bool(bad))
