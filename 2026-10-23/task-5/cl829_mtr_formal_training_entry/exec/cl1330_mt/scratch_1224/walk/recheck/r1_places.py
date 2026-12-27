import json, re
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
d = json.loads((F / 'RELEASE_DRAFT_MTR_WOMD_20261224.json').read_bytes())
out = []
def walk(x, at):
    if isinstance(x, dict):
        for k, v in x.items():
            walk(v, at + [k])
    elif isinstance(x, list):
        for i, v in enumerate(x):
            walk(v, at + [str(i)])
    elif isinstance(x, str) and x.startswith('/'):
        out.append((x, '/'.join(at)))
walk(d, [])
top = {}
for p, a in out:
    q = p.split('/')
    k = '/'.join(q[:4]) if q[1] == 'home' else '/'.join(q[:5])
    top.setdefault(k, []).append((p, a))
for k in sorted(top):
    print(k)
    for p, a in sorted(top[k]):
        print('     ', p, '<-', a)
print(d['poll_seconds'], d['inputs'].keys(), d['science'])
print(json.dumps(d['labels'], indent=1))
