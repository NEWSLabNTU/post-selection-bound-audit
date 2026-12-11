set -euo pipefail
nvidia-smi -L
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
import json
import re
from pathlib import Path

old = Path('/mnt/evo/thsxw/womd_train/cl211_logs/shards')
for label in ('00008', '00953'):
    root = old / label
    files = {}
    for name in ('pilot_result.json', 'preprocess_exceptions_aggregate.json', 'console.log', 'console_resume.log',
                 'sample_identity_manifest.jsonl'):
        file = root / name
        if not file.is_file():
            continue
        item = {'bytes': file.stat().st_size}
        if name == 'pilot_result.json':
            doc = json.loads(file.read_bytes())
            item.update(preprocess_skipped=doc.get('preprocess_skipped'), samples=doc.get('samples'),
                        status=doc.get('status'), details_fields=sorted({k for rec in doc.get('exception_details', []) for k in rec}))
        if name.startswith('console'):
            lines = file.read_text(encoding='utf-8', errors='replace').splitlines()
            matches = [re.fullmatch(r'Warning: (.+) in (sd_[^ ]+\.pkl)', line.strip()) for line in lines]
            warning_rows = [m for m in matches if m is not None]
            item.update(scene_named_preprocess_warnings=len(warning_rows),
                        categories=sorted({m[1] for m in warning_rows if m[1] in ("'NoneType' object is not iterable", 'list index out of range')}))
        files[name] = item
    print('SUPP06_CL211_SKIP_SOURCE', json.dumps({'shard': label, 'files': files}, sort_keys=True))
PY
date -Ins
