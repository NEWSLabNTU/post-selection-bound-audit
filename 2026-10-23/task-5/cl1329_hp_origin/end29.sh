set -eu
/usr/bin/python3 -IBS - <<'PY'
import os,stat,socket,json,hashlib,time
from pathlib import Path
def need(v):
 if not v:raise ValueError('preserve')
u=1000090
need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==u)
r='HP07-a01'
root=Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
base=root/'pair1303'
def exists(p,d=False):
 try:a=p.lstat()
 except FileNotFoundError:return False
 need(a.st_uid==u and (stat.S_ISDIR(a.st_mode) if d else stat.S_ISREG(a.st_mode)))
 return True
def admin(p):
 fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
 with os.fdopen(fd,'rb') as f:
  a=os.fstat(fd)
  need(stat.S_ISREG(a.st_mode) and a.st_uid==u and a.st_nlink==1 and 0<a.st_size<=1048576)
  b=f.read(a.st_size+1)
  need(len(b)==a.st_size and a.st_ctime_ns==os.fstat(fd).st_ctime_ns)
  return b
need(root.resolve(strict=True)==root and exists(root,True))
code=root/(r+'.code')
out=dict(run=r,code=exists(code,True),base=exists(base,True))
a=None
if out['code'] and exists(code/'admission.json'):
 a=hashlib.sha256(admin(code/'admission.json')).hexdigest()
out['admission_sha256']=a
if out['base']:
 out['run_dir']=exists(base/r,True)
 out['markers']={k:out['run_dir'] and exists(base/r/k) for k in ['intent','first.fd','cpu.closed','stop']}
 for k in ['start','bound','exit','lease20261006','lease20261007','lease20261008']:
  path=base/(r+'.'+k)
  out[k]=exists(path)
  if out[k] and k in ('start','bound','exit'):
   x=json.loads(admin(path))
   need(x[0]==r)
   if k=='start':out[k]=dict(match=x[2]==a,pid=int(x[3]),ns=int(x[4]))
   elif k=='bound':out[k]=dict(match=x[1]==a,pid=int(x[3][0]),ns=int(x[2]))
   else:out[k]=dict(parent=x[1] if type(x[1]) is int else None,wrapper=int(x[2]),rc=int(x[3]),ns=int(x[5]))
print(json.dumps(out,sort_keys=True))
PY
