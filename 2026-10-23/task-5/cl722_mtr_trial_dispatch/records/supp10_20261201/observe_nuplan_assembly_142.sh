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


root = Path.cwd()
assert root == Path('/tmp3/thsxw_cl722_supp06_20261129') and root.resolve(strict=True) == root
program = str(root / 'relay_receipt_142_candidate.py')
processes = []
for row in subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,stat=,etime=,args='], text=True).splitlines():
    pid, state, elapsed, args = row.split(None, 3)
    if program + ' verify ' in args:
        tail = args.partition(program + ' verify ')[2].split(' ', 2)
        if len(tail) == 3 and re.fullmatch(r'train-s02-batch-00(?:09|1[0-9]|20)', tail[0]):
            processes.append({'pid': int(pid), 'state': state, 'elapsed': elapsed, 'batch': tail[0], 'attempt': tail[1]})
folder = root / 'relay_supp08_v1' / 'train-s02-batch-0009-a1'
assert folder.resolve(strict=True) == folder
sizes = {}
for item in folder.iterdir():
    if re.fullmatch(r'(?:copy-[0-9]+-)?(?:0\.h5|file_list\.pkl|record_digests\.jsonl)', item.name) and item.is_file():
        assert item.resolve(strict=True) == item
        sizes[item.name] = item.stat().st_size
print('SUPP10_ASSEMBLY_OBSERVED', json.dumps({'active_verifiers': processes,
      'batch_0009_chunk_receipts': len(list((folder/'receipts').glob('*.json'))), 'assembled_sizes': sizes,
      'batch_0009_complete': (folder/'complete.json').is_file()}, sort_keys=True))
PY
date -Ins
