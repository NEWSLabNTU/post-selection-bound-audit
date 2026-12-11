nvidia-smi -L
set -euo pipefail
date -Ins
cd /tmp3/thsxw_cl722_supp06_20261129
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import re
import subprocess
from pathlib import Path


base = Path.cwd()
assert base == Path('/tmp3/thsxw_cl722_supp06_20261129') and base.resolve(strict=True) == base
receiver = str(base / 'relay_receipt_142_candidate.py')
active = []
for line in subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,stat=,args='], text=True).splitlines():
    pid, state, args = line.split(None, 2)
    if receiver + ' chunk train-s02-batch-0009 ' not in args:
        continue
    proc = Path('/proc') / pid
    try:
        command = (proc/'cmdline').read_bytes().decode().strip('\0').split('\0')
        if receiver not in command or command[-4:-2] != ['chunk', 'train-s02-batch-0009']:
            continue
        i = json.loads(command[-1])
        counters = {k: int(v) for k, _, v in (r.partition(':') for r in (proc/'io').read_text().splitlines())
                    if k in ('rchar', 'wchar', 'read_bytes', 'write_bytes')}
        active.append({'pid': int(pid), 'state': state, 'arg': i, 'counts': counters, 'wait_channel': (proc/'wchan').read_text().strip()})
    except FileNotFoundError:
        continue
    except PermissionError:
        active.append({'pid': int(pid), 'state': state, 'counters': 'not accessible'})
folder = base / 'relay_supp08_v1' / 'train-s02-batch-0009-a1'
files = []
if folder.is_dir():
    assert folder.resolve(strict=True) == folder
    for path in (folder/'streams').glob('*.bin'):
        assert path.resolve(strict=True) == path and re.fullmatch(r'[A-Za-z0-9_.-]+\.bin', path.name)
        files.append({'name': path.name, 'bytes': path.stat().st_size})
    receipts = sorted(p.name for p in (folder/'receipts').glob('*.json'))
else:
    receipts = []
print('SUPP10_RECEIVER_OBSERVATION', json.dumps({'active': active,'certified_ranges': receipts,
      'streams': sorted(files, key=lambda item:item['name']), 'complete': (folder/'complete.json').exists()}, sort_keys=True))
PY
date -Ins
