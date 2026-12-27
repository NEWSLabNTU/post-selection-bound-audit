nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('25b11912c43c05d1cf112516bc568eaf22a0be22c99c95072b9da896a4d78f06', 'fee84961b0a8a1f656c269c3f8d8070c8f1b8d3260f8f9e239a04167097d68e7'), ('52ab8ddfa7cc8b74ee748e940930d4977312bfa701379c351b3b9b509a1d6e0f', '377f92d8884a69ee0dec3f9299c491b1332ce99085a80878358632cf40cba345'), ('dad07f199753cca3aca4e0d49d341b7bb8c728df0dee20bbe436ecc68b93f1d8', '7eec5efe4a5b8fd14db587d76b8233b5ab06a783410b90621723f3403e8f3301'), ('9e3bc1f7f4767d59fa77ad3ddcca44146301fbe7ea4f48850d703f5596182837', '13a588c325913fbfed14b1dbc062538ded41b39f58762b1cc724ee3600f60b45'), ('0ac65ad2ad2ea8c603cb58b9746068e4be321217f86f2206431028bdb34c8c0b', '8814e8e15b9ddcc592cb4a9842a74f8b3853b2652cd67030e15b5deff9b1310a'), ('311390da67a3fda7d86c42925a06b5faa1be8098fc55d4c89d4e5383e64ca5eb', 'b142b01f3058df4b822b7fe2f2a5dd0cffde7754632d488a27650c65f5e97609'), ('17bd83aa7ff8edf7ec0557ca432eeb6bd255321d5889a1cf709195e1b5bfbc91', 'fe95b501dfd2525628155a1ac7506d5349cf4bb44102afd28c9eb5ca7228c621'), ('4d9b8c307d0d0135beed0812596e17642838975d1059dc2cc4d303882496011b', '336837e521f2e95da70ab658be2ed36a1e6780fdfd479aae1d5502859ec375bc')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
