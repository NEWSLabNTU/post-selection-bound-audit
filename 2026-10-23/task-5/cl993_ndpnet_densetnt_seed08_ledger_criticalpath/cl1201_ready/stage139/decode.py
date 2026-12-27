import base64,hashlib,tarfile,re
from pathlib import Path
p=Path(__file__).resolve().parent
src=p.parents[1]/'n0_entry/records/cl1201_sendenv133_15103600'
f=p/'archives/runtime.tar.gz'
expect={}
with src.open('rb') as g:
 for line in g:
  if line.startswith(b'TAR_BEGIN'): break
  if re.match(b'^[a-f0-9]{64}  ',line):expect[line[66:].decode().strip()]=line[:64].decode()
 with f.open('xb') as dst:
  for line in g:
   if line.startswith(b'TAR_END'):break
   dst.write(base64.b64decode(line.strip(),validate=True))
 print('TERMINAL',g.read()[-180:])
def sha(g):
 h=hashlib.sha256()
 for b in iter(lambda:g.read(4194304),b''):h.update(b)
 return h.hexdigest()
got={}
with tarfile.open(f,'r|gz') as t:
 for m in t:
  if m.isdir(): continue
  if not m.isfile() or '..' in m.name.split('/') or m.name.startswith('/'):raise ValueError(m.name)
  got[m.name]=sha(t.extractfile(m))
print('CHECK',len(expect),len(got),got==expect)
if got!=expect:raise SystemExit('CONFLICT')
with (p/'records/env133.sha256').open('x',encoding='utf8',newline='') as g:
 for k,v in expect.items(): print(v+'  site/'+k,file=g)
print(f.stat().st_size,sha(f.open('rb')),src.stat().st_size)
