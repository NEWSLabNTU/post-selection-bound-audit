#!/usr/bin/env bash
set -eu
nvidia-smi -L
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json
root=Path('/tmp3/thsxw_wf/cl788/controls_s08_20261207_01')
metadata={};inventory=[]
for folder in ('execution','t3','batch'):
    d=root/folder
    if not d.is_dir():continue
    for p in sorted(d.rglob('*')):
        if not p.is_file():continue
        inventory.append(dict(path=str(p),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest()))
        if p.name in ('LAUNCH.json','TERMINAL.json','ERROR.json','LOADED.json','GPU_MEMORY.json','POSITIVE_CONTROL.json','T3_RECEIPT.json','CHANGED_BATCH_RECEIPT.json','t3_EXIT.json','batch_EXIT.json'):
            metadata[str(p.relative_to(root))]=json.loads(p.read_bytes())
    for p in sorted(d.glob('*.stdout.txt')):
        text=p.read_text(errors='replace');metadata[str(p.relative_to(root))]=text[-6000:]
    for p in sorted(d.glob('*.stderr.txt')):
        if p.stat().st_size:metadata[str(p.relative_to(root))]=p.read_text(errors='replace')[-12000:]
print('S08_CONTROL_READBACK',json.dumps(dict(at=datetime.now().astimezone().isoformat(),metadata=metadata,inventory=inventory),sort_keys=True))
PY
