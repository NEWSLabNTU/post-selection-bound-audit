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

def directory():
    fd=os.open(HOME,os.O_RDONLY|os.O_DIRECTORY|os.O_CLOEXEC|os.O_NOFOLLOW)
    try:
        s=os.fstat(fd)
        check(stat.S_ISDIR(s.st_mode) and s.st_uid==1000090)
        disk=os.fstatvfs(fd)
        check(not disk.f_flag & os.ST_RDONLY)
        check(os.path.samestat(s,os.stat(HOME,follow_symlinks=False)))
        return (s.st_dev,s.st_ino,disk.f_frsize,disk.f_bavail,disk.f_favail,
                disk.f_blocks,disk.f_files)
    finally:
        os.close(fd)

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

if __name__=="__main__":
    try:
        item=collect(get,lambda:os.sched_getaffinity(0),soft,time.time_ns,identity,directory)
    except Exception as exc:
        print(json.dumps(dict(state="unverified",error=type(exc).__name__)))
        raise SystemExit(1)
    print(json.dumps(item,separators=(",",":")))'
