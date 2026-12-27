nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s08_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('25b11912c43c05d1cf112516bc568eaf22a0be22c99c95072b9da896a4d78f06', 'd26153edc560eb788a6db3c1403d911f8eee6d1edef1cfbad028a6660fb41966'), ('52ab8ddfa7cc8b74ee748e940930d4977312bfa701379c351b3b9b509a1d6e0f', '6347ce658694b01c0a9a684e1c97f59411f40090676d79607a6b76c906c28652'), ('dad07f199753cca3aca4e0d49d341b7bb8c728df0dee20bbe436ecc68b93f1d8', '1513beffa20d4657bb79ee8d9b7ada31c23df406aba802ebfa603300c46fa514'), ('9e3bc1f7f4767d59fa77ad3ddcca44146301fbe7ea4f48850d703f5596182837', 'e066c22e13864788f887ec6fdacc12a73b831c111765fa4f8a448f05b34eb7db'), ('0ac65ad2ad2ea8c603cb58b9746068e4be321217f86f2206431028bdb34c8c0b', '6819464bb82d8f66497c78c7869751fbda058bd74eb45481fed8bd1663ebd6ea'), ('311390da67a3fda7d86c42925a06b5faa1be8098fc55d4c89d4e5383e64ca5eb', '99f240dd33de5fb038b707be0e3891be570039a8d963eab68c2621c7bc724cd6'), ('17bd83aa7ff8edf7ec0557ca432eeb6bd255321d5889a1cf709195e1b5bfbc91', 'e2849dd478bcef0e82194800c5ac5fd265e10ad73d252afbc77b08f7e0b0768b'), ('4d9b8c307d0d0135beed0812596e17642838975d1059dc2cc4d303882496011b', 'c171a1474b1cafb7dcab9c202a71b88d7eaa5ab3ce25afd5ed41d489900f88cd')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
