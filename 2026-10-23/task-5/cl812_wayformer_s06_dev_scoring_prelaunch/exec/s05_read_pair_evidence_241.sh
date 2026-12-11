nvidia-smi
set -eu
/usr/bin/python3 -ISB - <<'PY'
import hashlib
import json
from pathlib import Path
root = Path('/home/thsxw/cl812_s06_rehearsal_01/paired_run_01')
for p in sorted(root.glob('*.launch.json')):
    r = json.loads(p.read_bytes())
    message = r['stderr'].strip().splitlines()
    print('LAUNCH', p.name, r['expected_success'], r['rc'], message[-1] if message else '', hashlib.sha256(p.read_bytes()).hexdigest())
for name in ['PAIR_ACCEPTANCE.json','A1.primary/A1.json','F3.primary/F3.json','normal.primary/CERTIFICATE_F3.json',
             'normal.primary/READ_COUNTS.json','normal.primary/ORDER.jsonl','normal.primary/ACCESS.json',
             'digest_mismatch.primary/ACCESS.json','certificate_read.primary/CERTIFICATE_FAILURE.json',
             'certificate_f3.primary/CERTIFICATE_F3_FAILURE.json','ACCESS_LOG.md']:
    p = root/name
    if not p.is_file():
        print('ABSENT', name)
        continue
    data = p.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    print('FILE', name, len(data), digest)
    if name.endswith('A1.json'):
        a = json.loads(data)
        print('IDENTITIES', a.get('identities_sha256'))
    elif name != 'ACCESS_LOG.md':
        print('VALUE', name, data.decode().strip())
PY
