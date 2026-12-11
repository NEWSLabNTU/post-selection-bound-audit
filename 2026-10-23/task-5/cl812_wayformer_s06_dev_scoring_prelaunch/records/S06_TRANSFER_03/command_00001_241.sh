set -eu
/usr/bin/python3 -ISB - <<'CL812'
from pathlib import Path
import hashlib,json,time
p=Path('/home/thsxw/cl812_s06_rehearsal_01/s06_batches_02')/'formal.verified.json'
for _ in range(120):
    if p.is_file() and p.stat().st_size==860196:break
    time.sleep(10)
b=p.read_bytes()
h=hashlib.sha256(b).hexdigest()
assert h=='6c2945075b801e945829e585ebabb4dc8897031436339587f63928de304618d9',(h,'6c2945075b801e945829e585ebabb4dc8897031436339587f63928de304618d9')
m=json.loads(b)
root=Path('/home/thsxw/cl812_s06_rehearsal_01/ledgers')
assert set(m)=={'formal/'+f.name for f in (root/'formal').iterdir()}
assert set((root/'partial').iterdir())==set()
print('FORMAL_CONFIRMED',len(m),sum((root/k).stat().st_size for k in m),h,m['formal/INDEX.json'])

CL812
