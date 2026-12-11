nvidia-smi || exit $?
python3 -I -B - 241 womd_membership_full_v1 <<'CL829_JOB_STATUS'
"""Read only a named CL829 durable CPU job's own metadata and progress."""

import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path


host, tag = sys.argv[1:]
if host not in ('241', '243') or not re.fullmatch('[a-z0-9_]+', tag):
    raise ValueError('Invalid CPU job status scope')
task = Path('/home/thsxw/mtr_formal_241' if host == '241' else '/mnt/disk1/thsxw/mtr_formal_243')
control = task / 'jobs' / tag
result = {'host': host, 'tag': tag, 'time': datetime.now().astimezone().isoformat(), 'control_exists': control.is_dir()}
if control.is_dir():
    start = json.loads((control / 'start.json').read_bytes())
    result['start'] = start
    final = control / 'exit.json'
    result['exit'] = json.loads(final.read_bytes()) if final.is_file() else None
    proc = Path('/proc') / str(start['pid'])
    result['process_present'] = proc.exists()
    if proc.exists() and result['exit'] is None:
        if proc.stat().st_uid != os.getuid():
            raise ValueError('CPU job PID does not belong to this account')
        interpreter = ('/mnt/evo' if host == '241' else '/mnt/disk1') + '/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
        if (proc / 'cmdline').read_bytes().split(b'\0')[:-1] != [interpreter.encode(), b'-I', b'-B', b'-']:
            raise ValueError('The recorded CPU job PID now belongs to a different command')
        result['io'] = (proc / 'io').read_text()
    stdout = control / 'stdout.txt'
    rows = stdout.read_text(encoding='utf-8').splitlines() if stdout.is_file() else []
    progress = []
    for row in rows:
        if row.startswith('{') and '"root_id"' in row:
            progress.append(json.loads(row))
    result['progress_rows'] = len(progress)
    result['last_progress'] = progress[-1] if progress else None
    result['stdout_tail'] = [row[:1000] for row in rows[-3:]]
    stderr = control / 'stderr.txt'
    result['stderr'] = stderr.read_text(encoding='utf-8') if stderr.is_file() else None
print(json.dumps(result, sort_keys=True), flush=True)

CL829_JOB_STATUS
