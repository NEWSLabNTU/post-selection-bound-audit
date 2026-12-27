nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s08_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('c8d3c976c135fb0c79679577fa79338c09d393199fbe8c3f7e7cbcf5852a7062', 'fa4f05bcdb563908ea19094d4339a5e8c765c66d2f600c906296b6320a0ddf8f'), ('71c0a640661356b50a055c880b32b10247df8c919d3d033eda2999e3fcb870c5', 'e2efc9744d802e240fabab88508ac1a839a8b909e4f7bfc6c74e8a6683f53b95'), ('1c5b23519e9d3b697403f5c88e1ca11f7242be3cba0c380acd7851aa213d3f3b', 'bfe2e7f5a5208fa15ff14b48e245ecebf06e4301608dec4410392171e34c0411'), ('1c213cb60535238af5392fe4221707c9fb6b07228b8be8d814e74aeb7effbc81', 'f3a3f4cd0eaf02241da02e8e580ecc10ed0440a53381cea60f5cf8b0cdaaeabd'), ('01705bb86a3447203b00d289c524e070b650d3144fe130acd556db9b590f15bc', '49367b38ea4537e01df2e3215fb09f348ca235d96aa8221d2160bb43425cf6b3'), ('be76dfcef69d202e7ec4cee5f9afdb48504806910bd9ae20ea941f46e70d6665', '92a4c19f06aef1ba0164960d89ea8406cd230093c73d7ec0c94962bdf12ca642'), ('cd9982a3798b4fdf286f57713713524e9bcae57aa856eeae9f17695bdaa3ca0e', '42546af98ca6ac72a1f8a7c33e9cf4280c5344fbff4503529fb93e0d783e7ef6')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
