nvidia-smi -L
set -euo pipefail
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import re
import subprocess
from pathlib import Path


base = '/home/thsxw/cl131/planted_signal_cl739/real_v13/run/groups/'
timing = re.compile(re.escape(base) + r'[A-Za-z0-9_-]+/try[0-9]+/timing\.json')
active = subprocess.check_output(['nvidia-smi', '--query-compute-apps=pid', '--format=csv,noheader,nounits'], text=True)
for line in active.splitlines():
    if not line.strip().isdigit():
        continue
    proc = Path('/proc') / line.strip()
    try:
        if proc.stat().st_uid != os.getuid():
            continue
        args = (proc / 'cmdline').read_bytes().decode(errors='replace').split('\0')
        candidates = [p for p in args if timing.fullmatch(p)]
        if len(candidates) != 1:
            print('SUPP09_OWN_GPU_TIMING', json.dumps({'pid': int(line), 'named_timing_match_count': len(candidates)}))
            continue
        path = Path(candidates[0])
        candidate = {'pid': int(line), 'own_job': 'CL739', 'timing': str(path), 'present': path.is_file()}
        if candidate['present']:
            item = path.stat()
            candidate.update(bytes=item.st_size, mtime_ns=item.st_mtime_ns)
        print('SUPP09_OWN_GPU_TIMING', json.dumps(candidate, sort_keys=True))
    except FileNotFoundError:
        print('SUPP09_GPU_PROCESS_EXITED_DURING_READBACK', line.strip())
PY
date -Ins
