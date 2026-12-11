set -euo pipefail
nvidia-smi -L
date -Ins
timeout 40s /usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import json
from collections import Counter
from pathlib import Path

path = Path('/mnt/evo/thsxw/womd_train/cl211_logs/full_sample_identity_manifest.jsonl')
expected = '9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'
if not path.is_file() or path.is_symlink():
    print('CL722_WOMD_IDENTITY_MANIFEST_ABSENT', str(path))
    raise SystemExit(0)
content = hashlib.sha256()
count = 0
schemas = Counter()
with path.open('rb') as stream:
    for line in stream:
        content.update(line)
        entry = json.loads(line)
        if not isinstance(entry, dict):
            raise ValueError('Unexpected sample identity manifest entry type')
        schemas[tuple(sorted(entry))] += 1
        count += 1
observed = content.hexdigest()
print('CL722_WOMD_IDENTITY_MANIFEST', json.dumps({'sha256': observed, 'expected': expected, 'rows': count,
      'schemas': [(list(schema), rows) for schema, rows in schemas.items()], 'size': path.stat().st_size}, sort_keys=True))
if observed != expected:
    raise ValueError('Existing sample identity manifest SHA differs')
PY
date -Ins
