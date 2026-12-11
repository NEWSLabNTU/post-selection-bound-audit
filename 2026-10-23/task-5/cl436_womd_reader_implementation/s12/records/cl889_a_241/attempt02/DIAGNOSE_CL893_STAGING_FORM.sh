set -eu
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 ionice -c2 -n7 "$py" -I -B - <<'PYEOF'
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
T = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
sys.path[:0] = [str(T/'tools/r3')]
from build_a_release import GROUPS, Inventory
b = T/'bindings/final_binding.json'
binding = json.loads(b.read_bytes())
approval = json.loads((T/'bindings/release_approval.json').read_bytes())
assert approval['final_binding'] == {'path':str(b),'sha256':hashlib.sha256(b.read_bytes()).hexdigest()}
assert not (T/'ADMISSION.jsonl').exists() and not (T/'run').exists()
prior = json.loads((T/'release/staging_check.out').read_bytes())
print('prior_status', prior['status'], prior['category'])
counts = Counter(row['group'] for row in binding['inventory'])
print('inventory_groups', json.dumps(counts, sort_keys=True))
print('missing_groups', sorted(GROUPS - counts.keys()))
print('extra_groups', sorted(counts.keys() - GROUPS))
try:
    inv = Inventory(binding)
except ValueError as e:
    print('inventory_structure', str(e))
    for p in map(Path, binding['label_free_roots']):
        if p.resolve() != p:
            print('aliased_root_group', [row['group'] for row in binding['inventory']
                                         if str(p) == str(Path(row['path']).parent)][:1])
    raise SystemExit(0)
cfg_record = binding['config']
cfg_path = inv.require(cfg_record['path'], cfg_record['sha256'])
assert hashlib.sha256(cfg_path.read_bytes()).hexdigest() == cfg_record['sha256']
cfg = json.loads(cfg_path.read_bytes())
paths = [
    ('cache', Path(cfg['cache']['dir'])/'WINDOWS.jsonl', cfg['cache']['index_sha256']),
    ('stage0', Path(cfg['formal_root'])/cfg['stage0'][0], cfg['stage0'][1]),
]
for s, item in cfg['ledgers'].items():
    for name, k in (('HEADER.json','header_sha256'),('INDEX.json','index_sha256'),
                    ('ACTION_IDENTITIES.jsonl','identities_sha256')):
        paths.append(('original_'+s[-2:], Path(item['dir'])/name, item[k]))
for group, path, wanted in paths:
    got = inv.leaves.get(path)
    print(group, path.name, 'inventory_identity=' + str(got == (wanted, group)).lower(),
          'listed_group=' + str(got[1] if got else 'absent'))
print('inventory_structure pass')
PYEOF
