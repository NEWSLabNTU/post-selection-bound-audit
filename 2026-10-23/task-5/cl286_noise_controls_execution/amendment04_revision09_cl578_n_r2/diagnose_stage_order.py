"""Raw local evidence for the first failed stage reload; no repairs or verdicts."""
from pathlib import Path
import hashlib,json
C=Path(__file__).resolve().parent;R=C/'records';folder=R/'resume_tests/i/stages'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=[]
for p in sorted(folder.glob('*.json')):
    rows.append(dict(name=p.name,sha256=sha(p),raw=p.read_text(encoding='utf-8')))
with (R/'STAGE_ORDER_RAW.json').open('x',encoding='utf-8') as f:json.dump(dict(folder=str(folder),lexical_order=rows,script_sha256=sha(Path(__file__))),f,indent=2)
for row in rows:print(json.dumps(row),flush=True)
