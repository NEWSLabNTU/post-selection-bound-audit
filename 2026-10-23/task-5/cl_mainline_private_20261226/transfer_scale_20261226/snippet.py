from pathlib import Path
from hashlib import sha256
import re,json
p=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
for i,l in enumerate(p.open('rb'),1):
    if i!=9349:continue
    t=json.loads(l)['payload']
    s=t.get('input') or t.get('arguments')
    h=sha256(s.encode()).hexdigest()
    expected='b8d613cf4567360f47a560e129448556427a3f10ce32f9da42a2b96de607df11'
    print(i,'observed',h,'expected',expected)
    if h!=expected:raise ValueError()
    print('tool prefix',s[:90])
    for m in re.finditer(r'\brm\b',s,re.I):print(repr(s[m.start()-64:m.end()+60]))
    break