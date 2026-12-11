set -euo pipefail
date -Ins
cd /tmp3/thsxw_cl722_supp06_20261129
nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import importlib.util
import json
import re
from pathlib import Path


root = Path('/tmp3/thsxw_cl722_supp06_20261129')
receiver = root / 'supp06_relay_142.py'
folder = root / 'train-s02-batch-0009'
for path in (root, receiver, folder, folder / 'binding.json', folder / 'chunks'):
    assert path.resolve(strict=True) == path
assert Path.cwd() == root
assert hashlib.sha256(receiver.read_bytes()).hexdigest() == 'db02ae95d5dd368cdd78f7001703c05b5547483a06ae19d5783942d1f03f3c91'
spec = importlib.util.spec_from_file_location('relay_receiver', receiver)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
completed = sorted(root.glob('train-s02-batch-*/complete.json'))
assert [p.parent.name for p in completed] == [f'train-s02-batch-{n:04d}' for n in range(1, 9)]
binding, timing, mark = module.bound_state(folder)
assert all(mark[k] == binding['before'][k] for k in ('device', 'inode'))
baseline = module.preceding(timing, mark, binding['before']['offset'])
seen = {}
for name, facts in binding['files'].items():
    data = folder / name
    assert data.resolve(strict=True) == data and data.stat().st_size == facts['bytes']
    seen[name] = []
for item in sorted((folder / 'chunks').glob('*.json')):
    assert item.resolve(strict=True) == item
    record = json.loads(item.read_bytes())
    name, offset, size = (record[k] for k in ('name', 'offset', 'bytes'))
    assert name in seen and offset >= 0 and offset % module.CHUNK == 0
    assert item.name == f'{name}.{offset}.json'
    assert 0 < size == min(module.CHUNK, binding['files'][name]['bytes'] - offset)
    assert re.fullmatch(r'[0-9a-f]{64}', record['sha256'])
    seen[name].append((offset, size))
first_missing = next(i for i in range(0, binding['files']['0.h5']['bytes'], module.CHUNK)
                     if i not in dict(seen['0.h5']))
print('SUPP06_RELAY_PARTIAL_READY', json.dumps({'batch': folder.name, 'files': binding['files'],
      'formal': binding['formal'], 'timing_steps': baseline['steps'],
      'received_chunks': sum(map(len, seen.values())), 'received_bytes': sum(size for rows in seen.values() for _, size in rows),
      'first_missing_h5_offset': first_missing, 'cutoff': mark['offset']}, sort_keys=True))
PY
