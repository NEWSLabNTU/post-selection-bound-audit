nvidia-smi --query-gpu=index --format=csv >&2
set -eu
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
nice -n 19 python3 -IBS - <<'PY'
from pathlib import Path
import json,hashlib,re,sys,io,zipfile,base64
root=Path('/home/thsxw/cl788/full01_20261130_s05/full/cache')
assert root.resolve()==root
def read(name,h):
 p=root/name
 assert p.resolve()==p
 b=p.read_bytes()
 assert hashlib.sha256(b).hexdigest()==h
 return b
index=read('INDEX.json','7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d')
rows=json.loads(index)['windows']
a,b=1825,2190
assert len(rows)==2915 and a<b<=len(rows)
f=io.BytesIO()
with zipfile.ZipFile(f,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:
 if not a:z.writestr('INDEX.json',index)
 for r in rows[a:b]:
  w=r['window_id']
  assert re.fullmatch('[a-f0-9]{64}',w)
  z.writestr(w+'.npz',read(w+'.npz',r['shard_sha256']))
print('ARCHIVE',a,b,len(f.getbuffer()),hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for s in iter(lambda:f.read(3*32768),b''):sys.stdout.buffer.write(base64.b64encode(s)+b'\n')
PY
