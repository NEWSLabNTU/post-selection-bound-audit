set -eu
/usr/bin/python3 - <<'PY'
from pathlib import Path
import base64,hashlib,json
r=Path('/home/thsxw/cl812_s06_production_01/real_score_06_01')
sha=lambda b:hashlib.sha256(b).hexdigest()
b=(r/'ACCESS_LOG.md').read_bytes()
assert sha(b[:374339])=='69f82dc01c978ee0825cc45b83df254f48f4c048da2cca7fc821962273e45bab'
allowed=['primary/ACCESS.json','primary/READ_COUNTS.json','primary/FORMAL_RADII_RECEIPT.json','primary/CERTIFICATE_RADII_RECEIPT.json']
for side in ('primary','backup'):
 for role in ('formal','certificate'):
  allowed.extend(side+'/'+role+'/'+f for f in ('RECEIPT.json','INVALID_WINDOWS.json'))
files={}
for name in allowed:
 p=r/name
 if p.is_file():
  raw=p.read_bytes()
  files[name]={'sha256':sha(raw),'bytes':base64.b64encode(raw).decode()}
print(json.dumps({'prefix':sha(b[:374339]),'sha256':sha(b),'suffix':base64.b64encode(b[374339:]).decode(),'files':files,'failure_files':[p.name for p in (r/'primary').glob('*FAILURE*.json')]}))
PY
