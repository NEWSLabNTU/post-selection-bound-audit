from pathlib import Path
from hashlib import sha256
import json
rec=Path(__file__).resolve().parent
print(sha256(Path(__file__).read_bytes()).hexdigest())
v=json.loads((rec/'continuation_h.json').read_text('utf-8'))
print('keys',list(v['files']))
print('calls',v['log'][:3])
print('raw tail',(rec/'continuation_scan.txt').read_text('utf-8-sig').splitlines()[-1])
for n in ('visible_h.json','audit_h.py','audit_h.txt','premises_h.tsv','continuation_roles.tsv'):
    p=rec.parent/n if n.endswith('.py') else rec/n
    print(n,p.exists(),sha256(p.read_bytes()).hexdigest() if p.exists() else '')
print(sha256(Path(__file__).read_bytes()).hexdigest())
