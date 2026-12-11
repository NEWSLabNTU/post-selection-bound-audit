nvidia-smi -L
set -euo pipefail
date -Ins
cd /tmp3/thsxw_cl722_supp06_20261129
/usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path


root = Path.cwd()
assert root == Path('/tmp3/thsxw_cl722_supp06_20261129') and root.resolve(strict=True) == root
new = root / 'relay_supp08_v1'
names = ('0.h5', 'file_list.pkl', 'record_digests.jsonl')
for index in range(1,21):
    label = f'train-s02-batch-{index:04d}'
    if index < 9:
        options = [root / label / 'complete.json']
    else:
        options = [new / f'{label}-a{attempt}' / 'complete.json' for attempt in (1, 2)]
    matches = [p for p in options if p.is_file()]
    if len(matches) != 1:
        print('SUPP10_NUPLAN_LANDED', json.dumps({'batch': label, 'status': 'pending' if not matches else 'ambiguous'}, sort_keys=True))
        continue
    p = matches[0]
    assert p.resolve(strict=True) == p
    raw = p.read_bytes()
    doc = json.loads(raw)
    facts = doc['files']
    assert set(facts) == set(names)
    paths = {name: str(p.parent / name) for name in names} if index < 9 else doc['paths']
    assert set(paths) == set(names)
    for name in names:
        final = Path(paths[name])
        assert final.parent == p.parent and final.resolve(strict=True) == final and final.is_file()
        assert final.name == name or re.fullmatch(r'copy-[0-9]+-' + re.escape(name), final.name)
        assert final.stat().st_size == facts[name]['bytes'] and re.fullmatch(r'[0-9a-f]{64}', facts[name]['sha256'])
    print('SUPP10_NUPLAN_LANDED', json.dumps({'batch': label, 'status': 'verified', 'paths': paths, 'files': facts,
          'receipt': str(p), 'receipt_sha256': hashlib.sha256(raw).hexdigest(),
          'receipt_time': datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(timespec='seconds')}, sort_keys=True))
PY
date -Ins
