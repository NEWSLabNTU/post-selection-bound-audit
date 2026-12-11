import hashlib
import json
from pathlib import Path
root = Path(__file__).resolve().parent
out = []
for name, suffix in [('GATE_CL770_PRODUCTION_PREP_01', '_2'), ('SUPPLEMENT_CL770_PRODUCTION_RECOVERY_01', '')]:
    p = root / (name + '.md')
    r = root / ('CLAIMS_' + name + suffix + '.txt')
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    lines = r.read_text(encoding='utf-8-sig').splitlines()
    assert lines[-1] == 'RESULT: PASS'
    assert 'draft sha256 after fill: ' + h in lines
    assert '{{NOW}}' not in p.read_text(encoding='utf-8')
    out.append(dict(path=str(p), sha256=h, receipt=str(r)))
print(json.dumps(out, indent=2))
