"""which kinds of action the registered order list holds: action number 0 is the native input, 1..k the deletions of the k occupied slots, the rest replacements.  Label-free."""
import hashlib
import json
from pathlib import Path
raw = Path('D:/Codex/2026-10-23/task-5/cl807_wayformer_noise_production/records/package_s07_gates_r1/B10_ORDERS.json').read_bytes()
d = json.loads(raw)['production']
q = [x for v in d['actions'].values() for x in v]
print('ORDER_LIST', hashlib.sha256(raw).hexdigest(), 'windows', len(d['actions']), 'actions', len(q), 'largest action number', max(q), 'same list in every window', len({tuple(v) for v in d['actions'].values()}) == 1, 'native', sum(x == 0 for x in q))
