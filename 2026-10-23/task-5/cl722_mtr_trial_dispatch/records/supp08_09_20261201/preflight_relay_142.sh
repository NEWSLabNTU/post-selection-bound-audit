nvidia-smi -L
set -euo pipefail
date -Ins
hostname
cd /tmp3/thsxw_cl722_supp06_20261129
df -B1 --output=source,avail,target .
sha256sum supp06_relay_142.py
/usr/bin/python3 -I -S -B - <<'PY'
import json
import os
from pathlib import Path

scope = Path.cwd()
assert scope == Path('/tmp3/thsxw_cl722_supp06_20261129') and scope.resolve(strict=True) == scope
complete = sorted(scope.glob('train-s02-batch-*/complete.json'))
partial = scope / 'train-s02-batch-0009'
state = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
formal = json.loads(state.read_bytes())['runs']['formal-s20261008-v1']
pid = formal.get('pid')
proc = Path(f'/proc/{pid}')
print('SUPP08_RELAY_PREFLIGHT', json.dumps({'complete': [p.parent.name for p in complete],
      'batch_0009_chunk_receipts': len(list((partial / 'chunks').glob('*.json'))),
      'state': formal['state'], 'card': formal['card'], 'pid': pid,
      'own_pid_present': isinstance(pid, int) and proc.is_dir() and proc.stat().st_uid == os.getuid()}, sort_keys=True))
PY
date -Ins
