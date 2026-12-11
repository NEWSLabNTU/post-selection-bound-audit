set -eu
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
"$PY" -I -B - <<'PYEOF'
import hashlib
import json
from pathlib import Path

receipt = Path('/mnt/evo/thsxw/cl436_a_dev35_02/audit/CONTROL_RECEIPT.json')
if receipt.resolve(strict=True) != receipt:
    raise SystemExit('control receipt path mismatch')
data = receipt.read_bytes()
digest = hashlib.sha256(data).hexdigest()
if digest != 'c1fb8d936344e1fc5b887332c821e0d976393b38ae80e37f3b92bc7ad3e50503':
    raise SystemExit('control receipt digest differs from request 5908')
capacity = json.loads(data).get('cl888_final_capacity', {})
fields = ('free_evo_bytes', 'written_bytes', 'allocated_bytes')
selected = {key: capacity[key] for key in fields if key in capacity}
if any(type(value) is not int or value < 0 for value in selected.values()):
    raise SystemExit('invalid recorded capacity field')
print(json.dumps({'receipt': str(receipt), 'sha256': digest,
                  'cl888_final_capacity': selected,
                  'missing': [key for key in fields if key not in selected]}, sort_keys=True))
PYEOF
