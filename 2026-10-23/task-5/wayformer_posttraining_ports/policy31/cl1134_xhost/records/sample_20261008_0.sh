nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s08_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('298784bfb6b5a050c0b127107902a38ff2ffe2903c09db4e63932dc2cc01aaac', 'd3ca47447388f8de4c4a08dae5ad210a78a2bd22c79edef60509838a421bcf94'), ('bc26d00f079bf93417630dbe41c5a796c6bd5bef29a9fc02c18bdf666effa9e3', '7b082171cf65cb094081d08910c68665486ea6a3ef5485b94e8526ffd1dbeb6f'), ('77b17ca113db3d88de17f98db50e47f61a7cc1d744c49d4a200c34bb6313ef16', '5ec18128bf9c26bdd96275b480061c16e968ca606e5aedb62d1181c6bea3921d'), ('266960b1b11821393af6bbea06885e251d563557991b571df7c3851e485c10f2', 'f3e4d3139776cb4d8cc2d449198289ac74b098fa57e8526409fee6177eb08a6f'), ('2ee0662e200c4560203f1a9f3045b8ddd884f3d2108b3a5119778e96a0de7de0', 'b7f030dcdf2f958bca5b3794446c236a0ff20c555675a1d19421234da412ac91'), ('4d89373b3303bf3a848a1ae03408c52da84a021b9d7b94f2cab44cb63006e746', '4fa8ef969d48a0fa2296d6504c0c28e181094d3db410c04bf9d7dd8b5d3ba757'), ('0b96428cfcb41e870b29a32649bafdba6193a3665e4b090c370e32e85798b138', '29bcf574ab2d138dead4f5b83ac5ded483c21595c9cef15e52d07aa360fe1228'), ('a286f3eb087ccbede9955817d7719d862bb9646d1547860c559a0516640b3155', '68532738b0feb87991d843f123c1a67d2e4b643e6f4b2bb0a0c640eb4f3eeeb6')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
