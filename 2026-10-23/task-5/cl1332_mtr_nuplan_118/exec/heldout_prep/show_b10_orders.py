"""Print the shape of the Wayformer order-check list (label-free): scopes, windows, actions, orders."""
import json, hashlib
from pathlib import Path
T5 = Path('D:/Codex/2026-10-23/task-5')
p = T5 / 'cl807_wayformer_noise_production/records/package_s07_gates_r1/B10_ORDERS.json'
raw = p.read_bytes()
print(hashlib.sha256(raw).hexdigest(), len(raw))
d = json.loads(raw)
for scope, v in d.items():
    if not isinstance(v, dict):
        print(scope, str(v)[:200]); continue
    acts = v.get('actions', {})
    print(scope, 'windows', len(acts), 'actions', sum(len(x) for x in acts.values()), 'orders', len(v.get('orders', {})))
    for w, q in list(acts.items())[:4]:
        print('  ', w[:12], q[:12], len(q))
