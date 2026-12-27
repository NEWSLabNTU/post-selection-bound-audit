nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('298784bfb6b5a050c0b127107902a38ff2ffe2903c09db4e63932dc2cc01aaac', '0e670d407929eff5a8648f63e78dcd974f68ff4d3101fb238946906272fbdeca'), ('bc26d00f079bf93417630dbe41c5a796c6bd5bef29a9fc02c18bdf666effa9e3', '815d37079f5637703c41efd2cbca0567711d635a8a3eaa449af8f5841e6ff5a6'), ('77b17ca113db3d88de17f98db50e47f61a7cc1d744c49d4a200c34bb6313ef16', '3e4a364514fd668920dc55cbf18f47dd2e88d405893d279541610ba83ea443eb'), ('266960b1b11821393af6bbea06885e251d563557991b571df7c3851e485c10f2', 'd1d78011543ee273eb11cc7b85e9fa9009b6d2368274f01231cda5e1f39c8680'), ('2ee0662e200c4560203f1a9f3045b8ddd884f3d2108b3a5119778e96a0de7de0', 'b4c61082158b186c9ec14a91835101e24f1d239be00e925e6f77679ff510203a'), ('4d89373b3303bf3a848a1ae03408c52da84a021b9d7b94f2cab44cb63006e746', '84eda6567fd66f69cc0fcfe72e94c8b261e4029636f23eb50df4b298c7ad7263'), ('0b96428cfcb41e870b29a32649bafdba6193a3665e4b090c370e32e85798b138', 'c4af054c021ad98d023f2b19bbf7fcc7ac71f578a9690cbb4b7827fa8b3257d8'), ('a286f3eb087ccbede9955817d7719d862bb9646d1547860c559a0516640b3155', 'd29bb7b71f34454d838b3650ea7a9b3fc09dc91dfc23ca4c3fdd311dc3970e15')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
