nvidia-smi
set -eu
/usr/bin/python3 -ISB - <<'PY'
import hashlib
import json
from pathlib import Path
base=Path('/home/thsxw/cl812_s06_rehearsal_01')
for name in ['full_run_01/A1.primary/A1.json','full_run_01/F3.primary/F3.json','full_run_01/PROPERTY_9B.json',
             'full_run_01/F3.primary/ACCESS.json','full_run_01/F3.primary/READ_COUNTS.json',
             'paired_run_01/PARTIAL_TRANSFER_ACCEPTANCE.json','paired_run_01/actual_partial_818.launch.json']:
    data=(base/name).read_bytes()
    value=json.loads(data)
    print('FILE',name,len(data),hashlib.sha256(data).hexdigest())
    if name.endswith('A1.json'):
        print('A1',value['identities_sha256'])
    elif name.endswith('READ_COUNTS.json'):
        print('COUNTS',value['count'],len(set(value['windows'])))
    else:
        print('VALUE',name,data.decode().strip())
PY
