"""Package the already frozen standalone checks for deployment next to the candidate."""
from base64 import b64encode
from hashlib import sha256
from pathlib import Path

task = Path(__file__).resolve().parents[1]
data = (task/'exec/check_delivery.py').read_bytes()
checksum = sha256(data).hexdigest()
script = f"""nvidia-smi
set -eu
umask 077
/usr/bin/python3 -ISB - <<'PY'
from base64 import b64decode
from pathlib import Path
from hashlib import sha256
p = Path('/home/thsxw/cl812_s06_rehearsal_01/check_delivery.py')
b = b64decode('{b64encode(data).decode()}', validate=True)
assert sha256(b).hexdigest() == '{checksum}'
with p.open('xb') as f:
    f.write(b)
print('AUDIT', p, 'expected', '{checksum}', 'observed', sha256(p.read_bytes()).hexdigest())
assert sha256(p.read_bytes()).hexdigest() == '{checksum}'
PY
"""
with (task/'records/S05_AUDIT_241.sh').open('x',encoding='ascii',newline='\n') as f:
    f.write(script)
