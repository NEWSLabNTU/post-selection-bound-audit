import hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parent
p=root/'GATE_AND_SUPPLEMENT_CL770_RECOVERY_01.md'
r=root/'CLAIMS_GATE_AND_SUPPLEMENT_CL770_RECOVERY_01.txt'
h=hashlib.sha256(p.read_bytes()).hexdigest()
lines=r.read_text(encoding='utf-8-sig').splitlines()
assert lines[-1]=='RESULT: PASS' and 'draft sha256 after fill: '+h in lines
assert '{{NOW}}' not in p.read_text(encoding='utf-8')
print(json.dumps({'path':str(p),'sha256':h,'receipt':str(r)},indent=2))
