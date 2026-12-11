set -euo pipefail
date -Ins
export PYTHONDONTWRITEBYTECODE=1
python3 -I -S -B - <<'PY'
import json
from pathlib import Path

root = Path('/home/thsxw/cl870_mtr_5090_short/recovery_full')
console = root / 'console.txt'
record = {'console_present': console.is_file()}
for mode in ('compute', 'supply'):
    result = root / mode / 'result.json'
    record[mode] = 'complete' if result.is_file() else ('started' if result.parent.is_dir() else 'pending')
if console.is_file():
    lines = console.read_text(encoding='utf-8', errors='replace').splitlines()
    record['console_bytes'] = console.stat().st_size
    record['supply_measured_steps'] = sum(line.startswith('CL870_SUPPLY_STEP ') for line in lines)
    record['telemetry_rows'] = sum(line.startswith('CL870_TELEMETRY ') for line in lines)
    record['terminal_success'] = any(line.startswith('CL870_COMPLETE ') for line in lines)
    record['error_markers'] = sum(line.startswith(('CL870_RUN_ERROR ', 'Traceback (')) for line in lines)
    record['last_phase'] = next((json.loads(line.partition(' ')[2])['mode'] for line in reversed(lines)
                                 if line.startswith('CL870_PHASE_LAUNCH ')), None)
print('CL870_DURABLE_STATUS', json.dumps(record))
PY
