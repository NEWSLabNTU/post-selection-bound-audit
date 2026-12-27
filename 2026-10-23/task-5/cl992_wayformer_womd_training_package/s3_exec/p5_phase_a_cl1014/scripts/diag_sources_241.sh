# CL1014 phase A diagnostic, 241 read-only: raw values behind sources_for's refusal for 7e56d643fe08a4ed. Writes nothing.
set -u
export LC_ALL=C
ls -ld /mnt/evo/thsxw/womd_train /mnt/evo/thsxw/womd_train/converted_v2 /mnt/evo/thsxw/womd_train/converted_v2/00008
readlink -f /mnt/evo/thsxw/womd_train/converted_v2/00008
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import json
from pathlib import Path
root = Path('/mnt/evo/thsxw/womd_train/converted_v2')
k = '7e56d643fe08a4ed'
hits = []
for m in sorted(root.glob('*/raw_identity.jsonl')):
    for line in m.read_bytes().splitlines():
        row = json.loads(line)
        if row['scenario_id'] == k:
            hits.append((str(m), row['converted_file']))
print('HITS', len(hits))
for m, cf in hits:
    p = Path(cf)
    print('MANIFEST', m)
    print('CONVERTED_FILE', cf)
    print('PARENT_EQ', p.parent == Path(m).parent, 'SUFFIX', p.suffix, 'EXISTS', p.exists())
    print('RESOLVED', p.resolve(strict=True), 'EQ', p.resolve(strict=True) == p)
PY
