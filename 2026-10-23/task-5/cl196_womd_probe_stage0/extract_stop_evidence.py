import base64
import hashlib
import json
from pathlib import Path

here = Path(__file__).resolve().parent
log = here / 'phase_b/ssh_log/0012_10.4.42.241/stdout.txt'
for line in log.read_text(encoding='utf-8').splitlines():
    if line.startswith('REMOTE_RAW_JSON '):
        rows = json.loads(line.removeprefix('REMOTE_RAW_JSON '))
        (here / 'remote_raw_hash_verification.json').write_text(json.dumps(rows, indent=2), encoding='utf-8')
        present = [r for r in rows if r['exists']]
        assert len(present) == 5 and all(r['match'] for r in present)
        print('Remote reread:', len(present), '/', len(rows), 'files match;', sum(r['bytes'] for r in present), 'bytes')
    elif line.startswith('SMALL_FILE_JSON '):
        row = json.loads(line.removeprefix('SMALL_FILE_JSON '))
        assert row['name'] in {'conda_create.log', 'pip_tensorflow.log', 'pip_freeze.txt', 'pip_freeze_after_conda.txt'}
        data = base64.b64decode(row['base64'])
        assert hashlib.sha256(data).hexdigest() == row['sha256']
        (here / row['name']).write_bytes(data)
        print(row['name'], row['sha256'])
local = json.loads((here / 'local_hash_verification.json').read_text())[4:]
print('All local raw bytes:', sum(r['bytes'] for r in local))
