set -euo pipefail
nvidia-smi -L
date -Ins
printf 'CL722_MOUNT_TABLE_BEGIN\n'
timeout 15s findmnt --list --json --bytes -o TARGET,SOURCE,FSTYPE,MAJ:MIN,SIZE,AVAIL
printf 'CL722_BLOCK_DEVICES_BEGIN\n'
timeout 15s lsblk --json --bytes --list -o NAME,PATH,TYPE,PKNAME,MAJ:MIN,ROTA,SIZE
printf 'CL722_FORMAL_IO_BEGIN\n'
cd /tmp3/thsxw_cl722_mtr_trial_20261128
timeout 20s /usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import re
import subprocess
from collections import defaultdict
from pathlib import Path

rid = 'formal-s20261008-v1'
state = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
run = json.loads(state.read_text(encoding='utf-8'))['runs'][rid]
pid = run['pid']
proc = Path('/proc') / str(pid)
live = proc.exists() and proc.stat().st_uid == os.getuid()
items = {key: run[key] for key in ('pid', 'state', 'card')}
print('CL722_FORMAL_RUN', json.dumps({**items, 'run_identity': rid, 'same_account_live': live}), flush=True)
if items['state'] != 'running' or items['card'] != 'gpu1' or not live:
    raise SystemExit('Formal Wayformer is absent or is not running on GPU 1')
if pid != 1040823:
    raise SystemExit('Formal Wayformer PID differs from the prior bound readback')

metadata = json.loads(subprocess.check_output(['findmnt', '--list', '--json', '-o', 'TARGET,SOURCE,FSTYPE'], text=True))
mounts = sorted((value['target'] for value in metadata['filesystems']), key=len, reverse=True)
counts = defaultdict(lambda: defaultdict(int))

def mount_for(name):
    return next((mount for mount in mounts if name == mount or name.startswith(mount.rstrip('/') + '/')), None)

for descriptor in (proc / 'fd').iterdir():
    try:
        path = os.readlink(descriptor)
        if not path.startswith('/'):
            continue
        detail = (proc / 'fdinfo' / descriptor.name).read_text(encoding='ascii')
        flag = int(re.search(r'^flags:\s+([0-7]+)$', detail, re.M)[1], 8)
    except (FileNotFoundError, ProcessLookupError):
        continue
    access = flag & os.O_ACCMODE
    counts[mount_for(path)][('read', 'write', 'read_write')[access]] += 1
print('CL722_FORMAL_OPEN_FD_MOUNTS', json.dumps(counts, sort_keys=True))
print('CL722_FORMAL_CWD_MOUNT', mount_for(os.readlink(proc / 'cwd')))

config = Path(run['config'])
if config.parent != Path('/tmp3/thsxw_wf/formal_v3_2/configs'):
    raise SystemExit('Unexpected formal config path')
fields = json.loads(config.read_bytes())
def unwrap(key):
    value = fields[key]
    return value.get('value') if isinstance(value, dict) and 'value' in value else value

roots = unwrap('train_roots')
print('CL722_FORMAL_CONFIG_TRAIN_ROOTS', json.dumps({'count': len(roots), 'mounts': sorted({mount_for(x['h5_dir']) for x in roots})}))
for key in ('run_root', 'output_dir', 'run_dir', 'out_dir'):
    if key in fields:
        value = unwrap(key)
        if isinstance(value, str) and value.startswith('/'):
            print('CL722_FORMAL_OUTPUT_MOUNT', key, mount_for(value))
plan = json.loads(Path('trial_input_plan.json').read_bytes())
print('CL722_FORMAL_TIMING_MOUNT', mount_for(plan['wayformer_timing_path']))
PY
printf 'CL722_TASK_LARGE_FILES_BEGIN\n'
timeout 10s find . -xdev -maxdepth 4 -type f -size +32M -printf '%s %P\n' | sort -nr
date -Ins
