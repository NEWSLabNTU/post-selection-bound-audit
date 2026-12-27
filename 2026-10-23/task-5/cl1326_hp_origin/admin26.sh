nvidia-smi -i 0 --query-gpu=index,uuid,memory.total,memory.free,memory.used,utilization.gpu --format=csv,noheader,nounits || exit 10
set -eu
export PATH=/usr/bin:/bin LC_ALL=C
date -Is
/usr/bin/python3 -IBS - <<'PY'
import ctypes,errno,json,os,resource,socket,stat,subprocess,time
from pathlib import Path as P
uid=1000090
assert socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==uid
boot=P('/proc/sys/kernel/random/boot_id').read_text().strip()
def emit(name,**kwargs):
    print(name,json.dumps(kwargs,sort_keys=True,allow_nan=False),flush=True)
emit('observer',host=socket.gethostname(),uid=uid,boot=boot,kernel=os.uname().release,ts=time.time_ns())
def counters(path,fields):
    return {k:v.strip() for k,sep,v in (s.partition(':') for s in path.read_text().splitlines()) if k in fields}
def brief(pid,ppid,tick,role):
    d=P('/proc')/str(pid)
    if boot!='a11acd87-d3ec-4314-b818-3d5377592b66':
        emit(role,identity='boot changed')
        return
    try:
        if d.stat().st_uid!=uid:
            emit(role,identity='unmatched')
            return
        def proc():
            a=(d/'stat').read_text().rsplit(')',1)[1].split()
            return int(a[1]),int(a[19])
        key=proc()
        if key[0]!=ppid or (tick is not None and key[1]!=tick):
            emit(role,identity='unmatched')
            return
        status=counters(d/'status',{'VmRSS','VmHWM','RssAnon','RssFile','RssShmem','VmSwap','Threads','FDSize'})
        # Descriptor links and stat only on the verified a02 worker. No open of any bank.
        extra={}
        if role=='K6_a02':
            banks={}
            keyname='/memfd:k6-rows (deleted)'
            errors=0
            try:
                for f in (d/'fd').iterdir():
                    try:
                        if os.readlink(f)!=keyname:continue
                        st=f.stat()
                        if os.readlink(f)!=keyname or not stat.S_ISREG(st.st_mode) or st.st_uid!=uid:
                            errors+=1
                            continue
                        banks[st.st_dev,st.st_ino]=(st.st_size,st.st_blocks*512)
                    except OSError:errors+=1
            except OSError:errors+=1
            extra=dict(cache_sizes_allocated=sorted(banks.values()),fd_errors=errors)
        if proc()!=key:
            emit(role,identity='changed')
            return
        emit(role,pid=pid,parent=ppid,start=key[1],counters=status,**extra)
    except (OSError,ValueError,IndexError) as e:
        emit(role,unavailable=type(e).__name__)
brief(531296,531294,14688333,'K6_a02')
brief(531294,531293,None,'K6_outer')
brief(503574,503573,14415758,'WF_registered')
brief(1002362,683930,None,'MTR06')
root=P('/home/thsxw/cl131/cl1005_multiobj/heldout')
assert root.resolve(strict=True)==root
a=root.lstat()
assert stat.S_ISDIR(a.st_mode) and a.st_uid==uid and stat.S_IMODE(a.st_mode)==0o700
mount,dev,fs,opts=subprocess.check_output(['findmnt','-n','-T',str(root),'-o','TARGET,SOURCE,FSTYPE,OPTIONS'],timeout=8).decode().strip().split()
same=(mount,dev,fs)==('/home','/dev/sdb1','ext4') and os.stat('/home').st_dev==a.st_dev
v=os.statvfs(root)
quota={}
if same:
    lib=ctypes.CDLL(None,use_errno=True)
    for typ,who in enumerate(('user','group','project')):
        fmt=ctypes.c_int()
        rc=lib.quotactl((0x800004<<8)|typ,dev.encode(),0,ctypes.byref(fmt))
        quota[who]=errno.errorcode.get(ctypes.get_errno(),'UNKNOWN') if rc else fmt.value
emit('output',same=same,mount=mount,device=dev,fs=fs,options=opts,formats=quota,
     avail=v.f_bavail*v.f_frsize,inodes=v.f_favail,readonly=bool(v.f_flag&os.ST_RDONLY),
     writable=os.access(root,os.W_OK|os.X_OK),mode=oct(stat.S_IMODE(a.st_mode)))
def exists(p):
    try:p.lstat()
    except FileNotFoundError:return False
    return True
run='HP07-a01'
flags={name:exists(root/(run+name)) for name in ('.slot24','.code','.coord')}
pair=root/'pair1303'
if exists(pair):
    s=pair.lstat()
    flags['pair']=exists(pair/run) if stat.S_ISDIR(s.st_mode) and s.st_dev==a.st_dev and s.st_uid==uid else 'unresolved'
else:flags['pair']=False
emit('administrative_conflicts_only',**flags)
r={k:resource.getrlimit(getattr(resource,'RLIMIT_'+k)) for k in ('NOFILE','AS','DATA','NPROC','FSIZE','CORE')}
fd=sum(1 for n in os.listdir('/proc/self/fd') if n.isdigit() and int(n)<r['NOFILE'][0] and os.path.exists('/proc/self/fdinfo/'+n))
ns={}
for leaf in ('user/max_user_namespaces','kernel/unprivileged_userns_clone','kernel/apparmor_restrict_unprivileged_userns'):
    p=P('/proc/sys')/leaf
    if os.access(p,os.R_OK):ns[leaf]=p.read_text().strip()
emit('baseline',limits=r,open_fd=fd,fd_room=r['NOFILE'][0]-fd,ns=ns,
     status=counters(P('/proc/self/status'),{'CapEff','Cpus_allowed_list','NoNewPrivs','Seccomp'}),
     bwrap=os.access('/usr/bin/bwrap',os.X_OK))
levels=[]
for line in P('/proc/self/cgroup').read_text().splitlines():
    if not line.startswith('0::/'):continue
    base=P('/sys/fs/cgroup')
    path=line[4:].split('/')
    assert '..' not in path
    d=base.joinpath(*path)
    while d!=base:
        levels.append({k:(d/k).read_text().strip() for k in ('memory.current','memory.high','memory.max','pids.current','pids.max') if os.access(d/k,os.R_OK)})
        d=d.parent
memory=counters(P('/proc/meminfo'),{'MemTotal','MemAvailable','SwapFree','Shmem'})
emit('capacity',memory=memory,levels=levels,ts=time.time_ns())
PY
date -Is
