"""Scan only this recovery's saved read-only requests; preserve lexical candidates."""

import hashlib
import json
from pathlib import Path

from scan_cl829_scope_records import PATTERNS


HERE = Path(__file__).resolve().parent
records = HERE / 'records'
roots = sorted(path for path in records.iterdir() if path.is_dir() and
               ('recover' in path.name and (path.name.startswith('cpu_durable_') or path.name == 'recovery_gpu_cleanup_118')))
inventory, candidates = [], []
for root in roots:
    for source in sorted(path for path in root.rglob('*') if path.is_file() and path.name.startswith(('request', 'program'))):
        raw = source.read_bytes()
        inventory.append({'path': str(source), 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()})
        for number, row in enumerate(raw.decode('utf-8', errors='replace').splitlines(), 1):
            kinds = [name for name, pattern in PATTERNS.items() if pattern.search(row)]
            if kinds:
                candidates.append({'path': str(source), 'line': number, 'kinds': kinds, 'raw': row})
target = records / 'recovery_request_scan.json'
with target.open('x', encoding='utf-8') as handle:
    json.dump({'roots': [str(path) for path in roots], 'inventory': inventory, 'lexical_candidates': candidates,
               'uncovered': ['The 118 source is bound by its INPUT_SCRIPT digest rather than a copied request file.',
                             'Local editing, file reads and synthetic PC subprocesses are described in the report.',
                             'Rendered target-validation bytes have not been sent; they are proposed, not executed.',
                             'No complete Codex transcript export is available.']}, handle, sort_keys=True, indent=2)
    handle.write('\n')
print('RECOVERY_REQUEST_SCAN', json.dumps({'files': len(inventory), 'candidates': len(candidates),
      'sha256': hashlib.sha256(target.read_bytes()).hexdigest(), 'scope': 'own recovery requests only'}, sort_keys=True))
