nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(id -u)" = 1000090
exec python3 -I -B -S - <<'C_PROCESS'
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess

expected = 'dfef4b765ac578d1b62df321431d6b88c7b5d76cbfa033b0499a6c7d43955ad4'
match = subprocess.run(['pgrep', '-u', str(os.getuid()), '-f',
                        '^/usr/bin/timeout 5400s nice -n 19 env CUDA_VISIBLE_DEVICES= /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'],
                       text=True, capture_output=True)
status = {'at': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
          'same_timeout_alive': False, 'children': []}
for name in match.stdout.splitlines():
    path = Path('/proc') / str(int(name))
    try:
        args = (path / 'cmdline').read_bytes().rstrip(b'\x00').split(b'\x00')
        if path.stat().st_uid != os.getuid() or hashlib.sha256(args[-1]).hexdigest() != expected:
            continue
        assert not status['same_timeout_alive'], 'duplicate matching C job'
        status['same_timeout_alive'] = True
        children = (path / 'task' / name / 'children').read_text().split()
        for child in children:
            script = Path('/proc') / str(int(child))
            if script.stat().st_uid != os.getuid():
                continue
            call = (script / 'cmdline').read_bytes().rstrip(b'\x00').split(b'\x00')
            if hashlib.sha256(call[-1]).hexdigest() != expected:
                continue
            stat = dict(line.split(':', 1) for line in (script / 'status').read_text().splitlines() if ':' in line)
            io = dict(line.split(':', 1) for line in (script / 'io').read_text().splitlines() if ':' in line)
            status['children'].append({'threads': int(stat['Threads']), 'resident_kb': int(stat['VmRSS'].split()[0]),
                                       'logical_read_bytes': int(io['rchar']), 'disk_read_bytes': int(io['read_bytes'])})
    except FileNotFoundError:
        continue
print('C_PROCESS ' + json.dumps(status, sort_keys=True), flush=True)
C_PROCESS
