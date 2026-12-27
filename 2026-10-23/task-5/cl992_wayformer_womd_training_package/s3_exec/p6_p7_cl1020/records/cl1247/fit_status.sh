set -eu
date -Is
python3 -I -S -B - <<'PY'
import json,hashlib,re
from pathlib import Path
p=Path('/home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json')
raw=p.read_bytes()
print(p,hashlib.sha256(raw).hexdigest())
doc=json.loads(raw)
for k,v in doc.items():
    if re.search(r'(^|_)(rc|code|exit|success|finished|completed|returncode|return|status|ok|end|passed|done|result|run_id|phase|state|terminal)($|_)',k,re.I) and isinstance(v,(bool,int,str)):
        print(k,str(v)[:90])
PY
