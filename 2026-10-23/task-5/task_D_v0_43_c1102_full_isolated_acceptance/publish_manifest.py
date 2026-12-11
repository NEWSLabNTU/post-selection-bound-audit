import hashlib,json
from pathlib import Path
r=Path(__file__).resolve().parent
files=[{'path':p.relative_to(r).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(r.rglob('*')) if p.is_file()]
with (r/'VERSION_MANIFEST.json').open('x',encoding='utf-8') as f:json.dump({'files':files,'production_authorized':False,'status':'BLOCKED_NO_RETRY'},f,indent=2)
print(json.dumps({'files':len(files),'manifest_sha256':hashlib.sha256((r/'VERSION_MANIFEST.json').read_bytes()).hexdigest()}))
