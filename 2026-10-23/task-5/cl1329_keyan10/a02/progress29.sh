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
need(sha(get(d/'order'))=='732c54fdd87c58bbf8499d7cf27c78e9cc63188eaa80dab4c70e7a8e6a5e832e')
r=b/'pair1303_a02'/'HP07-a02'
print('H',{k:exists(r/k) for k in ('first.fd','cpu.closed','stop','admin.closed')})
print('lease',[exists(Path(str(r)+'.lease'+str(n))) for n in (20261006,20261007,20261008)])
print('guest_exit',json.loads(get(Path(str(r)+'.exit')))[3] if exists(Path(str(r)+'.exit')) else None)
print('outer',get(d/'outer.exit').decode().strip() if exists(d/'outer.exit') else None,'settled',exists(d/'settled'))
p=Path('/proc/2373687')
if p.exists() and not exists(Path(str(r)+'.exit')):
 x=(p/'stat').read_text().rsplit(')',1)[1].split()
 y=json.loads(get(Path(str(r)+'.bound')))
 need(y[1]=='b2301af52010de08f8e77c53578925c5c18f8a7c6a10a6ef8d932a683c02d05d' and y[3][0]==2373687 and y[3][2]==int(x[19]))
 print('guest',x[0],'cpu_seconds',(int(x[11])+int(x[12]))/os.sysconf('SC_CLK_TCK'))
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
print('registry',{n:exists(b/'HP07-a02.coord'/n) for n in ('P','PA','CL253','origin','outer','durable','close')})
import subprocess
def query(key):
 return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+key,'--format=csv,noheader,nounits'],timeout=10).strip()
print('gpu',query('gpu=uuid,memory.free,utilization.gpu').decode(),'compute_processes',len(query('compute-apps=pid').splitlines()))
PY
date -Is
