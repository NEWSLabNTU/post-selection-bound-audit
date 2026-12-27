set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
import stat,os,hashlib,json,socket
from pathlib import Path
d=Path('/home/thsxw/KEYAN10_HP07_A03_ORDER29')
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
need(socket.gethostname()=='newslab-server-241' and sha(get(d/'files.json'))=='e802295ecfe1042f7faa9fc39466ad57ac3021e5840927befe847eb9bdb08a6d')
c=b/'HP07-a03.coord'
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
need(r=='P' and t=='PA' and i==j and i['parent']==2881348 and i['coord']==p['pc']==a['pc']=='01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
need(p['run']==a['run']=='HP07-a03' and p['grant']==a['grant']=='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6')
need(prev==i['release']=='ccda61690b2a85d03b511bd17e0bdf6e965abc7b4f3a821123abddacc1877bc4')
need(i['schedule']=='ca528a5342b50879484662b14efd1d131f47e0e1c6449f10524ed85e9c096c55')
need(ph==chain==a['pc_prelog'] and a['admission_sha256']==sha(get(b/'HP07-a03.code/admission.json')))
need(p['plan_sha']=='60442330d0bc81689310ca10cfc6c0b405c510c03841e5a87655d56aec7a32cb')
need(sha(json.dumps(p['entries'],separators=(',',':')).encode())=='6bae2811b458d8d6ed84259321a0da20ff5b8ba7474a675ff9dad2436eff8df7')
need(sha(get(b/'HP07-a03.slot24'))=='462e7ca9b53a62215bb4dd40b5a4c11170d1908f26749d21fbd1edfa53c35382')
print('verified',ph,ah,p['activation'],[(k,len([x for x in p['entries'] if x[1]==k]),sum(x[3] for x in p['entries'] if x[1]==k)) for k in ('H','pair')])
print('later',{n:exists(c/n) for n in ('CL253','origin','outer','durable','close')},'settled',exists(d/'settled'))
pair=b/'pair1303_a03'
r=pair/'HP07-a03'
need(p['manifest']=='dedec23d01015aa782eb5dd22bd68ea4338f83c6c5902ca5d909bc6d2d9eee3f')
bound=json.loads(get(pair/'HP07-a03.bound'))
need(bound[:2]==[p['run'],a['admission_sha256']] and bound[3][0]==2881374)
print('admission',a['admission_sha256'],'bound',bound[2])
print('current', {n:exists(r/n) for n in ('intent','first.fd','stop','cpu.closed','admin.closed','pending.pc')})
print('leases',[exists(pair/('HP07-a03.lease'+str(k))) for k in (20261006,20261007,20261008)])
print('outer_exit',get(d/'outer.exit').decode().strip() if exists(d/'outer.exit') else None)
if exists(pair/'HP07-a03.exit'):print('guest_exit',json.loads(get(pair/'HP07-a03.exit'))[3])
print('receiver', (Path('/proc/2881348/cmdline').read_bytes().split(b'\0')[1:]==[b'-I',b'-B',bytes(d/'parent29.py'),sha(get(d/'files.json')).encode(),b'']) if Path('/proc/2881348').exists() else False)
PY
date -Is
