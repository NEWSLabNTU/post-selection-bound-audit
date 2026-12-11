nvidia-smi -L
set -euo pipefail
date -Ins
hostname
id -u
findmnt -rn -M /home/thsxw/labdrive_home -o SOURCE,FSTYPE,TARGET,MAJ:MIN
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
sha256sum womd_owner_mount_241.py source_manifest.json
printf 'SUPP10_PRIOR_WRAPPER_PID '; cat trial_run01.pid
if test -f trial_run01.exit; then printf 'SUPP10_PRIOR_EXIT '; cat trial_run01.exit; fi
tail -n 8 trial_run01.log
if test -f verified.jsonl; then printf 'SUPP10_PRIOR_VERIFIED '; wc -l < verified.jsonl; fi
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import re
import subprocess
from pathlib import Path


gpu = subprocess.check_output(['nvidia-smi', '--query-compute-apps=pid', '--format=csv,noheader,nounits'], text=True)
gpu_pids = {int(v) for v in gpu.splitlines() if v.strip().isdigit()}
required = {1095933, 1095936}
observed = set()
process_rows = subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,ppid=,stat=,lstart=,args='], text=True)
for line in process_rows.splitlines():
    pid, parent, state, *end = line.split(None, 8)
    pid = int(pid)
    args_preview = end[-1]
    pattern = r'/cl131/planted_signal_cl739/|/train_entry\.py\b|\btorchrun\b|womd_owner_mount_241\.py\b'
    if pid not in required | gpu_pids and not re.search(pattern, args_preview):
        continue
    try:
        args = [a.decode(errors='replace') for a in (Path('/proc') / str(pid) / 'cmdline').read_bytes().split(b'\x00') if a]
    except FileNotFoundError:
        continue
    observed.add(pid)
    is_cl739 = any('/cl131/planted_signal_cl739/' in a for a in args)
    groups = sorted({m[1] for a in args for m in re.finditer(r'(?<![A-Za-z0-9_])(F1_d[0-9]{2}_[A-Za-z0-9_]+?_k[0-9]{2})(?![A-Za-z0-9_])', a)})
    record = {'pid': pid, 'ppid': int(parent), 'state': state, 'start': ' '.join(end[:-1]),
              'gpu_compute': pid in gpu_pids, 'cl739_by_command': is_cl739, 'groups_from_command': groups}
    if pid in required or any(a == 'womd_owner_mount_241.py' for a in args):
        record['cmdline'] = args
    else:
        record['command_head'] = args[:5]
    print('SUPP10_OWN_PROCESS', json.dumps(record, sort_keys=True))
print('SUPP10_REQUIRED_PIDS_NOT_PRESENT', json.dumps(sorted(required - observed)))
PY
date -Ins
