nvidia-smi -L
set -euo pipefail
date -Ins
cd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
from pathlib import Path

pid = 3812461
p = Path(f'/proc/{pid}')
if p.is_dir() and p.stat().st_uid == os.getuid():
    args = (p/'cmdline').read_bytes().split(b'\x00')
    if b'womd_owner_mount_241.py' in args and b'trial' in args:
        fds = []
        for fd in (p/'fd').iterdir():
            try:
                path = os.readlink(fd)
            except FileNotFoundError:
                continue
            if path.startswith(('/home/thsxw/cl722_supp06_20261129/', '/home/thsxw/labdrive_home/mtr_womd_lzf_v1')):
                fds.append(path)
        io = (p/'io').read_text().splitlines()
        print('SUPP09_WORKER_DIAGNOSTIC', json.dumps({'pid': pid, 'wchan': (p/'wchan').read_text().strip(),
              'scoped_fds': fds, 'io': io}, sort_keys=True))
PY
date -Ins
