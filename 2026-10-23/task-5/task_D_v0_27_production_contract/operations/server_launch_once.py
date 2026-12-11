#!/usr/bin/env python3
"""One authorized detached launch. Parent reports one outcome; never retries."""
import hashlib,json,os,subprocess,sys,time
from pathlib import Path

P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
PKG=P/'code/task_D_continuation_v0_27';RUN=P/'runtime/task_D_train_s02_continuation_v0_27'
LAUNCH=P/'runtime/task_D_train_s02_continuation_v0_27_launch'
PLAN=PKG/'config/MACHINE_PLAN_V0_27.json';APP=PKG/'config/PRODUCTION_APPROVAL.json'
PLAN_SHA='29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47'
APP_SHA='09d2d5b4c2a66efcae85b49e186bf0309ef3f7e0969d8817625db194c7877ee2'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ticks(pid):return int((Path('/proc')/str(pid)/'stat').read_text().rsplit(')',1)[1].split()[19])
def save(path,obj):
 with Path(path).open('x',encoding='utf-8') as f:json.dump(obj,f,sort_keys=True,indent=2);f.write('\n')
if sha(PLAN)!=PLAN_SHA or sha(APP)!=APP_SHA:raise RuntimeError('plan/approval bytes differ before launch')
if RUN.exists() or RUN.is_symlink() or LAUNCH.exists() or LAUNCH.is_symlink():raise RuntimeError('run or launch namespace already exists')
gpu=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
if gpu.returncode:raise RuntimeError('nvidia-smi failed before launch')
LAUNCH.mkdir()
save(LAUNCH/'nvidia.json',{'argv':['nvidia-smi'],'exit_code':gpu.returncode,'stdout':gpu.stdout,'stderr':gpu.stderr,'unix_ns':time.time_ns()})
rfd,wfd=os.pipe();pid=os.fork()
if pid:
 os.close(wfd)
 with os.fdopen(rfd,'rb',closefd=True) as f:message=f.read()
 print(message.decode(),flush=True)
 raise SystemExit(0 if json.loads(message)['status']=='STARTED_DETACHED' else 2)
os.close(rfd);os.setsid()
devnull=os.open('/dev/null',os.O_RDONLY);supout=os.open(LAUNCH/'supervisor.stdout',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600);superr=os.open(LAUNCH/'supervisor.stderr',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
os.dup2(devnull,0);os.dup2(supout,1);os.dup2(superr,2)
for fd in (devnull,supout,superr):
 if fd>2:os.close(fd)
try:
 env=dict(os.environ);env.update({'CUDA_VISIBLE_DEVICES':'','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','NUMEXPR_NUM_THREADS':'1','PYTHONDONTWRITEBYTECODE':'1'})
 argv=['/usr/bin/python3','-B',str(PKG/'D/production_cli.py'),'run','--plan',str(PLAN),'--plan-sha256',PLAN_SHA,'--approval',str(APP),'--approval-sha256',APP_SHA]
 cout=(LAUNCH/'controller.stdout').open('xb');cerr=(LAUNCH/'controller.stderr').open('xb')
 child=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=cout,stderr=cerr,cwd=str(LAUNCH),env=env,start_new_session=True)
 time.sleep(.5);poll=child.poll()
 info={'status':'STARTED_DETACHED' if poll is None else 'CONTROLLER_EXITED_DURING_START','controller_pid':child.pid,
  'controller_start_ticks':ticks(child.pid) if poll is None else None,'controller_ppid':os.getpid(),'controller_sid':os.getsid(child.pid) if poll is None else None,
  'controller_tty':None,'controller_stdin':'/dev/null','controller_stdout':str(LAUNCH/'controller.stdout'),'controller_stderr':str(LAUNCH/'controller.stderr'),
  'supervisor_pid':os.getpid(),'supervisor_ppid':os.getppid(),'supervisor_sid':os.getsid(0),'argv':argv,
  'plan_sha256':PLAN_SHA,'approval_sha256':APP_SHA,'started_unix_ns':time.time_ns(),'initial_poll':poll}
 save(LAUNCH/'launch.json',info);os.write(wfd,json.dumps(info,sort_keys=True).encode());os.close(wfd)
 code=child.wait();cout.close();cerr.close()
 save(LAUNCH/'exit.json',{'controller_pid':child.pid,'exit_code':code,'finished_unix_ns':time.time_ns(),'retry':False})
except BaseException as exc:
 try:os.write(wfd,json.dumps({'status':'LAUNCH_SUPERVISOR_FAILED','error':type(exc).__name__+': '+str(exc),'retry':False}).encode())
 except OSError:pass
 try:os.close(wfd)
 except OSError:pass
 raise
