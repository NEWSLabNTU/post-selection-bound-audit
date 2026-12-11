set -euo pipefail
nvidia-smi -L
date -Ins
cd /tmp3/thsxw_cl722_supp06_20261129/train-s02-batch-0001
/usr/bin/python3 -I -S -B - <<'PY'
import hashlib, json
from pathlib import Path

scope = Path.cwd()
receipt = scope / 'complete.json'
raw = receipt.read_bytes()
result = json.loads(raw)
files = {}
for name in ('0.h5', 'file_list.pkl', 'record_digests.jsonl'):
    path = scope / name
    assert path.resolve(strict=True) == path and path.stat().st_size == result['files'][name]['bytes']
    files[name] = result['files'][name]
print('SUPP06_142_FIRST_BATCH_READY', json.dumps({'path': str(scope), 'files': files,
      'completion_certificate_sha256': hashlib.sha256(raw).hexdigest(), 'formal_pid': result['formal']['pid']}, sort_keys=True))
PY
date -Ins
