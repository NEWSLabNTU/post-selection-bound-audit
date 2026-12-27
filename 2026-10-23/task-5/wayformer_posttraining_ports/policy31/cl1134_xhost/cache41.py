from put41 import q,wrapper,sha,send,seeds
import subprocess,sys,time,json,hashlib,base64,re
template="""nvidia-smi --query-gpu=index --format=csv >&2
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
a,b=FIRST,LAST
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
for s in iter(lambda:f.read(3*32768),b''):sys.stdout.buffer.write(base64.b64encode(s)+b'\\n')
PY
"""
for a in range(0,2915,365):
 b=min(a+365,2915)
 tag='cache%04d'%a
 req=q/'records'/(tag+'.sh')
 with req.open('xb') as f:f.write(template.replace('FIRST',str(a)).replace('LAST',str(b)).encode())
 print('GET',a,b,sha(req.read_bytes()),flush=True)
 start=time.monotonic()
 proc=subprocess.Popen([sys.executable,'-B',str(wrapper),'10.4.42.241','--script',str(req),'--timeout','3600'],stdout=subprocess.PIPE)
 meta=None
 for l in proc.stdout:
  if l.startswith(b'[ssh_log]'):meta=l.decode().strip()
 print(meta,'seconds',time.monotonic()-start,flush=True)
 assert proc.wait()==0 and meta and 'rc=0' in meta
 log=wrapper.parent/'ssh_log'/(re.search(r'#(\d+)',meta)[1]+'_10.4.42.241')
 m=json.loads((log/'meta.json').read_bytes())
 assert m['request_sha256']==sha(req.read_bytes()) and m['rc']==0
 p=q/'inputs41'/(tag+'.zip')
 h=hashlib.sha256()
 with (log/'stdout.txt').open('rb') as f,p.open('xb') as out:
  l=f.readline()
  h.update(l)
  _,aa,bb,n,d=l.decode().split()
  assert (a,b)==(int(aa),int(bb))
  for l in f:
   h.update(l)
   out.write(base64.b64decode(l.strip(),validate=True))
 assert h.hexdigest()==m['stdout_sha256'] and p.stat().st_size==int(n) and sha(p.read_bytes())==d
 print('CACHE',p.name,n,d,flush=True)
 send(tag,[('bundles/'+p.name,p,d)])
