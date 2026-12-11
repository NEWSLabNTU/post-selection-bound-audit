nvidia-smi -L
set -euo pipefail
date -Ins
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
/usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import json
import os
from pathlib import Path

root = Path('/home/thsxw/labdrive_home/mtr_womd_lzf_v1')
matched = [line.split() for line in Path('/proc/self/mountinfo').read_text().splitlines() if line.split()[4] == str(root.parent)]
mount_ok = len(matched) == 1 and matched[0][matched[0].index('-') + 1:matched[0].index('-') + 3] == ['fuse.sshfs', 'thsxw@140.112.28.100:/home']
files = [json.loads(l) for l in Path('verified.jsonl').read_bytes().splitlines()] if Path('verified.jsonl').is_file() else []
for phase in ('trial', 'full'):
    for suffix in ('pid', 'exit'):
        mark = Path(f'{phase}_run03.{suffix}')
        if mark.is_file():
            print(f'SUPP09_RUN {phase} {suffix}', mark.read_text().strip())
    log = Path(f'{phase}_run03.log')
    if log.is_file():
        lines = log.read_text().splitlines()
        for line in lines[-9:]:
            print(line)
old_exit = Path('trial_run02.exit')
print('SUPP12_OLD_TRIAL_EXIT', old_exit.read_text().strip() if old_exit.is_file() else 'missing')
audit = Path('job_classifications_r3.jsonl')
if audit.is_file():
    with audit.open('rb') as stream:
        stream.seek(max(audit.stat().st_size - 131072, 0))
        tail = stream.read()
    end = tail.rfind(b'\n')
    if end > 0 and b'\n' in tail[:end]:
        recent = json.loads(tail[:end].rsplit(b'\n', 1)[-1])
        print('SUPP12_WOMD_GATE', json.dumps({key: recent[key] for key in
              ('at', 'phase', 'blocked_pids', 'cap_bytes_per_second', 'cap_lowered', 'floor_exceeded')}, sort_keys=True))
        print('SUPP12_WOMD_CLASSIFICATIONS', json.dumps([{'pid': row['pid'], 'category': row['category'],
              'draw': row.get('draw'), 'reason': row.get('reason')} for row in recent['rows']], sort_keys=True))
print('SUPP09_FILE_RECEIPTS', len(files))
print('SUPP12_MOUNT_OK', json.dumps(mount_ok))
trial_exit = Path('trial_run03.exit')
if trial_exit.is_file() and trial_exit.read_text().strip() == '0' and not Path('full_run03.pid').exists():
    assert mount_ok and root.resolve(strict=True) == root and root.stat().st_dev == root.parent.stat().st_dev
    raw = Path('source_manifest.json').read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == 'da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1'
    shard = json.loads(raw)['shards'][0]
    assert len(files) == 3 and {rec['file'] for rec in files} == set(shard['files'])
    for rec in files:
        key = rec['file']
        physical = root / ('training-' + shard['shard']) / rec['physical_file']
        assert rec['shard'] == shard['shard'] and rec['manifest_sha256'] == digest
        assert rec['source'] == rec['destination'] == shard['files'][key]
        assert physical.parent == root / ('training-' + shard['shard'])
        assert physical.resolve(strict=True) == physical and physical.stat().st_size == rec['destination']['bytes']
    print('SUPP12_PILOT_FILES_MATCH', json.dumps(files, sort_keys=True))
PY
date -Ins
