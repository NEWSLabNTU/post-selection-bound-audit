import base64,zlib,json,hashlib,os,sys,stat,datetime,re
from pathlib import Path
roots,paths,packages=json.loads(zlib.decompress(base64.b64decode(PAYLOAD)))
assert os.nice(0)==19 and not os.environ['CUDA_VISIBLE_DEVICES'] and sys.flags.dont_write_bytecode
print('OBSERVE',datetime.datetime.now().astimezone().isoformat(),os.nice(0),len(paths),flush=True)
for p in roots:
 ok=Path(p).is_dir() and os.path.realpath(p)==p
 print('ROOT',p,ok,flush=True)
 if not ok:sys.exit(10)
site=Path(roots[0])
def secure(p):
 return os.path.realpath(str(p))==str(p) and p.is_file()
def sha(b):return hashlib.sha256(b).hexdigest()
out={}
for entry in site.iterdir():
 if not entry.name.endswith('.dist-info'):continue
 name=entry.name[:-10].split('-')[0].lower().replace('_','-')
 if name not in packages:continue
 assert name not in out and secure(entry/'METADATA')
 version=next(line.split(': ',1)[1] for line in (entry/'METADATA').read_text('utf8').splitlines() if line.startswith('Version: '))
 p=entry/'RECORD'
 raw=p.read_text('utf8').encode() if secure(p) else None
 out[name]=dict(version=version,path=str(p),sha=sha(raw) if raw is not None else None,text=raw.decode() if raw is not None and name in packages[:15] else None)
files=[]
for i,rel in paths:
 assert i in (0,1,2) and rel and not rel.startswith('/') and '..' not in rel.split('/')
 p=Path(roots[i])/rel
 if not secure(p):
  files.append([str(p),None,None]);continue
 h=hashlib.sha256()
 with p.open('rb') as f:
  st=os.fstat(f.fileno())
  for b in iter(lambda:f.read(4194304),b''):h.update(b)
  assert (st.st_ino,st.st_mtime_ns,st.st_size)==(p.stat().st_ino,p.stat().st_mtime_ns,p.stat().st_size)
 files.append([str(p),h.hexdigest(),st.st_mtime_ns])
b=json.dumps([out,files],sort_keys=True,separators=(',',':')).encode()
print('RESULT',sha(b),len(out),len(files),datetime.datetime.now().astimezone().isoformat())
print('BLOB',base64.b64encode(zlib.compress(b)).decode())
