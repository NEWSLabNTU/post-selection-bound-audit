"""Read only the completed CL560 fixture's explicit records."""
from pathlib import Path
import hashlib,json
ROOT=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl560_p7_01')
names=['P7_RESULT.json','P7_BINDING_INVENTORY.json','P7_TIMING.json','P7_ALLOWED_READS.jsonl','p7_remote_case.py','p7_guard_overlay.py','p7_production_tail.py']
out={}
for name in names:
    raw=(ROOT/name).read_bytes()
    value=[json.loads(l) for l in raw.splitlines()] if name.endswith('.jsonl') else json.loads(raw) if name.endswith('.json') else None
    out[name]=dict(path=str(ROOT/name),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),value=value)
print(json.dumps(out))
