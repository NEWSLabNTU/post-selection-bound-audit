"""Members of the joint step, and the sealed records of the seeds, between two made-up reads with the same labels."""
import json, sys
from hashlib import sha256
from pathlib import Path
root = Path(sys.argv[1])
def members(t):
    d, = (root / t / 'grow_1/root/joint').iterdir()
    return {p.name: sha256(p.read_bytes()).hexdigest() for p in d.iterdir()}, d
def sealed(t):
    return {p.name: sha256(p.read_bytes()).hexdigest() for q in (root / t / 'grow_1/root').glob('records_*') for p in q.rglob('*') if p.is_file()}
now, _ = members('r_now')
for t in ('r_opt', 'r_opt_bad'):
    m, d = members(t)
    print(t, {k: ('same' if v == m.get(k) else 'DIFFERENT') for k, v in now.items()})
s = sealed('r_now')
for t in ('r_opt', 'r_opt_bad', 'r_now_bad'):
    x = sealed(t)
    print(t, 'sealed files', len(s), len(x), 'different', sorted(k for k in s if s[k] != x.get(k)))
j, = sorted((root / 'r_opt_bad/grow_1/root/admin').glob('JOINT_step_*.json'))
q = json.loads(j.read_bytes())
print('opt_bad status', q['status'], q['note'], '|', q['out'][:900])
print((members('r_opt_bad')[1] / 'MTR_F_EXIT.json').read_text('utf-8')[:300])
