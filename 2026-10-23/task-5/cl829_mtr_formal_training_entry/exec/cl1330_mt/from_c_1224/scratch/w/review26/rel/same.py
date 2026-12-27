"""receipts of HANDED and the joint files: site_01 (no hooks module) against run41's plain_17 (hooks)."""
import json, hashlib
from pathlib import Path
W = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
A, B = W / 'review26/rel/site_01/root', W / 'run41/v2/plain_17/root'
J = lambda p: json.loads(p.read_bytes())
for s in ('20261006', '20261007', '20261008'):
    a, b = (J(x / 'admin' / ('HANDED_%s.json' % s))['handed'] for x in (A, B))
    print(s, {k: a['receipts'][k] == b['receipts'][k] for k in b['receipts']})
t = lambda x: {p.relative_to(x).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()[:12] for p in sorted((x / 'joint').rglob('*')) if p.is_file()}
a, b = t(A), t(B)
print(len(a), len(b), 'different:', [k for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)])
print(J(A / 'admin/JOINT_step_01.json').get('acceptance'))
