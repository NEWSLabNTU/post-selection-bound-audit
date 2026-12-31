nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
export P12_WORKERS=8
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'WF_ADMIN'
import hashlib,json,math,os,re,stat,sys,time
from pathlib import Path
ROOT=Path('/home/thsxw/P12_WF_30P01')
T5=ROOT/'t5'
HOME=T5/'cl1328_wf_origin/p12_29h/fit_h/29i/29k'
CMD=str(HOME/'worker_wf_k.py')
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ID='WF30P01'
ADMIN=ROOT/('admin_'+ID)
EXE,REL,STAGE=('8f8de26d12880c812223ad36677961827a134189210a9d0758ab32d7d7329f46', 'd1b575f940e8a9ca7566fe442c66c47df8354e59f53fd4ad0e121b9a45917f0b', 'acdcd0c1d32a4a8aa4076c2b686c890d8212b65ce5861e0241a39c3c004cfcec')
LABELS=('total','read','project-and-draw')+tuple(
 w+'/'+stage for w in ('AB','none','A','B') for stage in ('generate','fit-combine','fixed','profile'))
def need(b):
 if not b: raise ValueError()
def digest(b):return hashlib.sha256(b).hexdigest()
def dumps(o):return json.dumps(o,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
PIN=digest(dumps([CMD,EXE,REL,ID]))
def checked(p,folder=False):
 s=p.lstat()
 need((stat.S_ISDIR if folder else stat.S_ISREG)(s.st_mode) and p.resolve(strict=True)==p and
      s.st_uid==os.getuid() and not s.st_mode&0o077)
def pairs(items):
 d=dict(items)
 need(len(items)==len(d))
 return d
def get(name):
 p=ADMIN/(name+'.json')
 checked(p)
 raw=json.loads(p.read_bytes(),object_pairs_hook=pairs)
 need(raw.pop('bind')==PIN)
 return raw
def validate(c):
 need(type(c)==dict and set(c)==set('terminal worker_exit stages sample_misses unmeasured failed_stages'.split()))
 need(c['terminal'] in ('ok','incomplete'))
 need(c['worker_exit'] is None or type(c['worker_exit']) is int)
 for k in ('unmeasured','failed_stages'):
  need(type(c[k])==list and len(set(c[k]))==len(c[k]) and set(c[k])<=set(LABELS))
 need(c['sample_misses'] is None or (type(c['sample_misses'])==int and c['sample_misses']>=0))
 ss=c['stages']
 need(type(ss)==dict and set(ss)<=set(LABELS))
 for row in ss.values():
  need(type(row)==dict and set(row)==set('seconds tree_peak_rss_bytes misses status'.split()))
  need(row['status'] in ('ok','failed'))
  for k in ('tree_peak_rss_bytes','misses'):
   need(row[k] is None or (type(row[k])==int and row[k]>=0))
  t=row['seconds']
  need(t is None or (type(t) in (int,float) and t>=0 and math.isfinite(t)))
 if c['terminal']=='ok':
  need(set(ss)==set(LABELS) and c['worker_exit']==0 and c['sample_misses']==0 and
      not c['failed_stages'] and not c['unmeasured'])
  need(all(r['status']=='ok' and r['seconds'] is not None and r['tree_peak_rss_bytes'] and
           r['misses']==0 for r in ss.values()))
 return c
def identity(pid):
 need(type(pid)==int and pid>1)
 statrow=Path('/proc',str(pid),'stat').read_bytes().rsplit(b') ',1)[1].split()
 return [int(statrow[i]) for i in (1,3,19)]
def inspect_end(out):
 need(set(out)==set('rc end_ns start_ns elapsed_ns max_child_rss_bytes report'.split()))
 need(all(type(out[k])==int for k in out if k!='report'))
 c=out['report']
 if c is not None:validate(c)
 ok=out['rc']==0 and c is not None and c['terminal']=='ok'
 return dict(out,state='COMPLETE' if ok else 'INCOMPLETE')

PIN=digest(dumps([CMD,EXE,REL,ID,STAGE,8]))
ROLES=('manifest','ledger-code','reference-code','stage','excluded','history-index','seal',
       'ledger-header','ledger-index','history','trajectory','read','worker','imports','consume')
def journal():
 p=ADMIN/'WF_29K_OPEN.tsv'
 try:st=p.lstat()
 except FileNotFoundError:return None
 checked(p)
 need(st.st_nlink==1 and stat.S_IMODE(st.st_mode)==0o600)
 counts={};last=None
 fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC)
 with os.fdopen(fd,'rb') as f:
  need(os.path.samestat(st,os.fstat(fd)))
  for raw in f:
   if not raw.endswith(b'\n'):break
   n,state,role=raw[:-1].decode('ascii').split('\t')
   need(n.isdecimal() and role in ROLES and state in ('request','verified','complete','phase','failed','returned'))
   last=[state,role]
   counts[role]=counts.get(role,0)+1
 return dict(last=last,events_per_role=counts)
def live(pid,key):
 need(identity(pid)==key)
 base=Path('/proc',str(pid))
 row=(base/'stat').read_bytes().rsplit(b') ',1)[1].split()
 high=[int(r.split()[1])*1024 for r in (base/'status').read_bytes().splitlines() if r.startswith(b'VmHWM:')]
 need(identity(pid)==key and row[0] not in (b'Z',b'X'))
 return dict(cpu_ticks=int(row[11])+int(row[12]),peak_rss_bytes=high[0] if high else None)
def active(res,b):
 supervisor=res['pid']
 lead=b['pid']
 need(b['identity'][0]==supervisor and b['identity'][1]==res['identity'][1])
 out=dict(state='RUNNING',start_ns=b['start_ns'],sample_ns=time.time_ns(),hz=os.sysconf('SC_CLK_TCK'),
          monitor=live(supervisor,res['identity']),outer=live(lead,b['identity']),worker=None)
 children=Path('/proc',str(lead),'task',str(lead),'children').read_text().split()
 need(len(children)<=1)
 if children:
  child=int(children[0]);key=identity(child)
  need(key[0]==lead and key[1]==b['identity'][1])
  out['worker']=live(child,key)
 need(identity(lead)==b['identity'] and identity(supervisor)==res['identity'])
 return out
def status():
 checked(ADMIN,True)
 if (ADMIN/'end.json').exists():
  end=inspect_end(get('end'))
  need(end['start_ns']==get('began')['start_ns'])
  out=end
 elif (ADMIN/'hold.json').exists():out=dict(state='HOLD')
 elif not (ADMIN/'began.json').exists():out=dict(state='PENDING')
 else:
  try:out=active(get('reserved'),get('began'))
  except Exception:out=dict(state='UNKNOWN')
 try:out['journal']=journal()
 except Exception:out['journal']=None;out['journal_invalid']=True
 return out
def exit_code(fn):
 try:
  import pwd,resource
  need(sys.platform=='linux' and os.uname().nodename=='newslab-server-241' and
       os.getuid()==os.geteuid()!=0 and pwd.getpwuid(os.getuid()).pw_name=='thsxw' and
       resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and sys.executable==PY)
  checked(ROOT,True)
  out=fn()
 except Exception:out=dict(state='ADMIN_HOLD')
 print(dumps(dict(out,attempt=ID,bind=PIN)).decode('ascii'),flush=True)
 raise SystemExit(int(out['state'] not in ('COMPLETE','RUNNING','PENDING')))
def save(name,fields):
 p=ADMIN/(name+'.new')
 with p.open('xb') as f:
  f.write(dumps(dict(fields,bind=PIN)))
  f.flush()
  os.fsync(f.fileno())
 os.link(p,ADMIN/(name+'.json'))

def verify():
 runtime=HOME/'WF_29K_RUNTIME.tsv'
 checked(runtime)
 raw=runtime.read_bytes()
 need(digest(raw)==REL)
 lines=raw.decode('ascii').splitlines()
 need(lines[0]=='P12-29K-Wayformer-WOMD-simulation-only\tC4513\tno-F\tadmin-only' and len(lines)==37)
 seen={}
 for line in lines[1:]:
  rel,h=line.split('\t')
  need(all(x not in ('','.','..') for x in rel.split('/')) and rel.endswith('.py') and rel not in seen)
  p=T5/rel
  checked(p)
  need(digest(p.read_bytes())==h)
  seen[rel]=h
 need(seen[Path(CMD).relative_to(T5).as_posix()]==EXE)
def start():
 import subprocess,resource
 verify()
 ADMIN.mkdir(mode=0o700)
 checked(ADMIN,True)
 try:
  save('reserved',dict(at=time.time_ns(),pid=os.getpid(),identity=identity(os.getpid())))
  start_ns=time.time_ns()
  clk=time.monotonic_ns()
  job=subprocess.Popen([PY,'-I','-B',CMD,'--meter-approved',REL],cwd=str(ADMIN),
   stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
  try:save('began',dict(start_ns=start_ns,pid=job.pid,identity=identity(job.pid)))
  finally:raw=job.communicate()[0]
  elapsed=time.monotonic_ns()-clk
  ended=time.time_ns()
  peak=int(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)*1024
  try:c=validate(json.loads(raw,object_pairs_hook=pairs))
  except Exception:c=None
  save('end',dict(start_ns=start_ns,end_ns=ended,elapsed_ns=elapsed,rc=job.returncode,
                  max_child_rss_bytes=peak,report=c))
 except Exception:
  save('hold',dict(at=time.time_ns()))
  raise
 return status()

exit_code(start)
WF_ADMIN
