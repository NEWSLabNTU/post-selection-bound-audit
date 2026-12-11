"""Local immutable delivery listing; no execution, network or scientific imports."""
import hashlib
import json
from pathlib import Path
root=Path(__file__).resolve().parent
files={p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
       for p in sorted(root.rglob('*')) if p.is_file() and p.name!='DELIVERY_FILES.json'}
(root/'DELIVERY_FILES.json').write_text(json.dumps({'files':files},ensure_ascii=True,indent=2)+'\n',encoding='ascii')
print(json.dumps({'delivery_files':len(files),'delivery_manifest_sha256':hashlib.sha256((root/'DELIVERY_FILES.json').read_bytes()).hexdigest(),
                 'handoff_sha256':files['HANDOFF.json'],'uncovered_sha256':files['UNTESTED.json']}))
