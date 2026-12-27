"""Findings 7 and 15. The counts of F_projection, the time cells of F_profile and four of the six ratios of item 12a of the made-up seed of toy16c,
worked out once more with plain loops from the made-up predictions and the made-up truth, by none of the registered functions."""
import io
import json
import os
import sys
from pathlib import Path

for k in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[k] = '1'
import numpy as np

R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
sys.path[:0] = [str(R / 'code'), str(R / 'rehearsal')]
import generated41

here = Path(__file__).resolve().parent
g = generated41.Generated(**json.loads((here / 'set60/generated.json').read_text()))
parts = g.entries()
head = lambda arm: json.loads((here / 'out60/20261006' / arm).read_bytes().split(b'\n', 1)[0])
truth = np.load(io.BytesIO(g.get(parts['labels']['seeds']['20261006']['truth']['path'], parts['labels']['seeds']['20261006']['truth']['sha256'])))['y']
root = Path(parts['ledgers']['20261006']['F']['root'])
dist = lambda a, b: 1000 * np.sqrt(((a - b) ** 2).sum(-1))
names = ('loss_hits', 'losses', 'certified', 'actions', 'agreement_hits')
tally = {k: dict.fromkeys(names, 0) for k in ('primary', 'switch', 'stay', 'top1')}
moved = entered = left = 0
err = {(l, t): [] for l in ('mean64', 'top1') for t in (10, 20, 30)}
true, sign, turn = ({k: [] for k in ('swap', 'native')} for _ in range(3))


def count(to, D, G, B):
    to['losses'] += D < -1
    to['loss_hits'] += D < -1 and G < 0
    if abs(D) > 1:
        to['actions'] += 1
        to['certified'] += G < 0 or G > B
        to['agreement_hits'] += (G > 0) - (G < 0) == (D > 0) - (D < 0)


def projected(e, step):
    """Minus the mean over the frames of the step along the direction of the error, mm; and the bound of the rest."""
    s = b = 0.
    for a, d in zip(e, step):
        r, q = np.hypot(*a), np.hypot(*d)
        s -= (d @ a) / r if r else 0.
        b += min(q * q / (2 * r), 2 * q) if r else 2 * q
    return 1000 * s / 30, 1000 * b / 30


for i, line in enumerate((json.loads(x) for x in (root / 'LEDGER.jsonl').read_text().splitlines())):
    z = np.load(io.BytesIO(g.get(root / line['file'], line['sha256'])))
    q, p, kept, kind = z['traj'].astype(float), z['probs'].astype(float), z['kept_ids'], z['a_type']
    y, k = truth[i], int((kind == 1).sum())
    one = [int(np.argmax(x)) for x in p]
    best = []
    for a in range(1 + k):
        ade = {int(j): dist(q[a, j], y).mean() for j in kept[a]}
        low = min(ade.values())
        best.append(min(j for j, v in ade.items() if v == low))
    for a in range(1, 1 + k):
        for label, pick in (('primary', best), ('top1', one)):
            x0, x = q[0, pick[0]], q[a, pick[a]]
            D = dist(x0, y).mean() - dist(x, y).mean()
            G, B = projected(x0 - y, x - x0)
            count(tally[label], D, G, B)
            if label == 'primary':
                count(tally['switch' if pick[a] != pick[0] else 'stay'], D, G, B)
        moved += best[a] != best[0]
        entered += best[a] not in kept[0]
        left += best[0] not in kept[a]
    s0 = q[0, one[0]]
    for t in (10, 20, 30):
        err['mean64', t].append(sum(p[0, j] * q[0, j, t - 1, 0] for j in range(64)) - y[t - 1, 0])
        err['top1', t].append(s0[t - 1, 0] - y[t - 1, 0])
    e = s0 - y
    swaps = np.array([q[a, one[a]] for a in range(1 + k, len(q))]).reshape(-1, 30, 2)
    for out, targets in ((true, [y]), (sign, [s0 + e]), (turn, [s0 - np.column_stack([-e[:, 1], e[:, 0]]), s0 - np.column_stack([e[:, 1], -e[:, 0]])])):
        h, n = [], []
        for t in targets:
            j0 = dist(s0, t).mean()
            h.append(max([0.] + [j0 - v for v in dist(swaps, t).mean(-1)]))
            n.append(max(0., j0 - min(dist(q[0, j], t).mean() for j in kept[0])))
        out['swap'].append(np.mean(h))
        out['native'].append(np.mean(n))
d = head('F_projection')['document']
point, raw = d['point'], d['raw_id']
for k, mine in tally.items():
    c = point['primary'] if k == 'primary' else point['variants'][k]
    mine = {a: int(b) for a, b in mine.items()}
    print('projection %-8s by hand %s | the record has the same counts: %s' % (k, mine, all(c[a] == mine[a] for a in names)))
print('raw IDs by hand', dict(switched=int(moved), entered=int(entered), left=int(left)), '| record', {k: raw[k]['actions'] for k in ('switched', 'entered', 'left')})
cells = head('F_profile')['document']['cells']
print('item 12b, all windows, largest distance of the mean from the record, m: %.1e' % max(abs(np.mean(v) - cells['%s_%d_all' % k]['mean_m']) for k, v in err.items()))
r = head('F_product')['item_12a']
for m in ('swap', 'native'):
    for name, x in (('sign', sign), ('rot', turn)):
        print('item 12a %-11s by hand %.12f | record %.12f' % (m + '|' + name, np.mean(x[m]) / np.mean(true[m]), r[m + '|' + name]['point']))
