nvidia-smi || exit $?
python3 -I -B - 241 <<'CL829_STATUS'
"""Read only the durable retry's own log, exit receipt and open-log process metadata."""

import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path


host, = sys.argv[1:]
tasks = {'241': Path('/home/thsxw/mtr_formal_241'), '243': Path('/mnt/disk1/thsxw/mtr_formal_243')}
interpreters = {'241': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
                '243': '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'}
task = tasks[host]
control = task / 'cpu_transport_retry_control_v1'
result = {'host': host, 'time': datetime.now().astimezone().isoformat(), 'control_exists': control.is_dir()}
if control.is_dir():
    stdout = control / 'stdout.txt'
    lines = stdout.read_text(encoding='utf-8').splitlines()
    progress = []
    for line in lines:
        if line.startswith('SUPP06_EXTRA_KEYS_PROGRESS '):
            progress.append(json.loads(line[len('SUPP06_EXTRA_KEYS_PROGRESS '):]))
        elif line.startswith('{'):
            row = json.loads(line)
            if 'root_id' in row:
                progress.append(row)
    result.update(progress_rows=len(progress), last_progress=progress[-1] if progress else None,
                  stderr=(control / 'stderr.txt').read_text(encoding='utf-8'))
    receipt = control / 'exit.json'
    result['exit_receipt'] = json.loads(receipt.read_bytes()) if receipt.is_file() else None
    result['log_open_pids'] = []
    finder = shutil.which('fuser')
    result['fuser_available'] = finder is not None
    if finder is not None:
        found = subprocess.run([finder, str(stdout)], capture_output=True, text=True, timeout=10)
        result['fuser_status'] = found.returncode
        for text_pid in re.findall(r'\d+', found.stdout):
            proc = Path('/proc') / text_pid
            try:
                argv = (proc / 'cmdline').read_bytes().split(b'\0')[:-1]
                own_scan = proc.stat().st_uid == os.getuid() and argv == [interpreters[host].encode(), b'-I', b'-B', b'-']
                item = {'pid': int(text_pid), 'is_exact_scan_command': own_scan}
                if own_scan:
                    item['io'] = (proc / 'io').read_text()
                result['log_open_pids'].append(item)
            except FileNotFoundError:
                result['log_open_pids'].append({'pid': int(text_pid), 'exited_during_probe': True})
print(json.dumps(result, sort_keys=True), flush=True)

CL829_STATUS
