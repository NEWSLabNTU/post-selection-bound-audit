nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s07_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('298784bfb6b5a050c0b127107902a38ff2ffe2903c09db4e63932dc2cc01aaac', 'f71d8ca9d7bbf30f9149ed4f4fc6affe7dd02f4dd1b62ee9ad6afc16fcde31c0'), ('bc26d00f079bf93417630dbe41c5a796c6bd5bef29a9fc02c18bdf666effa9e3', '9e4b24286606ba21e6de55cd27da7d49b250af5c3e8fdb7b8a7291bcab48217d'), ('77b17ca113db3d88de17f98db50e47f61a7cc1d744c49d4a200c34bb6313ef16', '3043b5fa30c416e6e098e01ee8069401fdf3f100175b6c37bf56b1204e140fee'), ('266960b1b11821393af6bbea06885e251d563557991b571df7c3851e485c10f2', 'af7fb9b330891e90a2281a0b752e293555e306aa9d4189dda0dcc96823db55d9'), ('2ee0662e200c4560203f1a9f3045b8ddd884f3d2108b3a5119778e96a0de7de0', '35aeef0ef7dd223154c92a9910de30eded52bf62a12b65ee167d2db912944db2'), ('4d89373b3303bf3a848a1ae03408c52da84a021b9d7b94f2cab44cb63006e746', 'a26dffa6fe5b76537d330f65bdd8faced6e3772606e518848fb9fcc19aedb71d'), ('0b96428cfcb41e870b29a32649bafdba6193a3665e4b090c370e32e85798b138', 'f0c00f240355d8e1ec3a6baf37c36f8d3fa1be10296c9659c70b0d3c4b238e08'), ('a286f3eb087ccbede9955817d7719d862bb9646d1547860c559a0516640b3155', 'd3c26034bccf9098c20c811a336b2ccee5a2f98df8e288729e6b6799c2c54685')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
