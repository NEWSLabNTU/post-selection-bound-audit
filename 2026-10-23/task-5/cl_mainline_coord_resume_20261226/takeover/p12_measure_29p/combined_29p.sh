nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -c 'import json,os,resource,time

def pos(x):
    if not x.isdigit(): raise ValueError()
    return int(x)

def cap(x):
    return None if x=="max" else pos(x)

def less(a,b):
    return b if a is None else a if b is None else min(a,b)

def get(p):
    with open(p,"rt",encoding="ascii",errors="surrogateescape") as f:
        return f.read().strip()

def sample(read,affinity,limits,clock):
    t0=clock()
    v=read("/proc/meminfo").splitlines()
    row,=[s.split() for s in v if s.startswith("MemAvailable:")]
    if len(row)!=3 or row[2]!="kB": raise ValueError()
    host=pos(row[1])*1024
    pool=affinity()
    cpus=len(pool)
    if cpus<1: raise ValueError()
    cpu=cpus*1000000
    bound=host
    hard=host
    tasks=None
    mounts={}
    for line in read("/proc/self/mountinfo").splitlines():
        part,tail=line.split(" - ",1)
        typ,dev,opts=tail.split()[:3]
        if typ not in ("cgroup2","cgroup"):continue
        root,mnt=part.split()[3:5]
        if root!="/" or not (mnt=="/sys/fs/cgroup" or mnt.startswith("/sys/fs/cgroup/")):continue
        labels=["v2"] if typ=="cgroup2" else opts.split(",")
        for key in labels:
            if key in ("v2","memory","cpu","pids"):
                if key in mounts:raise ValueError()
                mounts[key]=mnt
    groups=read("/proc/self/cgroup")
    ctrl={}
    for line in groups.splitlines():
        n,keys,path=line.split(":",2)
        if not path.startswith("/") or any(s in (".","..") for s in path.split("/")):raise ValueError()
        for key in (["v2"] if n=="0" and not keys else keys.split(",")):
            if key in ("v2","memory","cpu","pids"):
                if key in ctrl:raise ValueError()
                ctrl[key]=path
    depth={}
    delegation={}
    for key in ("memory","cpu","pids"):
        ver=key if key in ctrl else "v2"
        path=ctrl[ver]
        base=mounts[ver]
        parts=[s for s in path.split("/") if s]
        depth[key]=len(parts)
        for i in range(len(parts),0 if ver=="v2" or key=="pids" else -1,-1):
            p="/".join([base]+parts[:i])+"/"
            if ver=="v2":
                parent="/".join([base]+parts[:i-1])+"/cgroup.subtree_control"
                if parent not in delegation:delegation[parent]=read(parent)
                if key not in delegation[parent].split():continue
            def val(k):return read(p+k)
            if key=="memory":
                if ver=="v2":
                    mx=cap(val("memory.max"))
                    hi=less(mx,cap(val("memory.high")))
                    used=pos(val("memory.current"))
                else:
                    mx=hi=pos(val("memory.limit_in_bytes"))
                    used=pos(val("memory.usage_in_bytes"))
                if mx is not None:hard=min(hard,max(0,mx-used))
                if hi is not None:bound=min(bound,max(0,hi-used))
            elif key=="cpu":
                if ver=="v2":
                    quota,period=val("cpu.max").split()
                else:
                    quota,period=val("cpu.cfs_quota_us"),val("cpu.cfs_period_us")
                if quota not in ("max","-1"):
                    cpu=min(cpu,pos(quota)*1000000//pos(period))
            else:
                mx=cap(val("pids.max"))
                if mx is not None:tasks=less(tasks,max(0,mx-pos(val("pids.current"))))
    if groups!=read("/proc/self/cgroup") or affinity()!=pool:raise ValueError()
    if any(read(p)!=v for p,v in delegation.items()):raise ValueError()
    end=clock()
    if end<t0:raise ValueError()
    return dict(version=1,state="sample_only",start_ns=t0,end_ns=end,host_bytes=host,
                hard_headroom_bytes=hard,usable_bytes=bound,visible_levels=depth,
                affinity_count=cpus,quota_microcores=cpu,pid_headroom=tasks,soft_limits=limits())

def soft():
    return {k:resource.getrlimit(getattr(resource,"RLIMIT_"+k))[0] for k in ("AS","CPU","NPROC","NOFILE")}

import hashlib,stat
HOME="/home/thsxw"

def check(ok):
    if not ok:raise ValueError()

def identity():
    check(os.geteuid()==os.getuid()==1000090 and os.uname().nodename=="newslab-server-241")
    check(os.path.realpath(HOME,strict=True)==HOME and os.access(HOME,os.W_OK|os.X_OK,effective_ids=True))
    return (os.getuid(),os.getgid(),os.getegid(),tuple(sorted(os.getgroups())))

def location(read,account):
    member=read("/proc/self/cgroup")
    roots=sorted(x for x in read("/proc/self/mountinfo").splitlines()
                 if x.split(" - ",1)[1].split()[0] in ("cgroup","cgroup2"))
    payload=json.dumps([account,member,roots],separators=(",",":")).encode("ascii")
    return hashlib.sha256(payload).hexdigest()

def room(rec):
    dev,ino,unit,space,nodes,size,files=rec
    check(all(type(x) is int and 0<=x<2**63 for x in rec))
    check(ino and unit and size and files and space<=size and nodes<=files)
    return dev,ino,unit*space,nodes

def collect(read,affinity,limits,clock,who,volume):
    start=clock()
    place=location(read,who())
    pool=sorted(affinity())
    check(pool and all(type(x) is int and x>=0 for x in pool) and len(set(pool))==len(pool))
    def cores():
        current=affinity()
        check(sorted(current)==pool)
        return current
    d1=room(volume())
    item=sample(read,cores,limits,clock)
    d2=room(volume())
    check(d1[:2]==d2[:2] and location(read,who())==place)
    check(limits()==item["soft_limits"] and sorted(cores())==pool)
    end=clock()
    check(0<start<=item["start_ns"]<=item["end_ns"]<=end)
    item.update(start_ns=start,end_ns=end)
    return dict(sample=item,affinity=pool,placement=place,host="newslab-server-241",uid=1000090,
                home=dict(root=HOME,device=d1[0],inode=d1[1],free_bytes=min(d1[2],d2[2]),
                          free_inodes=min(d1[3],d2[3])),effective_quota=None,commitments=None)

import ctypes as c,errno,json,os,stat,struct,sys,time
HOME="/home/thsxw"
UID=1000090


def limits(blob):
    bh,bs,used,ih,ins,files,bt,it,flags=struct.unpack_from("<8QI",blob)
    if flags&15!=15:return ("incomplete",None,None)
    def left(h,s,unit,n):
        cap=min((v for v in (h,s) if v),default=0)
        return max(0,cap*unit-n) if cap else "uncapped"
    return ("active",left(bh,bs,1024,used),left(ih,ins,1,files))

def measure(abi,io,clock,read,affinity,soft_limits,who):
    u=io.uname()
    check(u.nodename=="newslab-server-241" and io.geteuid()==io.getuid()==UID)
    check(sys.byteorder=="little" and abi.word==8 and u.sysname=="Linux" and u.machine=="x86_64")
    check(tuple(map(int,u.release.split(".")[:2]))>=(5,14))
    check(io.path.realpath(HOME,strict=True)==HOME and io.access(HOME,io.W_OK|io.X_OK,effective_ids=True))
    fd=io.open(HOME,io.O_RDONLY|io.O_DIRECTORY|io.O_CLOEXEC|io.O_NOFOLLOW)
    try:
        start=clock()
        place=location(read,who())
        start_pool=sorted(affinity())
        start_limits=soft_limits()
        st=io.fstat(fd)
        check(stat.S_ISDIR(st.st_mode) and st.st_uid==UID)
        fs=abi.fs(fd)
        units=[]
        def volume():
            v=io.fstatvfs(fd)
            check(not v.f_flag&io.ST_RDONLY)
            units.append(v.f_frsize)
            return st.st_dev,st.st_ino,v.f_frsize,v.f_bavail,v.f_favail,v.f_blocks,v.f_files
        def room():
            v=io.fstatvfs(fd)
            check(not v.f_flag&io.ST_RDONLY and v.f_frsize>0 and 0<=v.f_bavail<=v.f_blocks and
                  0<=v.f_favail<=v.f_files and min(v.f_blocks,v.f_files)>0)
            units.append(v.f_frsize)
            return v.f_bavail*v.f_frsize,v.f_favail
        a=room()
        frame=collect(read,affinity,soft_limits,clock,who,volume)
        check(frame["placement"]==place and frame["affinity"]==start_pool and frame["sample"]["soft_limits"]==start_limits)
        q_start=clock()
        def quota(kind):
            if fs not in ("ext-family","xfs"):return ("unknown",None,None)
            if abi.info(fd,kind) is None:return ("inactive_report",None,None)
            if kind==2:return ("active_unresolved",None,None)
            if kind==1 and st.st_gid!=io.getegid():return ("active_unresolved",None,None)
            return limits(abi.own(fd,kind,UID if kind==0 else st.st_gid))
        rows=[quota(i) for i in (0,1,2)]
        q_end=clock()
        b=room()
        after=io.stat(HOME,follow_symlinks=False)
        check(io.path.samestat(st,after) and st.st_uid==after.st_uid and st.st_gid==after.st_gid
              and st.st_mode==after.st_mode and io.getuid()==io.geteuid()==UID)
        check(len(units)==4 and min(units)==max(units) and type(units[0]) is int and units[0]>0)
        h=frame["home"]
        free=[min(a[0],b[0],h["free_bytes"]),min(a[1],b[1],h["free_inodes"])]
        h["free_bytes"],h["free_inodes"]=free
        def floor(i):
            v=free[i]
            for row in rows:
                if row[0]=="inactive_report":continue
                if row[0]!="active":return None
                if row[1+i]!="uncapped":v=min(v,row[1+i])
            return v
        check(location(read,who())==place and sorted(affinity())==start_pool and soft_limits()==start_limits)
        end=clock()
        s=frame["sample"]
        inner=[s["start_ns"],s["end_ns"]]
        check(0<start<=inner[0]<=inner[1]<=q_start<=q_end<=end)
        s.update(start_ns=start,end_ns=end)
        q=dict(interval=[q_start,q_end],device=st.st_dev,inode=st.st_ino,
            fs=fs,free=free,status=[x[0] for x in rows],account_candidate=[floor(0),floor(1)],
            policy=None)
        return dict(scope="P12_COMBINED_29P",frame=frame,core_interval=inner,unit=units[0],quota=q)
    finally:io.close(fd)

class Linux:
    word=c.sizeof(c.c_long)
    def __init__(self):self.lib=c.CDLL(None,use_errno=True)
    def fs(self,fd):
        buf=c.create_string_buffer(256)
        if self.lib.fstatfs(fd,buf)!=0:raise OSError(c.get_errno(),"fstatfs")
        return {0xef53:"ext-family",0x58465342:"xfs"}.get(struct.unpack_from("<Q",buf)[0],"other")
    def call(self,fd,command,who):
        buf=c.create_string_buffer(128)
        ret=self.lib.syscall(c.c_long(443),fd,c.c_uint(command),c.c_uint(who),buf)
        if ret!=0:
            e=c.get_errno()
            if e==errno.ESRCH and command>>8==0x800005:return None
            raise OSError(e,"quota_read")
        return buf.raw
    def info(self,fd,kind):return self.call(fd,(0x800005<<8)|kind,0)
    def own(self,fd,kind,who):return self.call(fd,(0x800007<<8)|kind,who)

if __name__=="__main__":
    try:
        out=measure(Linux(),os,time.time_ns,get,lambda:os.sched_getaffinity(0),soft,identity)
    except Exception as exc:
        print(json.dumps(dict(state="unverified",error=type(exc).__name__,errno=getattr(exc,"errno",None))))
        raise SystemExit(1)
    print(json.dumps(out,separators=(",",":"),allow_nan=False))
'
