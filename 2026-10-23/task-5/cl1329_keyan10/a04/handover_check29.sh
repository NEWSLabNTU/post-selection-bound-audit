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
need(sha(get(d/'order'))=='5b1b01002a2e90b4a68a185ce67723453364f81375677bdb7b9f2d634e53356e')
r=b/'pair1303_a04'/'HP07-a04'
print('H',{k:exists(r/k) for k in ('first.fd','cpu.closed','stop','admin.closed')})
print('lease',[exists(Path(str(r)+'.lease'+str(n))) for n in (20261006,20261007,20261008)])
print('guest_exit',json.loads(get(Path(str(r)+'.exit')))[3] if exists(Path(str(r)+'.exit')) else None)
print('outer',get(d/'outer.exit').decode().strip() if exists(d/'outer.exit') else None,'settled',exists(d/'settled'))
workers=[]
p=Path('/proc/34327')
if p.exists() and not exists(Path(str(r)+'.exit')):
 x=(p/'stat').read_text().rsplit(')',1)[1].split()
 y=json.loads(get(Path(str(r)+'.bound')))
 need(y[1]=='6306cebedb53ad9e097675ed74ad04bb6f215be8a565fbf54260e27824b24880' and y[3][0]==34327 and y[3][2]==int(x[19]))
 print('guest',x[0],'cpu_seconds',(int(x[11])+int(x[12]))/os.sysconf('SC_CLK_TCK'))
 workers=(p/'task'/p.name/'children').read_text().split()
 need(len(workers)<=3)
 def procstat(wid):
  z=Path('/proc')/wid
  try:
   st=(z/'stat').read_text().rsplit(')',1)[1].split()
   need(st[1]==p.name and int(st[19])>=int(x[19]))
   wc=(z/'wchan').read_text().strip()
   return int(st[19]),st[0],sum(map(int,st[11:13])),wc
  except FileNotFoundError:return None
 prev={i:procstat(i) for i in workers}
 import time
 time.sleep(2)
 hz=os.sysconf('SC_CLK_TCK')
 for i,v in prev.items():
  u=procstat(i)
  if v and u and u[0]==v[0]:
   print('bound_worker',i,'state',u[1],'elapsed_s',round(float(Path('/proc/uptime').read_text().split()[0])-u[0]/hz,2),'cpu_s',u[2]/hz,'delta_s',(u[2]-v[2])/hz,'wait',u[3])
  else: print('worker_changed',i)
from datetime import datetime
def mark(p):
 if exists(p):
  st=p.lstat()
  need(stat.S_ISREG(st.st_mode) and st.st_nlink==1)
  print(p.name,datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(),st.st_size)
for name in ('intent','first.fd','H.events','cpu.closed','stop','admin.closed'):
 mark(r/name)
for n in ('start','bound','exit')+tuple(k+str(i)+suffix for i in range(20261006,20261009) for k,suffix in [('lease',''),('claim',''),('gpu','_0'),('gpu','_1')]):
 mark(Path(str(r)+'.'+n))
for stem in ('parent','child1','child2','child3'):
 for suffix in ('fault','wait','split'):
  mark(r/(stem+'.'+suffix))
print('registry',{n:exists(b/'HP07-a04.coord'/n) for n in ('P','PA','CL253','origin','outer','durable','close')})
import subprocess
def query(key):
 return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+key,'--format=csv,noheader,nounits'],timeout=10).strip()
live_gpu=set(query('compute-apps=pid').decode().splitlines())
print('bound_gpu',sorted(set(workers)&live_gpu),'other_count',len(live_gpu-set(workers)))
print('gpu',query('gpu=uuid,memory.free,utilization.gpu').decode(),'compute_processes',len(query('compute-apps=pid').splitlines()))
PY
date -Is
