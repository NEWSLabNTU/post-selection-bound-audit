set -euo pipefail
date -Ins
cd /tmp3/thsxw_cl722_supp06_20261129
nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import importlib.util
import json
import shutil
from pathlib import Path


root = Path('/tmp3/thsxw_cl722_supp06_20261129')
assert Path.cwd() == root and root.resolve(strict=True) == root
receiver = root / 'supp06_relay_142.py'
assert receiver.resolve(strict=True) == receiver
assert hashlib.sha256(receiver.read_bytes()).hexdigest() == 'db02ae95d5dd368cdd78f7001703c05b5547483a06ae19d5783942d1f03f3c91'
spec = importlib.util.spec_from_file_location('relay_receiver', receiver)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
completed = sorted(root.glob('train-s02-batch-*/complete.json'))
assert [p.parent.name for p in completed] == [f'train-s02-batch-{n:04d}' for n in range(1, 6)]
assert all(p.resolve(strict=True) == p for p in completed)
assert not (root / 'train-s02-batch-0006').exists()
entries = [json.loads(p.read_bytes()) for p in completed]
identity, path, mark = module.wf()
assert identity == entries[-1]['formal']
assert all((item['after']['device'], item['after']['inode']) == (mark['device'], mark['inode']) for item in entries)
floor = max(item['after']['offset'] for item in entries)
assert mark['offset'] > floor
baseline = module.preceding(path, mark, floor)
print('SUPP06_RELAY_RESUME_READY', json.dumps({'formal': identity, 'baseline': baseline,
      'offset': mark['offset'], 'last_completion_offset': floor, 'free_bytes': shutil.disk_usage(root).free}, sort_keys=True))
PY
