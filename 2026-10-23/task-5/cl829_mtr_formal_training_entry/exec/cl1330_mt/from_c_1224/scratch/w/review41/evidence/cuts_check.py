"""History cuts of the made-up set for the roster and for the whole stage list. Reads only."""
import json, sys
from pathlib import Path
import numpy as np
W = Path(__file__).resolve().parent
sys.path.insert(0, str(W / 'snap/first_read_parent/code'))
import ledger41
from fit29 import items18_k31
V = W.parents[1] / 'run41/v2'
for g in ('ppp', 'prp', 'rrr'):
    x = json.loads((V / ('varied_' + g) / 'parts.json').read_bytes())['inputs']
    stage = [json.loads(l) for l in Path(x['stage']['path']).read_bytes().splitlines()]
    ids = {w['meta']['window_id'] for w in json.loads(Path(x['input']['path']).read_bytes())['windows']}
    values = lambda rows: [o['history_valid_frames'] for r in rows for k in ('context', 'outside') for o in r[k]]
    a, b = values(r for r in stage if r['scenario_id'] in ids), values(stage)
    print(g, 'scenes', len(stage), 'roster', len(ids), 'objects', len(a), len(b), 'cuts roster', np.quantile(a, [1/3, 2/3]), 'cuts whole list', np.quantile(b, [1/3, 2/3]), 'values', sorted(set(a)), 'outside the roster', sorted(set(values(r for r in stage if r['scenario_id'] not in ids))))
