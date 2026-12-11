nvidia-smi
set -eu
/usr/bin/python3 -ISB - <<'PY'
from hashlib import sha256
import json
from pathlib import Path
p=Path('/home/thsxw/cl812_s06_production_01')
rc=json.loads((p/'PREPARATION.json').read_bytes())
for key,entry in [('PLAN',rc['registration']['registration']),('A1',rc['a1']['receipt']),('GROUPS',rc['map']['groups'])]:
    path=Path(entry['path'])
    assert path.resolve()==path and p in path.parents
    raw=path.read_bytes()
    actual=sha256(raw).hexdigest()
    print('FILE',key,path,len(raw),'expected',entry['sha256'],'observed',actual)
    assert actual==entry['sha256']
    if key=='A1':print('A1_BYTES',raw.hex())
    if key=='GROUPS':
        groups=json.loads(raw)
        print('GROUP_COUNTS',len(groups),len(set(groups.values())))
        assert len(groups)==len(set(groups.values()))==2915
PY
