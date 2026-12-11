set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
python3 -I -S -B - <<'PY'
import hashlib, json, sys
from pathlib import Path

root = Path('/home/thsxw/cl870_mtr_5090_short/recovery_full')
console = root / 'console.txt'
if console.resolve(True) != console:
    raise ValueError('Noncanonical durable console')
raw = console.read_bytes()
if not any(line.startswith(b'CL870_COMPLETE ') for line in raw.splitlines()):
    raise ValueError('Durable console is missing successful termination')
for mode in ('compute', 'supply'):
    path = root / mode / 'result.json'
    if path.resolve(True) != path:
        raise ValueError('Noncanonical result')
    result = path.read_bytes()
    if json.loads(result)['status'] not in ('complete', 'wall_limit'):
        raise ValueError('Recovered phase is incomplete')
    print('CL870_DURABLE_RESULT_SHA256', mode, hashlib.sha256(result).hexdigest())
print('CL870_DURABLE_CONSOLE_SHA256', hashlib.sha256(raw).hexdigest(), flush=True)
sys.stdout.buffer.write(raw)
PY
