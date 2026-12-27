from pathlib import Path
import json,hashlib,difflib
a=Path(__file__).resolve().parents[1];d=a/'join30'
sha=lambda b:hashlib.sha256(b).hexdigest()
wire=lambda x:json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def read(n,pin):
 b=(a/n).read_bytes()
 assert sha(b)==pin
 return b
m=json.loads(read('FILES.json','0275e89abc463ebf97a8b49cd8b97b1e3f1de4ee28ef422fa1cb53f99406c40f'))
o=json.loads(read('outer30.json','25534252d18b0a4a2215f7fb1d56519ea040377cda32c0c9898585a0af570a75'))
diff=[]
def put(n,b):
 p=d/n;p.parent.mkdir(exist_ok=True,parents=True)
 with p.open('xb') as f:f.write(b)
 assert p.read_bytes()==b
 return sha(b)
def change(n,b,edits):
 v=b
 for x,y in edits:
  assert v.count(x)==1
  v=v.replace(x,y)
 if v!=b:diff.extend(difflib.unified_diff(b.decode().splitlines(True),v.decode().splitlines(True),'original/'+n,'join30/'+n))
 return put(n,v)
d.mkdir()
for n,h in m.items():
 k='tree/'+n
 m[n]=change(k,read(k,h),[(b'self.main=cfg,main,ident(cfg),main',b'self.main=cfg,ident(cfg),main')] if n=='registrar24.py' else [])
pin=put('FILES.json',(json.dumps(m,indent=1,sort_keys=True)+'\n').encode())
for n,h in o.items():
 k='outer30/'+n
 o[n]=change(k,read(k,h),[(b'T=D.parents[2]',b'T=D.parents[3]'),(sha((a/'FILES.json').read_bytes()).encode(),pin.encode())] if n=='pc24.py' else [])
print('FILES',pin,'outer30',put('outer30.json',wire(o)))
for host in ['118','241']:
 old=json.loads((a/('outer30_'+host+'.json')).read_bytes())
 cur={n:(o if n in o else m)[n] for n in old}
 print(host,len(cur),[n for n in cur if cur[n]!=old[n]],put('outer30_'+host+'.json',wire(cur)))
print('diff',put('delta.diff',''.join(diff).encode()))
