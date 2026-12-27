"""One requested administrative handoff using original transport."""
from pathlib import Path
import sys,hashlib
base=Path(__file__).resolve().parent.parent
w=base/'link08prod'
assert hashlib.sha256((w/'contact08.py').read_bytes()).hexdigest()=='7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33'
sys.path.insert(0,str(w))
from contact08 import deliver
ram=(base/'trace139r1/budget30.py').read_text().split('def credit30')[0]
cpu=(base/'trace139r1/sharing139.py').read_text().split('def effective_cpu():')[1].split('def sample(')[0]
src="""set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
date -Is
df -B1 --output=source,avail,iavail,target /var/tmp /home/thsxw /mnt/wd/thsxw
/usr/bin/python3 -IBS - <<'JOINT'
import subprocess,os,sys,time,hashlib,json,resource
def need(b):
 if not b:raise ValueError('admin')
"""+ram+'\ndef effective_cpu():'+cpu+"""
p=Path('/home/thsxw/MT139-CL1311-08-a01')
b=p.with_name('MT139-CL1311-07-a01.CL1330_08')
def raw(f):
 need(f.resolve(strict=True)==f and f.is_file() and f.stat().st_uid==1000090 and f.stat().st_size<1048576)
 return f.read_bytes()
def sha(f):return hashlib.sha256(raw(f)).hexdigest()
start='4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27'
need(sha(p/'START.json')==start and sha(b/'reserved/issue08.once')=='8cf7b14a80564bf96f09443c68cb69ee30629acb707691d7be18f4d6edc3d463')
s=json.loads(raw(p/'START.json'))
need(s['parent']==json.loads(raw(p/'PARENT'))==4021607 and s['run']==p.name)
need(json.loads(raw(p/'certificate_produce.pid'))==3217429)
need(json.loads(raw(p/'certificate_produce.task'))==dict(stage='certificate_produce',parent=4021607,start=start))
need(sha(p/'formal.json')=='0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439')
def active():
 for f in (p,b,b/'reserved',b/'journal'):
    need(not any(os.path.lexists(f/k) for k in ('HOLD','COMMON_STOP')))
 for k in ('certificate_produce.exit','EXIT','CLOSED.json'):
    if os.path.lexists(p/k):
        print('transition',k,sha(p/k),flush=True)
        sys.exit(0)
def proc(pid):
 q=Path('/proc')/str(pid)
 need(q.stat().st_uid==1000090)
 z=(q/'stat').read_bytes().rsplit(b')',1)[1].split()
 need(z[0] not in (b'Z',b'X') and (pid!=3217429 or int(z[1])==4021607))
 return int(z[19])
def identity():
 active()
 return Path('/proc/sys/kernel/random/boot_id').read_text().strip(),proc(4021607),proc(3217429)
ident=identity()
print('identity',ident,'cpu',effective_cpu(),'fd',resource.getrlimit(resource.RLIMIT_NOFILE)[0],flush=True)
f=Path(s['site']['plan']['paths']['cold'])/'certificate/LEDGER.jsonl'
need(f==Path('/mnt/wd/thsxw')/p.name/'cold/certificate/LEDGER.jsonl' and f.resolve(strict=True)==f and f.stat().st_uid==1000090 and f.is_file())
def smi(q):
 return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+q,'--format=csv,noheader,nounits'],text=True,timeout=6).strip()
vm=subprocess.Popen(['/usr/bin/vmstat','-n','1','4'],stdout=subprocess.PIPE,text=True,env={'LC_ALL':'C','PATH':'/usr/bin:/bin'})
with f.open('rb') as j:
 n=a=0
 for i in range(4):
  if i:time.sleep(9)
  need(identity()==ident)
  while True:
   pos=j.tell();line=j.readline()
   if not line.endswith(b'\\n'):j.seek(pos);break
   n+=1;a+=json.loads(line)['n_actions']
  gpu=smi('gpu=uuid,driver_version,memory.free,utilization.gpu')
  need(gpu.startswith('GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6, 580.105.08,'))
  app=[int(v.split(',')[1]) for v in smi('compute-apps=pid,used_gpu_memory').splitlines() if v.split(',')[0].strip()=='3217429']
  status={}
  for pid in (4021607,3217429):
   status[pid]={k:int(v.split()[0])*1024 for k,v in (l.split(':',1) for l in (Path('/proc')/str(pid)/'status').read_text().splitlines()) if k in ('RssAnon','VmRSS','VmSwap')}
  need(identity()==ident)
  print('sample',time.time_ns(),n,a,gpu,'C_MiB',app,'avail',available30(),'load',os.getloadavg()[0],status,flush=True)
out,_=vm.communicate(timeout=5)
need(vm.returncode==0 and identity()==ident)
print(out,'active',ident)
JOINT
date -Is
"""
if __name__=='__main__':deliver('trace139r2_joint',src)
