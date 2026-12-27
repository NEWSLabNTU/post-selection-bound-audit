"""Which made-up 'plain' runs were made by the delivered programs: compares the code list in each run's release with today's list of first_read_final."""
import json, sys
from pathlib import Path
M = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(M / 'first_read_final/code'))
import release41
now = release41.manifest(M / 'first_read_final/code')
for p in sorted((M / 'scratch_1224/w/run41/v2').glob('plain_*')):
    r = p / 'root/admin/RELEASE.json'
    c = json.loads(r.read_bytes()).get('code', {}) if r.exists() else {}
    print(p.name, 'files', len(c), 'the delivered program:', c == now, 'joint', len(list((p / 'root/admin').glob('JOINT_step_*'))) if r.exists() else None, [k for k in now if c.get(k) != now[k]][:4])
