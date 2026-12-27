"""Software-only, single-use 241 entry. The original desk checks the signed permit,
operating window and exclusive channel before sending this code. No phase entry."""
import hashlib,io,json,os,socket,stat,sys,time,types,zipfile
from pathlib import Path,PurePosixPath
ROOT=Path('/home/thsxw/wf_nuplan_7b_241_a01')
U=Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
EXTRA=('unitraj/datasets/types.py','unitraj/utils/visualization.py','unitraj/utils/__init__.py')
NAME='WF7B241_INSTALL_A01'
HOST='newslab-server-241'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
CHECK='a830a9803654692fe452c592c7b65b411bf14ee8ca0e51c245fb4ff06d63d490'
ACCEPTED='06716ab05517c2c0d8643d43a3695386d62aafeb3d604c74d79f1584e679d697'
SEAL='ae5f52bc0923927dee0e2a254c098b058ffa71c8bd17a46cbf6ba809e57b0761'
SCOPE='f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6'
COLD='e1a8b04ed614d90db36fd7a383ac9d6b26063f495bbdff44ea31421bdf63ee4c'
OUTER={'COLD.tsv':COLD,'parent241.py':'b4ddf7520d5e1427bcc016de0a8710e0d227b0f2a80dfef0fa2c4eedfbf9f6f5',
 'trust241.py':'42a41923761c37c087e8a79e63b2dc8aa7fa3c93360c62409540f0d79decc300',
 'first_service241.py':'0f531580f2317e49ae00c9c07f88fb69ab3afaf61b66cf2715c0d47286733d33',
 's05_241.py':CHECK,'RECIPE.json':'e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0',
 'authority/models.review.json':'002c5073e7a1b858f34be8bbdf193909068650d7e54722b9a945f0f270ad968c'}
def need(v):
    if not v:raise ValueError('HOLD')
def pack(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def H(b):return hashlib.sha256(b).hexdigest()
def unpack(b):
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        names=z.namelist()
        need(len(names)==len(set(names))==71 and H(z.read('COLD.tsv'))==COLD)
        index=dict(OUTER)
        for line in z.read('COLD.tsv').decode('ascii').splitlines():
            h,n=line.split('\t')
            path=PurePosixPath(n)
            need(str(path)==n and path.parts[0] in ('code','config','writer') and '..' not in path.parts and n not in index)
            index[n]=h
        need(set(index)==set(names))
        files={k:z.read(k) for k in names}
    need({n:H(b) for n,b in files.items()}==index)
    return files,index
def fixed(root):
    for p,ino in ((root,34294090),(root/'custody_before',34294091)):
        s=p.lstat()
        need(p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode) and
             (s.st_dev,s.st_ino,s.st_uid,stat.S_IMODE(s.st_mode))==(2065,ino,1000090,0o700))
    absent(root/'custody_before'/'STOP')
def absent(p):
    try:p.lstat()
    except FileNotFoundError:return
    raise FileExistsError('HOLD')
def syncdir(p):
    fd=os.open(p,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    syncdir(p.parent)
    s=p.lstat()
    need(stat.S_ISREG(s.st_mode) and p.resolve(strict=True)==p and s.st_nlink==1 and p.read_bytes()==b)
    return H(b)
def read_software():
    result={}
    for n in EXTRA:
        p=U/n
        try:st=p.lstat()
        except FileNotFoundError:
            need(n==EXTRA[-1])
            result[n]=None
            continue
        need(stat.S_ISREG(st.st_mode) and p.resolve(strict=True)==p)
        result[n]=H(p.read_bytes())
    return result
def deploy(root,files,t,verify):
    dirs=set()
    for name in files:
        q=PurePosixPath(name)
        dirs.update(str(p) for p in q.parents if str(p)!='.')
    roots={k.split('/')[0] for k in files}
    for n in roots|{'inventory.json','access.lock','build.access.json','build.done.json','build.stop.json'}:
        absent(root/n)
    f=os.statvfs(root)
    need(f.f_bavail*f.f_frsize>=sum((len(b)//f.f_frsize+1)*f.f_frsize for b in files.values())+(len(dirs)+4)*f.f_frsize)
    need(f.f_favail>=len(files)+len(dirs)+3)
    authority=root/'authority'
    authority.mkdir(mode=0o700)
    syncdir(root)
    r=put(authority/'install.reserved.json',pack(dict(ticket=t,started_ns=time.time_ns())))
    step='files'
    try:
        for n in sorted(dirs-{'authority'},key=lambda s:(s.count('/'),s)):
            (root/n).mkdir(mode=0o700)
            syncdir((root/n).parent)
        for name,b in files.items():put(root/name,b)
        step='software'
        audit,extra=verify()
        step='readback'
        need(all((root/n).read_bytes()==b for n,b in files.items()))
        result=dict(ticket=t,reservation=r,host=HOST,status='SOFTWARE_ONLY',files=len(files),directories=len(dirs),
                    logical_bytes=sum(map(len,files.values())),allocated_bytes=sum((root/n).stat().st_blocks*512 for n in files),
                    check=audit,extra=extra,completed_ns=time.time_ns())
        h=put(authority/'install.done.json',pack(result))
        return dict(result,done=h)
    except BaseException:
        put(authority/'install.hold.json',pack(dict(reservation=r,step=step,held_ns=time.time_ns())))
        raise
def run(t,payload,accepted):
    import fcntl,resource
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    need(socket.gethostname()==HOST and os.getuid()==os.geteuid()==1000090 and sys.executable==PY)
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize and os.environ['CUDA_VISIBLE_DEVICES']=='')
    need(t['issue']==NAME and t['seal']==SEAL and t['item13']==SCOPE and t['truth_join'] is False)
    need(t['accepted']==H(accepted)==ACCEPTED and H(payload)==t['archive'])
    files,index=unpack(payload)
    need(H(pack(index))==t['manifest'])
    fixed(ROOT)
    fd=os.open(ROOT,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        need(os.fstat(fd).st_ino==34294090)
        fixed(ROOT)
        def verify():
            p=ROOT/'s05_241.py'
            b=p.read_bytes()
            need(H(b)==CHECK)
            m=types.ModuleType('s05_241')
            m.__file__=str(p)
            exec(compile(b,str(p),'exec'),vars(m))
            result=m.verify_software(accepted,dict(inventory_sha256=None,models_installed=True,meter_sha256=CHECK))
            extra=read_software()
            fixed(ROOT)
            return result,extra
        return deploy(ROOT,files,t,verify)
    finally:os.close(fd)
