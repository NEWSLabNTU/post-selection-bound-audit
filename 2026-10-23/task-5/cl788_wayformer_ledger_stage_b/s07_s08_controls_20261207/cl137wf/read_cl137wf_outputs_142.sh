#!/usr/bin/env bash
set -eu
# Read-only readback of the CL137 port run (form of the derived read_control_outputs_142.sh). Digests every file of
# execution/, run/ (outputs/*.npz included, by path and digest only) and plan/; prints the small records whole.
nvidia-smi -L
nice -n 15 ionice -c 2 -n 7 /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json
root=Path('/tmp3/thsxw_wf/cl788/cl137wf_s07_20261207_01')
def digest(p):
    h=sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1<<24),b''):h.update(b)
    return h.hexdigest()
metadata={};inventory=[];lines={}
for folder in ('execution','run','plan'):
    d=root/folder
    if not d.is_dir():continue
    for p in sorted(d.rglob('*')):
        if not p.is_file():continue
        inventory.append(dict(path=str(p),bytes=p.stat().st_size,sha256=digest(p)))
        if p.name in ('LAUNCH.json','run_ADMISSION.json','run_LAUNCH.json','run_EXIT.json','TERMINAL.json','ERROR.json','LOADED.json','GPU_MEMORY.json','CL137WF_RECEIPT.json'):
            metadata[str(p.relative_to(root))]=json.loads(p.read_bytes())
        if p.name in ('ACTIONS.jsonl','FORWARD_EVENTS.jsonl'):
            with p.open('rb') as f:lines[str(p.relative_to(root))]=sum(1 for _ in f)
    for p in sorted(d.glob('*.stdout.txt')):
        metadata[str(p.relative_to(root))]=p.read_text(errors='replace')[-6000:]
    for p in sorted(d.glob('*.stderr.txt')):
        if p.stat().st_size:metadata[str(p.relative_to(root))]=p.read_text(errors='replace')[-12000:]
print('CL137WF_READBACK',json.dumps(dict(at=datetime.now().astimezone().isoformat(),metadata=metadata,inventory=inventory,line_counts=lines),sort_keys=True))
PY
