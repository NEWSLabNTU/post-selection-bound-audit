set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
import stat,os,hashlib,json,socket
from pathlib import Path
d=Path('/home/thsxw/KEYAN10_HP07_A04_ORDER29')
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
need(socket.gethostname()=='newslab-server-241' and sha(get(d/'files.json'))=='20d6fd2443a9260e3aee95146dd89b39639d65718f9f652eb65f504c590e4e93')
c=b/'HP07-a04.coord'
need(exists(c) and stat.S_IMODE(c.stat().st_mode)==0o700)
def audit(n):
 p=c/n
 raw=get(p)
 need(p.stat().st_nlink==1 and stat.S_IMODE(p.stat().st_mode)==0o400)
 x=json.loads(raw)
 need(json.dumps(x,sort_keys=True,separators=(',',':')).encode()==raw)
 return x,sha(raw)
(r,i,prev,p),ph=audit('P')
(t,j,chain,a),ah=audit('PA')
need(r=='P' and t=='PA' and i==j and i['parent']==33197 and i['coord']==p['pc']==a['pc']=='01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
need(p['run']==a['run']=='HP07-a04' and p['grant']==a['grant']=='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6')
need(prev==i['release']=='c0566bf2dad33369d4c21b60191db7e92e486b258492f4f46dfaeb2d24cf2d33')
need(i['schedule']=='3eeb4852c3266dfec0a906490350f8f815e89aeb8aa9bdf63c9667e62ab4159a')
need(ph==chain==a['pc_prelog'] and a['admission_sha256']==sha(get(b/'HP07-a04.code/admission.json')))
need(p['plan_sha']=='3d3ce464775b7bee378d3aa7ac4b241452411aad9d5feed42f421bd66751e848')
need(sha(json.dumps(p['entries'],separators=(',',':')).encode())=='6bae2811b458d8d6ed84259321a0da20ff5b8ba7474a675ff9dad2436eff8df7')
need(sha(get(b/'HP07-a04.slot24'))=='5b1b01002a2e90b4a68a185ce67723453364f81375677bdb7b9f2d634e53356e')
print('verified',ph,ah,p['activation'],[(k,len([x for x in p['entries'] if x[1]==k]),sum(x[3] for x in p['entries'] if x[1]==k)) for k in ('H','pair')])
print('later',{n:exists(c/n) for n in ('CL253','origin','outer','durable','close')},'settled',exists(d/'settled'))
pair=b/'pair1303_a04'
r=pair/'HP07-a04'
need(p['manifest']=='448e30a1b78857dbdeba5d935ee2d53c710c8b35967136b9925e0a0070031b5a')
bound=json.loads(get(pair/'HP07-a04.bound'))
need(bound[:2]==[p['run'],a['admission_sha256']] and bound[3][0]==34327)
print('admission',a['admission_sha256'],'bound',bound[2])
print('current', {n:exists(r/n) for n in ('intent','first.fd','stop','cpu.closed','admin.closed','pending.pc')})
print('leases',[exists(pair/('HP07-a04.lease'+str(k))) for k in (20261006,20261007,20261008)])
print('outer_exit',get(d/'outer.exit').decode().strip() if exists(d/'outer.exit') else None)
if exists(pair/'HP07-a04.exit'):print('guest_exit',json.loads(get(pair/'HP07-a04.exit'))[3])
print('receiver', (Path('/proc/33197/cmdline').read_bytes().split(b'\0')[1:]==[b'-I',b'-B',bytes(d/'parent29.py'),sha(get(d/'files.json')).encode(),b'']) if Path('/proc/33197').exists() else False)
PY
date -Is
