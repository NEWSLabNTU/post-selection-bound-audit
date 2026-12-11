nvidia-smi -L
set -euo pipefail
date -Ins
/usr/bin/python3 -I -S -B - <<'PY'
import json, os, subprocess
from pathlib import Path
path = Path('/tmp3/thsxw_cl722_supp06_20261129')
name = str(path / 'relay_receipt_142_r4.py')
rows = subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,stat=,etime=,wchan=,args='], text=True)
pids = [row.strip() for row in rows.splitlines() if (' ' + name + ' ') in row]
batch = path / 'relay_supp08_v1/train-s02-batch-0017-a1'
receipts = [json.loads(p.read_bytes()) for p in (batch / 'receipts').glob('*.json')]
print('SUPP12_RECONNECT_142', json.dumps({'active_receivers':pids,'receipts':len(receipts),
    'certified_bytes':sum(x['bytes'] for x in receipts), 'complete': (batch/'complete.json').is_file(), 'current_range_sizes': [(p.name, p.stat().st_size) for p in (batch / 'streams').glob('0.h5.6308233216.*.bin')]}))
PY
