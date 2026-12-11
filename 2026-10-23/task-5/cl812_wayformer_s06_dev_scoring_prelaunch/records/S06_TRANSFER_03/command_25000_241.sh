set -eu
/usr/bin/python3 -ISB - <<'CL812'
from pathlib import Path
import hashlib,json
d=Path('/home/thsxw/cl812_s06_rehearsal_01/ledgers')
m={}
for role in ['pair_formal','pair_certificate','formal','partial']:
    p=Path('/home/thsxw/cl812_s06_rehearsal_01/s06_batches_03' if role=='partial' else '/home/thsxw/cl812_s06_rehearsal_01/s06_batches_02')
    m.update(json.loads((p/(role+'.verified.json')).read_bytes()))
b=json.dumps(m,sort_keys=True).encode()
h=hashlib.sha256(b).hexdigest()
assert h=='6a3eb32b8909eb05e30761bca2108741e6aeead42055dc9ac8841f85ac2e623b'
with (d/'verified.json').open('xb') as f:f.write(b)
print('VERIFIED',len(m),28578608012,h)

CL812
