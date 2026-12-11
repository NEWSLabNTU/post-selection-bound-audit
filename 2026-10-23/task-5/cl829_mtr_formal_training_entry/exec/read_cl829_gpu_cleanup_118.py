"""Read current compute occupancy and identify only this task's own command marker."""

import json
import os
import subprocess
from datetime import datetime
from pathlib import Path


raw = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,process_name', '--format=csv,noheader'], text=True)
observed, own = [], []
for line in raw.splitlines():
    fields = [field.strip() for field in line.split(',', 2)]
    if len(fields) != 3:
        continue
    row = dict(zip(('gpu_uuid', 'pid', 'process_name'), fields))
    observed.append(row)
    proc = Path('/proc') / fields[1]
    if proc.exists() and proc.stat().st_uid == os.getuid():
        command = (proc / 'cmdline').read_bytes()
        if b'/home/thsxw/mtr_formal_118/' in command:
            own.append(fields[1])
print('CL829_GPU_CLEANUP', json.dumps({'time': datetime.now().astimezone().isoformat(),
      'compute_rows': observed, 'cl829_compute_pids': own}, sort_keys=True))
