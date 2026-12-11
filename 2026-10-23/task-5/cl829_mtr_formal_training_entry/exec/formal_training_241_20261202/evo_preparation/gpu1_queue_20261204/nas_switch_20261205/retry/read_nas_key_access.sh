set -euo pipefail
/usr/bin/python3 -I -S -B - <<'PY'
import json,subprocess
from pathlib import Path
from datetime import datetime,timezone
key=Path('/home/thsxw/.ssh/id_ed25519_labnas')
result={'key_present':key.is_file(),'observed_utc':datetime.now(timezone.utc).isoformat()}
if key.is_file():
    cmd=['/usr/bin/ssh','-i',str(key),'-o','IdentitiesOnly=yes','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o','ConnectionAttempts=1','-o','ServerAliveInterval=30','-o','ServerAliveCountMax=3','thsxw@140.112.28.100','printf CL829_NAS_DIRECT_AUTH_OK']
    try:
        p=subprocess.run(cmd,capture_output=True,timeout=25)
        result.update(exit_code=p.returncode,authenticated=p.stdout==b'CL829_NAS_DIRECT_AUTH_OK',error=p.stderr.decode('utf8','replace')[-1000:])
    except subprocess.TimeoutExpired:
        result['timed_out']=True
print('CL829_NAS_KEY_ACCESS',json.dumps(result,sort_keys=True))
PY
