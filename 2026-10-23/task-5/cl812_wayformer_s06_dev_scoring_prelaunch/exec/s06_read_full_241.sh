nvidia-smi
set -eu
/usr/bin/python3 -ISB - <<'PY'
import hashlib,json
from pathlib import Path
r=Path('/home/thsxw/cl812_s06_rehearsal_01/full_run_01')
for name in ['A1.primary/A1.json','F3.primary/F3.json','PROPERTY_9B.json','F3.primary/READ_COUNTS.json']:
    data=(r/name).read_bytes()
    value=json.loads(data)
    print('FILE',name,len(data),hashlib.sha256(data).hexdigest())
    if name.endswith('READ_COUNTS.json'):
        print('READS',value['count'],len(set(value['windows'])))
    elif name.endswith('A1.json'):
        print('IDENTITIES',value['identities_sha256'])
    else:print('VALUE',name,data.decode().strip())
PY
