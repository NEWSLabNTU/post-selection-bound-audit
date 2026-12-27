"""Administrative checks only. No experiment imports or source opens."""
import ctypes,errno,io,json,os,resource,stat,subprocess as sp,sys,time,zipfile
from pathlib import Path
from . import server23 as s,cpu23 as c,event23 as e
from .server23 import HOME,GPU,need,sha,wire,digest,exact,held,sync,put
BASE=HOME/'WF_CPU_CL1328'
CODE=BASE/'wf24'
STATE=BASE/'state'
LOCK=HOME/'WF-O-CL1307-a01.occupied24'
OWNER='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8'
DRAFT='2065b3e99ebca190ac392f43fb5e6eb88f3388a19de2ec54231bacf7d355cce7'
STATIC='e6cca625793a10950f5b59f6fc5f538a59d3fbdec756b6b63d1332fda10be988'
ZIP='eb3acc7df12c3aecb36641156a791922e5615cbbaa0489c70e029b717cd60871'
HOST='newslab-server-241'
def fresh(p):
    p.mkdir(mode=0o700)
    sync(p.parent)
    held_nested(p)
def pinned(p,h):
    b=exact(p)
    need(sha(b)==h)
    return b
def save(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    sync(p.parent)
    need(exact(p)==b)
def run(*args):
    return sp.check_output(args,env={'PATH':'/usr/bin:/bin','LC_ALL':'C','HOME':str(HOME)},
        timeout=30,stderr=sp.DEVNULL,stdin=sp.DEVNULL).decode().strip()
def vacant(paths):
    for p in paths:need(not os.path.lexists(p))
def cpu_unused():
    vacant([HOME/'WF_CPU_CL1327'/'state'/k for k in ('CPU.event','CPU.registration.json','CPU.claim','CPU.HOLD','CPU.parent27','CPU.accept27','CPU.recipient27','CPU.exit27')])
    vacant([HOME/'WF_CPU_CL1326'/'state'/k for k in ('CPU.event','CPU.registration.json','CPU.claim','CPU.HOLD')])
    vacant([HOME/'WF_CL1324'/'state'/k for k in ('CPU.event','CPU.registration.json','CPU.claim','CPU.HOLD')])
    vacant([c.ROOT,c.RECORD,c.GRANT,STATE/'CPU.claim']+
           [HOME/'WF_TRAIN_CL1312_a01'/('main_%d.%s'%(seed,k))
            for seed in (20261006,20261007,20261008) for k in ('claim','done')])
def o_unused():
    vacant([s.ENTRY,s.LOG,s.GRANT,s.BOX,HOME/'WF_O_CL1306',e.SLOT,LOCK])
def gpu(idle):
    def get(q):return run('/usr/bin/nvidia-smi','-i','0','--query-'+q,'--format=csv,noheader,nounits')
    info=[x.strip() for x in get('gpu=index,uuid,name,driver_version,memory.free,utilization.gpu').split(',')]
    need(info[:4]==['0',GPU,'NVIDIA GeForce RTX 5090','610.57.04'] and int(info[4])>0)
    apps=get('compute-apps=pid,used_gpu_memory').splitlines()
    if idle:need(not apps)
    return dict(info=info,apps=apps,at=time.time_ns())
def resources():
    dev,fs,opts=run('/usr/bin/findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',str(HOME)).split()
    need((dev,fs)==('/dev/sdb1','ext4') and 'quota' not in opts and 'rw' in opts.split(','))
    need(os.access(HOME,os.W_OK|os.X_OK))
    lib=ctypes.CDLL(None,use_errno=True)
    quota=[]
    for kind,who in enumerate((os.getuid(),os.getgid())):
        rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
        err=ctypes.get_errno()
        need(rc==-1 and err==errno.ESRCH)
        quota.append([kind,who,rc,err])
    v=os.statvfs(HOME)
    mem=int(next(line.split()[1] for line in Path('/proc/meminfo').read_text().splitlines()
                 if line.startswith('MemAvailable:')))*1024
    cg,=[x[4:] for x in Path('/proc/self/cgroup').read_text().splitlines() if x.startswith('0::/')]
    need('..' not in Path(cg).parts)
    base=Path('/sys/fs/cgroup')
    p=base/cg
    observed=[]
    while p.is_relative_to(base):
        def val(k):return (p/k).read_text().strip()
        if (p/'memory.current').exists():
            now=int(val('memory.current'))
            high,limit=val('memory.high'),val('memory.max')
            observed.append([now,high,limit])
            for x in (high,limit):
                if x!='max':mem=min(mem,int(x)-now)
        if (p/'pids.max').exists() and val('pids.max')!='max':
            need(int(val('pids.max'))-int(val('pids.current'))>=3)
        p=p.parent
    limits={k:resource.getrlimit(getattr(resource,'RLIMIT_'+k))[0] for k in ('AS','FSIZE','NOFILE','CORE')}
    need(limits['CORE']==0 and limits['AS']==limits['FSIZE']==resource.RLIM_INFINITY)
    count=len(os.listdir('/proc/self/fd'))
    return dict(disk=v.f_bavail*v.f_frsize,inodes=v.f_favail,memory=mem,quota=quota,mount=[dev,fs,opts],
                cgroup=observed,limits=limits,fd_count=count,fd_room=limits['NOFILE']-count,at=time.time_ns())
def runtime():
    s.ready()
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize and os.nice(0)==0)
    need(sys.executable==c.PY and sha(Path(c.PY).read_bytes())==c.EXE and sys.version_info[:3]==(3,10,22))
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and not any(os.getenv(k) for k in ('PYTHONPATH','LD_LIBRARY_PATH','LD_PRELOAD')))
    from importlib import metadata
    versions={k:metadata.version(k) for k in ('torch','numpy','omegaconf','PyYAML','nvidia-cudnn-cu12','nvidia-cuda-runtime-cu12','scipy','protobuf')}
    need(list(versions.values())==['2.11.0+cu128','2.2.6','2.3.1','6.0.3','9.19.0.56','12.8.90','1.15.3','7.36.2'])
    need(metadata.distribution('scipy').locate_file('scipy/stats/__init__.py').is_file())
    return dict(host=HOST,uid=os.getuid(),exe=c.EXE,versions=versions,boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip())
def layout():
    m=json.loads(pinned(CODE/'WF21.json',c.MAP))['code']
    need(len(m)==81 and sha(wire(m))==c.CODE)
    pinned(CODE/'bootstrap.py',c.BOOT)
    pinned(CODE/'WF21_static.json',STATIC)
    pinned(CODE/'WF_AB_DRAFT.json',DRAFT)
    return m
def stage_tree():
    m=layout()
    vacant([c.TREE])
    with zipfile.ZipFile(io.BytesIO(pinned(CODE/'WF21_tree.zip',ZIP))) as z:
        need(len(z.namelist())==len(m) and set(z.namelist())==set(m))
        fresh(c.TREE)
        for k,h in sorted(m.items()):
            p=c.TREE/k
            need(p.is_relative_to(c.TREE) and '..' not in p.parts)
            for folder in reversed(p.parents):
                if folder.is_relative_to(c.TREE) and folder!=c.TREE and not folder.exists():fresh(folder)
            data=z.read(k)
            need(sha(data)==h)
            save(p,data)
def verify_tree():
    m=layout()
    held(c.TREE)
    paths={c.TREE/k for k in m}
    dirs={a for p in paths for a in p.parents if a.is_relative_to(c.TREE) and a!=c.TREE}
    need(set(c.TREE.rglob('*'))==paths|dirs)
    for p in dirs:held_nested(p)
    for k,h in m.items():pinned(c.TREE/k,h)
    return c.CODE
def held_nested(p):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(st.st_mode) and st.st_uid==os.getuid() and stat.S_IMODE(st.st_mode)==0o700)
def budget(r,b,role):
    keys={'disk','memory','inodes','fd','other_ram','other_disk','other_inodes','reserve','seconds'}
    need(set(b)==keys and all(type(v) is int and v>=0 for v in b.values()))
    need(min(b[k] for k in ('disk','memory','inodes','fd','reserve','seconds'))>0)
    if role=='O':need(b['disk']>=10*2**30 and b['inodes']>=18000)
    else:need(b['memory']>=20*2**30 and b['reserve']>=4*2**30)
    need(r['memory']>b['memory']+b['other_ram']+b['reserve'] and r['fd_room']>=b['fd'])
    need(r['disk']>=b['disk']+b['other_disk'] and r['inodes']>=b['inodes']+b['other_inodes'])
def snapshot(role,limits=None):
    env=runtime()
    held(BASE)
    held_nested(STATE)
    held_nested(CODE)
    cpu_unused()
    if role!='CPU':o_unused()
    result=dict(runtime=env,tree=verify_tree(),resources=resources(),at=time.time_ns())
    if role!='CPU':result['gpu']=gpu(role=='O')
    if limits is not None:budget(result['resources'],limits,role)
    return result
