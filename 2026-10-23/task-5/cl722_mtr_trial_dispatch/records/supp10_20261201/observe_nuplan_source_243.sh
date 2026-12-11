nvidia-smi -L
set -euo pipefail
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import subprocess
import time
from pathlib import Path


target = '/mnt/disk1/thsxw/cl722_supp06_20261129/products/train-s02-batch-0009/lzf/0.h5'
for sample in range(2):
    rows = subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,stat=,args='], text=True)
    facts = []
    for row in rows.splitlines():
        pid, state, *parts = row.strip().split()
        if not parts or parts[0] != 'dd' or 'if=' + target not in parts:
            continue
        proc = Path('/proc') / pid
        try:
            cmdline = (proc/'cmdline').read_bytes().decode(errors='replace').split('\0')
            if 'if=' + target not in cmdline:
                continue
            io = {k: int(v) for k, _, v in (l.partition(':') for l in (proc/'io').read_text().splitlines())
                  if k in ('rchar', 'wchar', 'read_bytes')}
            facts.append({'pid': int(pid), 'state': state, 'io': io, 'wait_channel': (proc/'wchan').read_text().strip(),
                          'range': [p for p in cmdline if p.startswith(('skip=', 'count='))]})
        except FileNotFoundError:
            continue
        except PermissionError:
            facts.append({'pid': int(pid), 'state': state, 'io_status': 'not accessible'})
    print('SUPP10_243_SOURCE_OBSERVATION', json.dumps({'sample': sample + 1, 'source': target, 'scoped_dd': facts}, sort_keys=True), flush=True)
    if sample == 0:
        time.sleep(4)
PY
date -Ins
