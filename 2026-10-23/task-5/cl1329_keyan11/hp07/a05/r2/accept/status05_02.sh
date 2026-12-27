set -eu
# Read-only status of HP07-a05 (research 11). Derived from research 10's a04 status29.sh and workers_progress29.sh.
# Prints administrative markers, file names, sizes and times only; no restricted content.
date -Is
/usr/bin/python3 -IBS - <<'PY'
import stat,os,hashlib,json,socket,time,subprocess
from pathlib import Path
from datetime import datetime
d=Path('/home/thsxw/KEYAN11_HP07_A05_ORDER29')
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
need(socket.gethostname()=='newslab-server-241' and sha(get(d/'files.json'))=='b97e9e6d3deb7973fb690fb38b219e90d0157392358fd394530d2108c12db172')
print('order dir',sorted(p.name for p in d.iterdir()))
print('outer',int(get(d/'outer.pid')) if exists(d/'outer.pid') else None,get(d/'outer.exit').decode().strip() if exists(d/'outer.exit') else None)
keys=('live','commitments','quota','release','site','schedule','order','settled')
print('administrative',json.dumps({x:sha(get(d/x))[:16] if exists(d/x) else None for x in keys}))
if exists(d/'order'):
 o=json.loads(get(d/'order'))
 need(o['site']==sha(get(d/'site')) and o['schedule']==sha(get(d/'schedule')))
 p=json.loads(get(d/'schedule'))
 print('order sha',sha(get(d/'order')))
 print('assignment',o['parent'],p['start_ns'],p['end_ns'],o['reserve_bytes'],json.loads(get(d/'quota'))['disk'])
 print('slot_match',exists(b/'HP07-a05.slot24') and get(b/'HP07-a05.slot24')==get(d/'order'))
 pid=Path('/proc')/str(o['parent'])
 print('parent_exact',pid.exists() and (pid/'cmdline').read_bytes().split(b'\x00')[1:]==[b'-I',b'-B',bytes(d/'parent29.py'),sha(get(d/'files.json')).encode(),b''])
r=b/'pair1303_a05'/'HP07-a05'
R=lambda n:Path(str(r)+'.'+n)
print('H',{k:exists(r/k) for k in ('intent','first.fd','cpu.closed','stop','admin.closed','pending.pc')})
print('lease',[exists(R('lease'+str(n))) for n in (20261006,20261007,20261008)])
print('guest_exit',json.loads(get(R('exit')))[3] if exists(R('exit')) else None)
print('settled',exists(d/'settled'))
if exists(R('bound')) and not exists(R('exit')):
 y=json.loads(get(R('bound')))
 p=Path('/proc')/str(y[3][0])
 if p.exists():
  x=(p/'stat').read_text().rsplit(')',1)[1].split()
  need(y[3][2]==int(x[19]))
  hz=os.sysconf('SC_CLK_TCK')
  print('guest',y[3][0],x[0],'cpu_seconds',(int(x[11])+int(x[12]))/hz,'rss_GiB',round(int(x[21])*os.sysconf('SC_PAGE_SIZE')/2**30,2))
  workers=(p/'task'/p.name/'children').read_text().split()
  def procstat(wid):
   z=Path('/proc')/wid
   try:
    st=(z/'stat').read_text().rsplit(')',1)[1].split()
    return int(st[19]),st[0],sum(map(int,st[11:13])),int(st[21])
   except FileNotFoundError:return None
  prev={i:procstat(i) for i in workers}
  time.sleep(2)
  for i,v in prev.items():
   u=procstat(i)
   if v and u and u[0]==v[0]:
    print('worker',i,'state',u[1],'elapsed_s',round(float(Path('/proc/uptime').read_text().split()[0])-u[0]/hz,1),'cpu_s',u[2]/hz,'delta_s',(u[2]-v[2])/hz,'rss_GiB',round(u[3]*os.sysconf('SC_PAGE_SIZE')/2**30,2))
   else: print('worker_changed',i)
def mark(p):
 if exists(p):
  st=p.lstat()
  need(stat.S_ISREG(st.st_mode) and st.st_nlink==1)
  print(p.name,datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(),st.st_size)
for name in ('intent','first.fd','H.events','cpu.closed','stop','admin.closed','pending.pc'):
 mark(r/name)
for n in ('start','bound','exit','pre_failure')+tuple(k+str(i)+suffix for i in range(20261006,20261009) for k,suffix in [('lease',''),('claim',''),('gpu','_0'),('gpu','_1')]):
 mark(R(n))
for stem in ('parent','child1','child2','child3'):
 for suffix in ('fault','wait','split'):
  mark(r/(stem+'.'+suffix))
if exists(r):print('run domain names and sizes',sorted((p.name,p.lstat().st_size) for p in r.iterdir()))
print('registry',{n:exists(b/'HP07-a05.coord'/n) for n in ('P','PA','CL253','origin','outer','durable','close')})
if exists(d/'outer.exit') and get(d/'outer.exit').split()[0]!=b'0':print('admin failure',exists(d/'diagnostic'))
def query(key):
 return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+key,'--format=csv,noheader,nounits'],timeout=10).strip()
print('gpu',query('gpu=uuid,memory.free,utilization.gpu').decode(),'compute_processes',len(query('compute-apps=pid').splitlines()))
print('MemAvailable_GiB',round(int(next(s.split()[1] for s in Path('/proc/meminfo').read_text().splitlines() if s.startswith('MemAvailable:')))/2**20,2))
PY
date -Is
