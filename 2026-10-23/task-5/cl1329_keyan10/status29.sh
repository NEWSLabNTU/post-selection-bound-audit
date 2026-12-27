set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
import stat,os,hashlib,json,socket
from pathlib import Path
d=Path('/home/thsxw/KEYAN10_HP07_A01_ORDER29')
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
need(socket.gethostname()=='newslab-server-241' and sha(get(d/'files.json'))=='3a78ab57c3e319ab3876fe3f5aa406d9f393f7fb0f76a9117c98ba2ba2a402cc')
print('outer',int(get(d/'outer.pid')),get(d/'outer.exit').decode().strip() if exists(d/'outer.exit') else None)
keys=('live','commitments','quota','release','site','schedule','order','settled')
print('administrative',json.dumps({x:sha(get(d/x)) if exists(d/x) else None for x in keys}))
if exists(d/'order'):
 o=json.loads(get(d/'order'))
 need(o['site']==sha(get(d/'site')) and o['schedule']==sha(get(d/'schedule')))
 p=json.loads(get(d/'schedule'))
 print('assignment',o['parent'],p['start_ns'],p['end_ns'],o['reserve_bytes'],json.loads(get(d/'quota'))['disk'])
 print('slot_match',exists(b/'HP07-a01.slot24') and get(b/'HP07-a01.slot24')==get(d/'order'))
 pid=Path('/proc')/str(o['parent'])
 print('parent_exact',pid.exists() and (pid/'cmdline').read_bytes().split(b'\x00')[1:]==[b'-I',b'-B',bytes(d/'parent29.py'),sha(get(d/'files.json')).encode(),b''])
print('registry',json.dumps({x:exists(b/'HP07-a01.coord'/x) for x in ('P','PA','CL253','origin','outer','durable','close')}))
print('original_admin_markers',json.dumps({x:exists(b/'pair1303/HP07-a01'/x) for x in ('intent','first.fd','cpu.closed','stop','admin.closed','pending.pc')}))
if exists(d/'outer.exit') and get(d/'outer.exit').split()[0]!=b'0':
 print('admin_stack',get(d/'diagnostic')[:1500].decode())
PY
date -Is
