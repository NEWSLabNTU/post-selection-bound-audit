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
c=b/'HP07-a01.coord'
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
need(r=='P' and t=='PA' and i==j and i['parent']==2263246 and i['coord']==p['pc']==a['pc']=='01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
need(p['run']==a['run']=='HP07-a01' and p['grant']==a['grant']=='694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6')
need(prev==i['release']=='bb561c063a426c73dad500859e128b353af5cf91efe9fcfac40aa5d96890fc91')
need(i['schedule']=='dc711e12c01f7e1adca4ea4662e33a110381d73f8c4fbd16f32885731742f6cf')
need(ph==chain==a['pc_prelog'] and a['admission_sha256']=='c44637baaca5f7fa5bcac0baa72766c9a30b6a0d651277aecadbe6c7f374cdc4')
need(p['plan_sha']=='4c32df9542b47a563eca283bf3056d5bb80e18a31c0589b47670aac24193b83f')
need(sha(json.dumps(p['entries'],separators=(',',':')).encode())=='6bae2811b458d8d6ed84259321a0da20ff5b8ba7474a675ff9dad2436eff8df7')
need(sha(get(b/'HP07-a01.slot24'))=='01ade0b7277152ee553cdf62048df002d7c32688a292f256003cb71e44466f3a')
print('verified',ph,ah,p['activation'],[(k,len([x for x in p['entries'] if x[1]==k]),sum(x[3] for x in p['entries'] if x[1]==k)) for k in ('H','pair')])
print('later',{n:exists(c/n) for n in ('CL253','origin','outer','durable','close')},'settled',exists(d/'settled'))
print('previous_pid_paths',[(i,Path('/proc',str(i)).exists()) for i in (2263238,2263246,2263665,2265578)])
import subprocess
def gpu(key):
 return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+key,'--format=csv,noheader,nounits'],timeout=15).strip()
print('gpu0',gpu('gpu=uuid,memory.free,utilization.gpu').decode(),'idle',not gpu('compute-apps=pid'))
PY
date -Is
