set -euo pipefail
nvidia-smi -L
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
import pwd
import subprocess
from pathlib import Path

pid = 3236535
proc = Path('/proc') / str(pid)
prior = {'pid': pid, 'was_seen_on_gpu1': True}
try:
    owner = proc.stat().st_uid
except FileNotFoundError:
    prior['proc_state'] = 'absent'
else:
    if owner != pwd.getpwnam('thsxw').pw_uid:
        prior['proc_state'] = 'different_owner'
    else:
        output = subprocess.run(['ps', '-ww', '-p', str(pid), '-o', 'pid=,ppid=,user:28=,lstart=,etime=,args='],
                                capture_output=True, text=True, timeout=8)
        prior.update(proc_state='same_account', ps_rc=output.returncode, ps=output.stdout.strip(),
                     stderr=output.stderr.strip(), cwd=os.readlink(proc / 'cwd'))
print('SUPP05_HISTORICAL_PID_READBACK', json.dumps(prior, sort_keys=True), flush=True)
PY
date -Ins
