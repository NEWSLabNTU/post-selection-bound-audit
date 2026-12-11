"""Generate only the append-only delivery manifest, never a run approval."""
import hashlib
import json
from pathlib import Path

root=Path(__file__).resolve().parent
dest=root/'VERSION_MANIFEST.json'
files=[]
for p in sorted(root.rglob('*')):
    if p.is_file() and p!=dest:
        files.append({'path':p.relative_to(root).as_posix(),'bytes':p.stat().st_size,
                      'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
with dest.open('x',encoding='utf-8') as f:
    json.dump({'schema':'task-d-delivery-manifest-v1','files':files},f,sort_keys=True,indent=2)
    f.write('\n')
print(json.dumps({'files':len(files),'manifest_sha256':hashlib.sha256(dest.read_bytes()).hexdigest()}))
