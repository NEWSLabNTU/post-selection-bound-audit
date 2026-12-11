set -eu
/usr/bin/python3 - <<'PY'
from pathlib import Path
import base64,hashlib,json
d=Path('/home/thsxw/cl812_s06_production_01/real_f3_06_01')
sha=lambda b:hashlib.sha256(b).hexdigest()
b=(d/'ACCESS_LOG.md').read_bytes()
split=373832
assert sha(b[:split])=='25df09410e5a026ad764e186b835b7476409031f8705ba28ed1cac15e8575c79'
def record(n):
 p=d/n
 if not p.is_file(): return None
 raw=p.read_bytes()
 return {'sha256':sha(raw),'bytes':base64.b64encode(raw).decode()}
print(json.dumps({'prefix_sha256':sha(b[:split]),'log_sha256':sha(b),'suffix':base64.b64encode(b[split:]).decode(),'files':{n:record(n) for n in ['primary/F3.json','backup/F3.json','primary/ACCESS.json','primary/READ_COUNTS.json']}}))
PY
