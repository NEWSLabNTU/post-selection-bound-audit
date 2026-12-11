nvidia-smi -L
set -euo pipefail
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import re
import subprocess
from pathlib import Path


root = Path('/tmp3/thsxw_cl722_supp06_20261129')
assert root.resolve(strict=True) == root
program = str(root / 'relay_receipt_142_r3.py')
batch_pattern = r'train-s02-batch-00(?:09|1[0-9]|20)'
output_pattern = r'(?:copy-[0-9]+-)?(?:0\.h5|file_list\.pkl|record_digests\.jsonl)'
running = []
rows = subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,stat=,etime=,args='], text=True)
for row in rows.splitlines():
    pid, state, elapsed, command = row.split(None, 3)
    if program + ' verify ' not in command:
        continue
    process = Path('/proc') / pid
    try:
        args = (process / 'cmdline').read_bytes().decode().rstrip('\x00').split('\x00')
        argument = args.index(program)
        action, batch, attempt, _ = args[argument + 1:]
        if action != 'verify' or not re.fullmatch(batch_pattern, batch) or attempt not in ('1', '2'):
            continue
        folder = root / 'relay_supp08_v1' / f'{batch}-a{attempt}'
        assert folder.resolve(strict=True) == folder
        files = []
        for entry in (process / 'fd').iterdir():
            try:
                path = entry.readlink()
                if path.parent != folder or not re.fullmatch(output_pattern, path.name):
                    continue
                info = dict(line.split(':', 1) for line in (process / 'fdinfo' / entry.name).read_text().splitlines())
                if entry.readlink() != path:
                    continue
                access = int(info['flags'].strip(), 8) & os.O_ACCMODE
                files.append({'bytes': path.stat().st_size, 'name': path.name, 'position': int(info['pos']),
                              'mode': 'readback' if access == os.O_RDONLY else 'assembly'})
            except FileNotFoundError:
                continue
        running.append({'pid': int(pid), 'state': state, 'elapsed': elapsed, 'batch': batch,
                        'attempt': int(attempt), 'open_final_files': files})
    except (FileNotFoundError, ProcessLookupError, ValueError):
        continue
print('SUPP10_NUPLAN_VERIFY_PROGRESS', json.dumps(running, sort_keys=True))
PY
