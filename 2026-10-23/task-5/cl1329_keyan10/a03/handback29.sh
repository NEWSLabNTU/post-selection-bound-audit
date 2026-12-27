set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
import hashlib,json,os,socket,stat,subprocess
from pathlib import Path
def need(t):
 if not t:raise ValueError('handback')
home=Path('/home/thsxw')
d=home/'KEYAN10_HP07_A03_ORDER29'
b=home/'cl131/cl1005_multiobj/heldout'
r=b/'pair1303_a03/HP07-a03'
def present(p):
 try:s=p.lstat()
 except FileNotFoundError:return False
 need(s.st_uid==1000090 and p.resolve(strict=True)==p)
 return True
def get(p):
 need(present(p) and stat.S_ISREG(p.stat().st_mode) and p.stat().st_size<1048576)
 return p.read_bytes()
def sig(p):return hashlib.sha256(get(p)).hexdigest()
need(socket.gethostname()=='newslab-server-241' and os.getuid()==1000090 and Path('/proc/sys/kernel/random/boot_id').read_text().strip()=='a11acd87-d3ec-4314-b818-3d5377592b66')
need(sig(d/'files.json')=='e802295ecfe1042f7faa9fc39466ad57ac3021e5840927befe847eb9bdb08a6d')
c=b/'HP07-a03.coord'
print('identity',sig(d/'order'),sig(b/'HP07-a03.slot24'),sig(c/'P'),sig(c/'PA'))
print('exit',json.loads(get(Path(str(r)+'.exit')))[3],get(d/'outer.exit').decode().strip())
print('retained_stop',present(r/'stop'),'settled',present(d/'settled'),'registry_close',present(c/'close'),'cpu',present(r/'cpu.closed'),'admin',present(r/'admin.closed'))
for i in (20261006,20261007,20261008):
 print(i,'lease_claim_gpu0_gpu1',[present(Path(str(r)+'.'+k+str(i)+suffix)) for k,suffix in [('lease',''),('claim',''),('gpu','_0'),('gpu','_1')]])
print('pid_exists',{n:Path('/proc',str(n)).exists() for n in (2881340,2881348,2881367,2881374)})
print('tmux_bound',any(t.split()[-1]==str(d/'tmux') for t in Path('/proc/net/unix').read_text().splitlines() if t.split()))
st=home.stat()
key='%02x:%02x:%d'%(os.major(st.st_dev),os.minor(st.st_dev),st.st_ino)
print('home_lock_count',sum(key in line.split() for line in Path('/proc/locks').read_text().splitlines()))
def query(k):
 return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+k,'--format=csv,noheader,nounits'],timeout=10).strip()
print('gpu',query('gpu=uuid,memory.free,utilization.gpu').decode(),'compute_processes',len(query('compute-apps=pid').splitlines()))
print(next(l for l in Path('/proc/meminfo').read_text().splitlines() if l.startswith('MemAvailable:')))
PY
date -Is
