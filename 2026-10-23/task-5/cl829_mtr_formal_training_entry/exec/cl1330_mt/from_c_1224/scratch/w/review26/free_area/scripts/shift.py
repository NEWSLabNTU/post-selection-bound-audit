"""S0 of F to S0 of C from the raw shards with plain numpy, by window id, against the receipts of t1/pass_01."""
import json, sys, statistics
from pathlib import Path
import numpy as np
A = Path(__file__).resolve().parents[1]
D = A.parents[1] / 'run41/v2/varied_ppp'
parts = json.loads((D / 'parts.json').read_bytes())
for s in ('20261006', '20261007', '20261008'):
    s0 = {}
    for arm in 'FC':
        root = Path(parts['ledgers'][s][arm]['root'])
        for row in map(json.loads, (root / 'LEDGER.jsonl').read_text().splitlines()):
            z = np.load(root / row['file'])
            assert (z['a_type'][0], z['o_slot'][0], z['i_index'][0]) == (0, -1, -1), (z['a_type'][0], z['o_slot'][0], z['i_index'][0])
            s0[arm, row['window_id']] = z['traj'][0, z['probs'][0].argmax()].astype(np.float64)
    ids = [k for a, k in s0 if a == 'F']
    d = [1000 * float(np.mean([np.hypot(*(s0['F', k][t] - s0['C', k][t])) for t in range(30)])) for k in ids]
    x = json.loads((A / ('t1/pass_01/root/admin/PRELABEL_%s.json' % s)).read_bytes())['S0_F_to_C_mm']
    print(s, len(ids), s0['F', ids[0]].shape, 'mean', sum(d) / len(d) - x['mean'], 'median', statistics.median(d) - x['median'], 'largest', max(d) - x['largest'], x)
