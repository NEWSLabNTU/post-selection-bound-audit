nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'WF_ADMIN'
import hashlib,json,math,os,re,stat,sys,time
from pathlib import Path
ROOT=Path('/home/thsxw/P12_WF_29K01')
T5=ROOT/'t5'
HOME=T5/'cl1328_wf_origin/p12_29h/fit_h/29i/29k'
CMD=str(HOME/'worker_wf_k.py')
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ID='WF29K01'
ADMIN=ROOT/('admin_'+ID)
EXE,REL,STAGE=('74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577', 'e7c04c383dfe1503ca6dfeb24529d1290af8b709107ea5b17d00416343579a3e', '91d6144546573582bc5edbd9e3b80b4b0f60d1f78f42206e7792e98e4b384299')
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
def identity(pid):
 need(type(pid)==int and pid>1)
 statrow=Path('/proc',str(pid),'stat').read_bytes().rsplit(b') ',1)[1].split()
 return [int(statrow[i]) for i in (1,3,19)]
PIN=digest(dumps([CMD,EXE,REL,ID,STAGE]))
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
# Only WF29K01. The old status request #12917 supplied the bind and start,
# not a child PID. Acquire that exact child under the original supervisor here.
import signal
phase='environment'
backend='unselected'
delivery='NOT_CALLED'
def mark(where):
 global phase
 phase=where
def pidfd_api():
 # Select once before opening the handle. Never retry a kernel operation.
 global backend
 op=getattr(os,'pidfd_open',None)
 send=getattr(signal,'pidfd_send_signal',None)
 if callable(op) and callable(send):
  backend='python'
  return op,send
 import ctypes as ct
 lib=ct.CDLL(None,use_errno=True)
 def checked_rc(rc):
  if rc<0:raise OSError(ct.get_errno(),'pidfd')
  return rc
 i,u,p=ct.c_int,ct.c_uint,ct.c_void_p
 if hasattr(lib,'pidfd_open') and hasattr(lib,'pidfd_send_signal'):
  backend='libc'
  lib.pidfd_open.argtypes=(i,u)
  lib.pidfd_open.restype=i
  lib.pidfd_send_signal.argtypes=(i,i,p,u)
  lib.pidfd_send_signal.restype=i
  return (lambda pid,flags:checked_rc(lib.pidfd_open(pid,flags)),
          lambda fd,sig,info,flags:checked_rc(lib.pidfd_send_signal(fd,sig,info,flags)))
 # Older Linux Python and libc can both lack wrappers. Linux x86_64 LP64 only.
 mark('pidfd_abi')
 need(os.uname().machine=='x86_64' and ct.sizeof(ct.c_long)==ct.sizeof(p)==8)
 backend='linux_x86_64'
 call=lib.syscall
 call.restype=ct.c_long
 call.argtypes=(ct.c_long,)
 return (lambda pid,flags:checked_rc(call(434,i(pid),u(flags))),
         lambda fd,sig,info,flags:checked_rc(call(424,i(fd),i(sig),p(info),u(flags))))
def unfinished():
 need(not any(os.path.lexists(ADMIN/name) for name in
          ('end.json','end.new','hold.json','hold.new')))
def unique(lead):
 child,=Path('/proc',str(lead),'task',str(lead),'children').read_text().split()
 need(child.isdecimal() and int(child)>1)
 return int(child)
def same(role,pid,birth,argv,cwd=None):
 base=Path('/proc',str(pid))
 mark(role+'_birth_uid')
 need(identity(pid)==birth and base.stat().st_uid==os.getuid())
 mark(role+'_exe')
 need(os.path.samefile(base/'exe',PY))
 mark(role+'_argv')
 need((base/'cmdline').read_bytes()==b'\0'.join(os.fsencode(a) for a in argv)+b'\0')
 if cwd is not None:
  mark(role+'_cwd')
  need(os.path.samefile(base/'cwd',cwd))
 mark(role+'_live')
 row=(base/'stat').read_bytes().rsplit(b') ',1)[1].split()
 need(row[0] in (b'R',b'S',b'D') and [int(row[i]) for i in (1,3,19)]==birth)
 return int(row[11])+int(row[12])
def stop():
 global delivery
 mark('bind')
 need(PIN=='a4aa961c0668499ed633c94dfe44f7209ddd59a7a2b9874d82bdf02c6eb2959c')
 mark('admin')
 checked(ADMIN,True)
 if (ADMIN/'end.json').exists():return dict(state='ALREADY_ENDED_NO_SEND')
 mark('unfinished')
 unfinished()
 mark('records')
 reserved,began=get('reserved'),get('began')
 mark('start_hz')
 need(began['start_ns']==1798514138710320286 and os.sysconf('SC_CLK_TCK')==100)
 monitor,lead=reserved['pid'],began['pid']
 origin,outer=reserved['identity'],began['identity']
 mark('parent_chain')
 need(outer[0]==monitor and origin[1]==outer[1] and 0<origin[2]<=outer[2])
 def parents(step):
  same(step+'_monitor',monitor,origin,[PY,'-IBS','-'])
  same(step+'_outer',lead,outer,[PY,'-I','-B',CMD,'--meter-approved',REL],ADMIN)
 parents('first')
 mark('unique_child')
 child=unique(lead)
 mark('child_parent_tick')
 birth=identity(child)
 need(birth[:2]==[lead,outer[1]] and birth[2]>=outer[2] and child not in (monitor,lead))
 mark('pidfd_api')
 acquire,send=pidfd_api()
 mark('pidfd_open')
 handle=acquire(child,0)
 try:
  def confirm(step):
   mark(step+'_unfinished')
   unfinished()
   mark(step+'_records')
   need(get('reserved')==reserved and get('began')==began)
   parents(step)
   mark(step+'_unique')
   need(unique(lead)==child)
   cpu=same(step+'_child',child,birth,[PY,'-I','-B',CMD,'--p12-meter-worker','Wayformer'],ADMIN)
   mark(step+'_ticks')
   need(cpu>=12631757 and identity(child)==birth)
  confirm('pinned')
  mark('journal')
  j=journal()
  need(j['last']==['complete','read'] and j['events_per_role']['worker']==1)
  confirm('final')
  mark('pidfd_send_signal')
  delivery='CALL_ENTERED'
  send(handle,signal.SIGTERM,None,0)
  delivery='TERM_SENT'
  return dict(state='TERM_SENT',worker=child,start_tick=birth[2],parent=lead)
 finally:
  try:os.close(handle)
  except OSError:
   mark('pidfd_close')
   raise
def exit_code(fn):
 try:
  import pwd,resource
  need(sys.platform=='linux' and os.uname().nodename=='newslab-server-241' and
       os.getuid()==os.geteuid()!=0 and pwd.getpwuid(os.getuid()).pw_name=='thsxw' and
       resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and sys.executable==PY)
  mark('root')
  checked(ROOT,True)
  out=fn()
 except Exception as e:
  out=dict(state='ADMIN_HOLD',phase=phase,api=backend,delivery=delivery,
           errno=e.errno if isinstance(e,OSError) and type(e.errno) is int else None)
 print(dumps(dict(out,attempt=ID,bind=PIN)).decode('ascii'),flush=True)
 raise SystemExit(int(out['state'] not in ('TERM_SENT','ALREADY_ENDED_NO_SEND')))

exit_code(stop)
WF_ADMIN
