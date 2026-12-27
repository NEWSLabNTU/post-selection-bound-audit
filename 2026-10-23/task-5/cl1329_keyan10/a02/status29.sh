set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
import stat,os,hashlib,json,socket
from pathlib import Path
d=Path('/home/thsxw/KEYAN10_HP07_A02_ORDER29')
b=Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
def need(x):
 if not x: raise ValueError('status')
def exists(p):
 try:s=p.lstat()
 except FileNotFoundError:return False
 need(p.resolve(strict=True)==p and s.st_uid==1000090)
 return True
def get(p):
 need(exists(p) and stat.S_ISREG(p.lstat().st_mode) and p.stat().st_size<1048576)
 return p.read_bytes()
def sha(v):return hashlib.sha256(v).hexdigest()
need(socket.gethostname()=='newslab-server-241' and sha(get(d/'files.json'))=='b8ea984d0103c07906a20e35a8c2bfacf759cf04535571c96e133a643f58e9ab')
print('outer',int(get(d/'outer.pid')),get(d/'outer.exit').decode().strip() if exists(d/'outer.exit') else None)
keys=('live','commitments','quota','release','site','schedule','order','settled')
print('administrative',json.dumps({x:sha(get(d/x)) if exists(d/x) else None for x in keys}))
if exists(d/'order'):
 o=json.loads(get(d/'order'))
 need(o['site']==sha(get(d/'site')) and o['schedule']==sha(get(d/'schedule')))
 p=json.loads(get(d/'schedule'))
 print('assignment',o['parent'],p['start_ns'],p['end_ns'],o['reserve_bytes'],json.loads(get(d/'quota'))['disk'])
 print('slot_match',exists(b/'HP07-a02.slot24') and get(b/'HP07-a02.slot24')==get(d/'order'))
 pid=Path('/proc')/str(o['parent'])
 print('parent_exact',pid.exists() and (pid/'cmdline').read_bytes().split(b'\x00')[1:]==[b'-I',b'-B',bytes(d/'parent29.py'),sha(get(d/'files.json')).encode(),b''])
print('origin', {x:exists(b/('pair1303_a02/HP07-a02.'+x)) for x in ('start','bound','exit','pre_failure','lease20261006','lease20261007','lease20261008')})
for n in ('start','bound','exit','pre_failure'):
 loc=b/('pair1303_a02/HP07-a02.'+n)
 if exists(loc):
  v=json.loads(get(loc))
  need(v[0]=='HP07-a02')
  print(n,'ns',v[-1] if n in ('start','exit') else v[2],'detail',v[3] if n in ('start','exit','pre_failure') else v[3][0])
print('registry',json.dumps({x:exists(b/'HP07-a02.coord'/x) for x in ('P','PA','CL253','origin','outer','durable','close')}))
print('original_admin_markers',json.dumps({x:exists(b/'pair1303_a02/HP07-a02'/x) for x in ('intent','first.fd','cpu.closed','stop','admin.closed','pending.pc')}))
if exists(d/'outer.exit') and get(d/'outer.exit').split()[0]!=b'0':
 print('admin_stack',get(d/'diagnostic')[:1500].decode())
PY
date -Is
