import json, sys
from pathlib import Path
a = Path(sys.argv[1]) / 'root/admin'
for p in sorted(a.glob('JOINT_step_*.json')):
    x = json.loads(p.read_bytes()); print(p.name, x['status'], x['note'], x['acceptance']); print('\n'.join(w for w in x['out'].splitlines() if not w.startswith('HELD')))
    print(Path(x['folder'], 'MTR_F_EXIT.json').read_text('utf-8')[:1500])
