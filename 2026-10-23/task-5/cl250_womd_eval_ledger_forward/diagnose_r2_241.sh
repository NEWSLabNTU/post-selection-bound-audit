#!/usr/bin/env bash
nvidia-smi || exit 30
set -euo pipefail
python3 -B - <<'PY'
import json
from pathlib import Path

root = Path('/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r2')
out = {}
for name in ('START_SNAPSHOT.json', 'B0_READY.json', 'STOP_phase_b_r2'):
    path = root/name
    if path.exists():
        out[name] = json.loads(path.read_text())
log = root/'gate_20261006_console.log'
if log.exists():
    out['gate_error'] = [line for line in log.read_text(errors='replace').splitlines()
                         if line.startswith(('FileNotFoundError:', 'AssertionError:', 'RuntimeError:'))]
out['gate_npz_files'] = sum(1 for path in root.glob('gate_*/*.npz'))
print('CL250_R2_DIAGNOSIS '+json.dumps(out, ensure_ascii=True))
PY
