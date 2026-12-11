nvidia-smi -L
set -euo pipefail
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
import json, os, subprocess
from pathlib import Path
root = Path('/mnt/disk1/thsxw/cl722_supp06_20261129/products/train-s02-batch-0017')
cert = json.loads((root/'complete.json').read_bytes())
rows = subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,comm=,args='], text=True)
pids = [pid for pid, comm, cmd in (row.split(None, 2) for row in rows.splitlines()) if comm == 'dd' and 'if=' + str(root/'lzf') + '/' in cmd]
print('SUPP12_RECONNECT_243', json.dumps({'active_senders':pids,'source_label':cert['label'],'files':cert['pack']['files']}))
PY
