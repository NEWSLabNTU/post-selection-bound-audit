"""Static inspection only; never import or execute the supplied script."""
import ast,hashlib,json
from pathlib import Path
p=Path('C:/Users/12254/Downloads/unitraj_truncation_screen.py')
s=p.read_text(encoding='utf-8');ast.parse(s)
needles={
 'five_class_set':'UNITRAJ = DYNAMIC | {"traffic_cone", "barrier"}',
 'unitraj_count':'"n_past_unitraj": n_uni',
 'three_variants':'("unitraj", "dynamic", "all")',
 'target_budget':'int(n_uni + 1 > k)',
 'sealed_abort':'sealed recordings in anchor file'}
checks={k:v in s for k,v in needles.items()};assert all(checks.values()),checks
out=dict(source=str(p),SHA256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=checks,static_review_only=True,executed=False,deployed=False,remaining_checks=['incomplete history marked ok','lidar channel not constrained','sealed list optional in CLI','real converter parity pending'])
Path('outputs/unitraj_source_review_v1/SCRIPT_REVIEW.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print('New script reviewed; no execution or deployment')
