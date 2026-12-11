nvidia-smi || exit $?
python3 -I -B - 243 <<'CL829_STATUS'
"""Read exact original CPU scan PIDs and their own completion-marker presence."""

import json
import os
import sys
from datetime import datetime
from pathlib import Path


host, = sys.argv[1:]
facts = {
    '241': (2799073, '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
            ('/home/thsxw/cl722_supp06_20261129/training_identity_disclosure/summary.json',
             '/home/thsxw/cl722_supp06_20261129/training_identity_disclosure/womd_extra_mtr_training_keys.tsv')),
    '243': (1827059, '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
            ('/mnt/disk1/thsxw/mtr_formal_243/membership_v1/complete.json',))}
pid, interpreter, markers = facts[host]
proc = Path('/proc') / str(pid)
result = {'host': host, 'pid': pid, 'process_present': proc.exists(),
          'completion_markers': {name: Path(name).is_file() for name in markers},
          'time': datetime.now().astimezone().isoformat()}
if proc.exists():
    argv = (proc / 'cmdline').read_bytes().split(b'\0')[:-1]
    if argv != [interpreter.encode(), b'-I', b'-B', b'-'] or proc.stat().st_uid != os.getuid():
        raise ValueError('The original PID no longer belongs to the exact CL829 scan command')
    result['io'] = (proc / 'io').read_text()
    result['open_h5'] = []
    for descriptor in (proc / 'fd').iterdir():
        try:
            target = os.readlink(descriptor)
        except FileNotFoundError:
            continue
        if target.endswith('/0.h5'):
            result['open_h5'].append(target)
print(json.dumps(result, sort_keys=True), flush=True)

CL829_STATUS
