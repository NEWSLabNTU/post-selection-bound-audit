set -euo pipefail
/usr/bin/python3 -I -S -B - <<'PY'
import json,os,shutil,subprocess
from datetime import datetime,timezone
cmd=['/usr/bin/ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-o','ConnectionAttempts=1','-o','ServerAliveInterval=30','-o','ServerAliveCountMax=3','thsxw@140.112.28.100','printf CL829_NAS_DIRECT_AUTH_OK']
try:
 p=subprocess.run(cmd,capture_output=True,timeout=25)
 auth={'exit_code':p.returncode,'authenticated':p.stdout==b'CL829_NAS_DIRECT_AUTH_OK','error':p.stderr.decode('utf8','replace')[-1000:]}
except subprocess.TimeoutExpired:
 auth={'timed_out':True}
print('CL829_NAS_DIRECT',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'auth':auth,'rsync':shutil.which('rsync'),'sftp':shutil.which('sftp'),'sshfs':shutil.which('sshfs'),'fusermount3':shutil.which('fusermount3'),'ssh_agent_available':bool(os.environ.get('SSH_AUTH_SOCK'))},sort_keys=True))
PY
