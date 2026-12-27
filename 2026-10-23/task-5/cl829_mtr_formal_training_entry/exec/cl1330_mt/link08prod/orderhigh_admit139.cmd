set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
date -Is
df -B1 --output=source,avail,iavail,target /var/tmp /home/thsxw /mnt/wd/thsxw
/usr/bin/python3 -IBS - <<'JOINT'
import subprocess,os,sys,time,hashlib,json,resource
def need(b):
 if not b:raise ValueError('admin')
import os,time
from pathlib import Path
UID=1000090
def available30():
    value=int(next(row.split()[1] for row in Path('/proc/meminfo').read_text().splitlines() if row.startswith('MemAvailable:')))*1024
    base=Path('/sys/fs/cgroup')
    sub,=[row[4:] for row in Path('/proc/self/cgroup').read_text().splitlines() if row.startswith('0::/')]
    cur=base/sub
    if cur.resolve(strict=True)!=cur or not (cur==base or base in cur.parents):raise ValueError('cgroup')
    while True:
        for n in ('memory.max','memory.high'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':value=min(value,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:return value
        cur=cur.parent


def effective_cpu():
    base=Path('/sys/fs/cgroup')
    sub,=[v[4:] for v in Path('/proc/self/cgroup').read_text().splitlines() if v.startswith('0::/')]
    p=base/sub
    need(p.resolve(strict=True)==p and (base==p or base in p.parents))
    limit=len(os.sched_getaffinity(0))
    while True:
        if (p/'cpu.max').is_file():
            q,n=(p/'cpu.max').read_text().split()
            if q!='max':limit=min(limit,int(q)/int(n))
        if p==base:return limit
        p=p.parent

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
   if not line.endswith(b'\n'):j.seek(pos);break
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

cd /home/thsxw
for s in 07 08; do
 for suffix in '' _code; do
  p=MT_CL1330_ORDER_HIGH_$s$suffix
  if test -e "$p" || test -L "$p"; then echo "$p used"; else echo "$p unused";fi
 done
done
A=/var/tmp/thsxw_mtr_womd07_139_20261210
B=/var/tmp/thsxw_mtr_womd08_139_20261212
test -x "$A/runtime/bin/python"
test -d "$A/full_inputs"
sha256sum "$A/production_s07.py" "$B/production_s08.py" "$A/shared/code/derived/womd_throughput_gpu0.py" "$A"/shared/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work/{entry.py,editor.py,mtr_adapter.py}
command -v tmux
command -v ionice
/usr/bin/python3 -IBS -c 'import sys;print(sys.version_info)'
date -Is
