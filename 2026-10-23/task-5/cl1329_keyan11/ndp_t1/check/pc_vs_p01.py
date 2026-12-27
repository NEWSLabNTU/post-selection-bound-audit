"""Which files differ between the PC build pcl04 (the package the PC three-lane runs used) and the p01 package nl04
(deployed on 241)?  Compares the two FILES.json and the two code.json by name and digest.  Named files only."""
import hashlib, json
from pathlib import Path

PORT = Path(__file__).resolve().parents[2] / 'ndp_s5_port'
for name in ('FILES.json', 'code.json'):
    a = (PORT / 'pcl04/code' / name).read_bytes()
    b = (PORT / 'nl04/code' / name).read_bytes()
    x, y = json.loads(a), json.loads(b)
    print('==', name, 'pcl04', len(x), hashlib.sha256(a).hexdigest()[:16], '| nl04', len(y), hashlib.sha256(b).hexdigest()[:16])
    print('  differ', sorted(k for k in x if k in y and x[k] != y[k]))
    print('  only pcl04', sorted(set(x) - set(y)), '| only nl04', sorted(set(y) - set(x)))
