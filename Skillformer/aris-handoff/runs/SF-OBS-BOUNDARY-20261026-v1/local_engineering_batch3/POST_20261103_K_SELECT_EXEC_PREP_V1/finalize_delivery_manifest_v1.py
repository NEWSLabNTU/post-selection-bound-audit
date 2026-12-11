"""Local archival helper; no policy operations or network."""
import hashlib,json,sys
from pathlib import Path
root=Path(r'D:\Codex\Skillformer')
package=Path(sys.argv[1]).resolve();evidence=Path(sys.argv[2]).resolve()
assert package.is_relative_to(root) and evidence.is_relative_to(root/'test-evidence')
files={}
for p in list(package.rglob('*'))+list(evidence.rglob('*')):
    if p.is_file() and p.name!='MANIFEST_V1.json' and '__pycache__' not in p.parts:
        raw=p.read_bytes();files[p.relative_to(root).as_posix()]={'size_bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
with (package/'MANIFEST_V1.json').open('xb') as f:
    f.write((json.dumps({'status':'LOCAL_PREPARATION_CLAUDE_REVIEW_PENDING','files':files,'self_excluded':True},sort_keys=True,indent=2)+'\n').encode())
for name in ['DELIVERY_REPORT_V1.md','MANIFEST_V1.json','CLAUDE_REVIEW_REQUEST_V1.md']:
    p=package/name;print(str(p),hashlib.sha256(p.read_bytes()).hexdigest())
