date -Is
python3 -I -B - <<'PY'
import hashlib,json
from pathlib import Path
p=Path('/home/thsxw/mtr_formal_241/evo_nas_s07_a0008/MTR_WOMD_S20261007_NAS.json')
b=p.read_bytes()
h=hashlib.sha256(b).hexdigest()
print(p,h)
if h!='d9edd545fd9221aefc9dddcf1c26357ffecdb98706e9e92a9f910c15d998a56a':raise SystemExit(2)
lines=b.decode().splitlines()
for i in (305,375,1413,1414,1415,1416): print(i,lines[i-1].strip())
a=json.loads(b)
print(json.dumps(a['mtr']['order'],sort_keys=True))
PY
