nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s07_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('25b11912c43c05d1cf112516bc568eaf22a0be22c99c95072b9da896a4d78f06', 'ecd275c775fbc007c42687a3a6be467027919ff8cd78f08ed70d6e8e119f27e6'), ('52ab8ddfa7cc8b74ee748e940930d4977312bfa701379c351b3b9b509a1d6e0f', '4aecdee6fc7701c136d912cd9254459ecb21890e4c65eb0af52bea8992650240'), ('dad07f199753cca3aca4e0d49d341b7bb8c728df0dee20bbe436ecc68b93f1d8', 'c6b78421971f00bf7916613228f1164e4f927a9966dc7a81fd76eb4063a7a38b'), ('9e3bc1f7f4767d59fa77ad3ddcca44146301fbe7ea4f48850d703f5596182837', 'd4be72cc7124b945630dd0f4a1f40bccaed5a63a311b57469378d3f9cafa2f11'), ('0ac65ad2ad2ea8c603cb58b9746068e4be321217f86f2206431028bdb34c8c0b', '70f8269a6957ef6e26596bef64b4130876ec01e7751f688e1094f305c910993d'), ('311390da67a3fda7d86c42925a06b5faa1be8098fc55d4c89d4e5383e64ca5eb', '3a61c87915a3ed0b6f7b4ab9a7c976433f0059a9a1974a4bf95f1eec82a71db7'), ('17bd83aa7ff8edf7ec0557ca432eeb6bd255321d5889a1cf709195e1b5bfbc91', '8c8a29d58d4f9d0ba24cfeaed61059fa633b42a1d391920d5daaaa60fa7ce277'), ('4d9b8c307d0d0135beed0812596e17642838975d1059dc2cc4d303882496011b', '593795fa4d3fbc6e263dc2f7757d032fe0050aa75c91b27e26b53a8744ab14ef')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
