nvidia-smi -L
set -euo pipefail
date -Ins
hostname
cd /tmp3/thsxw_cl722_supp06_20261129
df -B1 --output=source,avail,target .
/usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import json
import os
import re
from pathlib import Path


root = Path('/tmp3/thsxw_cl722_supp06_20261129')
assert Path.cwd() == root and root.resolve(strict=True) == root and os.getuid() == 1000090
complete = sorted(root.glob('train-s02-batch-*/complete.json'))
old = root / 'train-s02-batch-0009'
assert old.resolve(strict=True) == old
receipts = []
for p in (old/'chunks').glob('0.h5.*.json'):
    row = json.loads(p.read_bytes())
    assert row['name'] == '0.h5' and re.fullmatch(r'[0-9a-f]{64}', row['sha256'])
    receipts.append((row['offset'], row['bytes']))
offsets = sorted(receipts)
assert offsets == [(i * 128 * 2**20, 128 * 2**20) for i in range(len(receipts))]
size = sum(s for _, s in offsets)
state = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
data = json.loads(state.read_bytes())['runs']['formal-s20261008-v1']
pid = data.get('pid')
proc = Path(f'/proc/{pid}')
active = proc.is_dir() and proc.stat().st_uid == os.getuid()
receiver = root/'relay_receipt_142_candidate.py'
expected = 'bf8d668c03e65fa0c691bc60917b7e4c87d6273eabf7e38cde2fe0030686da6d'
actual = hashlib.sha256(receiver.read_bytes()).hexdigest() if receiver.is_file() else None
print('SUPP10_RELAY_PREFLIGHT', json.dumps({'complete': [p.parent.name for p in complete], 'prior_chunks': len(receipts),
      'prior_prefix_bytes': size, 'state': data['state'], 'card': data['card'], 'pid': pid, 'same_owned_pid_present': active,
      'config_sha256': data.get('config_sha256'), 'normal_finish_record': data.get('result') if not active else None,
      'new_receiver_expected_sha256': expected, 'new_receiver_observed_sha256': actual,
      'continuation_root_present': (root/'relay_supp08_v1').exists()}, sort_keys=True))
PY
date -Ins
