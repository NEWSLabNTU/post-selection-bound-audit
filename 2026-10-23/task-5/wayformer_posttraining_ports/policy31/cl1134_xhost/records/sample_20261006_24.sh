nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('c8d3c976c135fb0c79679577fa79338c09d393199fbe8c3f7e7cbcf5852a7062', '5dade70c305b05ac7f2c073d762d0aa77313bfa306dc278f02ddd219d41c2a15'), ('71c0a640661356b50a055c880b32b10247df8c919d3d033eda2999e3fcb870c5', 'e2417c2b31868b7b5d15544ff1425d1bb0a9c6030d053421649bcc921a1eede1'), ('1c5b23519e9d3b697403f5c88e1ca11f7242be3cba0c380acd7851aa213d3f3b', 'baecc423c33ba5db84df2db0d05d7d7b8cc5e2144f068e81ed98d2b8130bf323'), ('1c213cb60535238af5392fe4221707c9fb6b07228b8be8d814e74aeb7effbc81', '341deda0d19a12f95aa5cca557d133686f5b84173728ad8ad3f247bb27c9f508'), ('01705bb86a3447203b00d289c524e070b650d3144fe130acd556db9b590f15bc', '0203240cf8fd2c81d4f4f8a21bb8035b7db1b3cbdb093be3cb944b0e4ea3f56e'), ('be76dfcef69d202e7ec4cee5f9afdb48504806910bd9ae20ea941f46e70d6665', '79c7a2e2b7b3433985041c221670450566fe280787427ca7f0f395e39bbc82c6'), ('cd9982a3798b4fdf286f57713713524e9bcae57aa856eeae9f17695bdaa3ca0e', '6c7584c02d0dfbf1ed094a6321301ad20552b0b8b82d84f0b21141dbf026fff6')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
