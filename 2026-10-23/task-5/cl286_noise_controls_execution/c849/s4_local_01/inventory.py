from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
files=[dict(path=p.relative_to(D).as_posix(),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(D.rglob('*')) if p.is_file()]
with (D/'ARTIFACTS.json').open('x',encoding='utf-8') as f:json.dump(dict(scope='Evidence files existing before report generation',files=files),f,indent=2)
print('files',len(files));print('sha256',hashlib.sha256((D/'ARTIFACTS.json').read_bytes()).hexdigest())
