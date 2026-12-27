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
c=b/'HP07-a02.coord'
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
need(r=='P' and t=='PA' and i==j and i['parent']==2373660 and i['coord']==p['pc']==a['pc']=='01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
need(p['run']==a['run']=='HP07-a02' and p['grant']==a['grant']=='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6')
need(prev==i['release']=='2ebb12eda8479508b0a4763a0ffb1e21c8adf41514294faf0ae7e6e6748d0b66')
need(i['schedule']=='b6f763ac94297c90fd40426e5ea9243805089da3aa3acfcbd40b85db74436370')
need(ph==chain==a['pc_prelog'] and a['admission_sha256']==sha(get(b/'HP07-a02.code/admission.json')))
need(p['plan_sha']=='394c3c1755b5f1b2d80558b4abe174cb93201698a1158a5b3dd3970128414053')
need(sha(json.dumps(p['entries'],separators=(',',':')).encode())=='6bae2811b458d8d6ed84259321a0da20ff5b8ba7474a675ff9dad2436eff8df7')
need(sha(get(b/'HP07-a02.slot24'))=='732c54fdd87c58bbf8499d7cf27c78e9cc63188eaa80dab4c70e7a8e6a5e832e')
print('verified',ph,ah,p['activation'],[(k,len([x for x in p['entries'] if x[1]==k]),sum(x[3] for x in p['entries'] if x[1]==k)) for k in ('H','pair')])
print('later',{n:exists(c/n) for n in ('CL253','origin','outer','durable','close')},'settled',exists(d/'settled'))
pair=b/'pair1303_a02'
r=pair/'HP07-a02'
need(p['manifest']=='39da87332db3f41ec41969823d8b5d146c74e3365f4bb14425ce97d3295d6996')
bound=json.loads(get(pair/'HP07-a02.bound'))
need(bound[:2]==[p['run'],a['admission_sha256']] and bound[3][0]==2373687)
print('admission',a['admission_sha256'],'bound',bound[2])
print('current', {n:exists(r/n) for n in ('intent','first.fd','stop','cpu.closed','admin.closed','pending.pc')})
print('leases',[exists(pair/('HP07-a02.lease'+str(k))) for k in (20261006,20261007,20261008)])
print('outer_exit',get(d/'outer.exit').decode().strip() if exists(d/'outer.exit') else None)
if exists(pair/'HP07-a02.exit'):print('guest_exit',json.loads(get(pair/'HP07-a02.exit'))[3])
print('receiver', (Path('/proc/2373660/cmdline').read_bytes().split(b'\0')[1:]==[b'-I',b'-B',bytes(d/'parent29.py'),sha(get(d/'files.json')).encode(),b'']) if Path('/proc/2373660').exists() else False)
PY
date -Is
