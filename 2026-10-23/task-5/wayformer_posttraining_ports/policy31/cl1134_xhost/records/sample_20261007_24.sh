nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s07_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('c8d3c976c135fb0c79679577fa79338c09d393199fbe8c3f7e7cbcf5852a7062', '08744355053270ada88f867a99f02be1dd4cd765a80f407b3045f01f894b2ab0'), ('71c0a640661356b50a055c880b32b10247df8c919d3d033eda2999e3fcb870c5', '6da6092d33d9800be973bdc64a990bd99ddf13b3883e7ae31a6f7c69baf79223'), ('1c5b23519e9d3b697403f5c88e1ca11f7242be3cba0c380acd7851aa213d3f3b', '29cd5fcf230bdb942ff2947385f5d81049abad45a3f41d08b940e6a0e6236feb'), ('1c213cb60535238af5392fe4221707c9fb6b07228b8be8d814e74aeb7effbc81', 'c41d69b758ce5ff74dba1f671e90966487600230882058888b6ef6caf844bc6c'), ('01705bb86a3447203b00d289c524e070b650d3144fe130acd556db9b590f15bc', '4a1a1b6e6a46512cc6b458f975f0f0e0de66291e277e7adc361acac9069005a8'), ('be76dfcef69d202e7ec4cee5f9afdb48504806910bd9ae20ea941f46e70d6665', '9fe7199fb5711cedf133378221f1cf3cb403b9773e4216ebd180daa68960b940'), ('cd9982a3798b4fdf286f57713713524e9bcae57aa856eeae9f17695bdaa3ca0e', '8c4e0b7292c05d19df9a2e8750a67ca2f713b60896d00128cada191d892e161b')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
