"""241 preflight and exclusive staging of the cuda:0 stand-in. Standard library only. Derived from cl1273_full/stage.py."""
import hashlib,importlib.metadata as md,json,os,socket,stat,subprocess,sys,time
from pathlib import Path as P
R=P('/home/thsxw/cl788/wfpdiff_cuda_standin')
C=P('/home/thsxw/cl788/wf1206/code')
def check(ok,why):
    if not ok:raise ValueError(why)
def sha(b):return hashlib.sha256(b).hexdigest()
def log(*fields):print(time.time_ns(),*fields,sep='\t',flush=True)
def measure(role,path,want):
    p=P(path)
    check(p.resolve(strict=True)==p and p.is_file(),p)
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(4194304),b''):h.update(chunk)
    got=h.hexdigest()
    log(role,p,want,got)
    check(got==want,p)
    return got
check(socket.gethostname()=='newslab-server-241' and sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize,'host/flags')
check(not os.path.lexists(R) and R.parent.resolve()==R.parent,'occupied')
packet=sys.stdin.buffer.read()
check(sha(packet)==sys.argv[1],'plaintext request')
parts=packet.split(b'\n===WFPDIFF===\n')
cfg=json.loads(parts[0])
check(len(parts)==4,'files')
name,total,used=[x.strip() for x in subprocess.check_output(['nvidia-smi','-i','0','--query-gpu=name,memory.total,memory.used','--format=csv,noheader,nounits'],text=True,timeout=60).strip().split(',')]
log('card',name,total,used,cfg['need_free_mib'])
check(name==cfg['gpu_name'] and int(total)-int(used)>=cfg['need_free_mib'],'card memory, nothing created')
exe,ver,digest=cfg['python']
check(exe==sys.executable and ver==sys.version,'python')
env=P(exe).parent.parent
target=env/'bin/python3.10'
check(P(exe).resolve()==target,'interpreter')
log('host',socket.gethostname(),exe,ver)
measure('python',target,digest)
lib=env/'lib/python3.10/site-packages'
pkgs=[]
for dist in sorted(md.distributions(path=[str(lib)]),key=lambda x:str(x._path)):
    p=dist._path
    check(p.resolve()==p and p.parent==lib and len(pkgs)<len(cfg['packages']),p)
    name,v,folder,record,metadata=cfg['packages'][len(pkgs)]
    check(p.name==folder,'distribution order')
    measure('RECORD',p/'RECORD',record)
    measure('METADATA',p/'METADATA',metadata)
    check([dist.metadata['Name'],dist.version]==[name,v],p)
    pkgs.append(name)
check(len(pkgs)==len(cfg['packages']),'packages')
lines=[]
for name,h in cfg['code']:
    lines.append(measure('code',C/name,h)+'  '+name+'\n')
check(sha(''.join(lines).encode())==cfg['manifest'],'manifest')
log('manifest',cfg['manifest'],len(lines),len(pkgs))
for seed,role,path,h in cfg['inputs']:measure(str(seed)+':'+role,path,h)
measure('cl1273 public receipt',cfg['old_public'][0],cfg['old_public'][1])
os.umask(0o077)
R.mkdir(mode=0o700)
check(stat.S_IMODE(R.stat().st_mode)==0o700,'mode')
pins=[]
for (name,h),data in zip(cfg['files'],parts[1:],strict=True):
    check(sha(data)==h,name)
    p=R/name
    with p.open('xb') as f:f.write(data)
    pins.append(measure('stage',p,h))
    check(stat.S_IMODE(p.stat().st_mode)==0o600,p)
tm=['tmux','-S',str(R/'session.sock'),'-f','/dev/null','new-session','-d','-s','wfpdiff','-c',str(R)]
job=['/usr/bin/env','-i','PATH=/usr/bin:/bin','LANG=C.UTF-8','CUDA_VISIBLE_DEVICES=','OMP_NUM_THREADS=4','MKL_NUM_THREADS=4','OPENBLAS_NUM_THREADS=4','nice','-n','19','ionice','-c2','-n7',exe,'-IBS',str(R/'series.py'),*pins]
subprocess.run(tm+job,check=True,env=dict(os.environ,HOME=str(R),TMPDIR=str(R),TMUX_TMPDIR=str(R)))
log('tmux_submitted','wfpdiff')
