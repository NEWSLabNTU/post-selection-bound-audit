"""Pure synthetic checks. No shell execution and no OS measurement."""
from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace as N,ModuleType
import sys
D=Path(__file__).resolve().parent
def pinned(p,h):
    b=p.read_bytes()
    actual=sha256(b).hexdigest()
    print(p.name,actual,h,flush=True)
    if actual!=h:raise ValueError("binding")
    return b
def load(b):
    m=ModuleType("fixture")
    exec(compile(b,"fixture","exec"),m.__dict__)
    return m
pinned(D/"test.py",sys.argv[1])
pinned(D/"PLAN.txt",sys.argv[2])
res=load(pinned(D.parents[2]/"cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py","14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40"))
recv=load(pinned(D/"receive.py","339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c"))
b=pinned(D/"combined_29p.sh",recv.REQUEST)
sys.modules["resource"]=ModuleType("resource")
m=load(b.split(b" -c '",1)[1].split(b'if __name__=="__main__":')[0])
def exercise(mode):
    volumes=iter([(7,12),(9,11),(8,9),(10,14)])
    reads=[]
    def v(fd):
        a,n=next(volumes)
        reads.append(fd)
        return N(f_flag=0,f_frsize=2048 if mode=="unit" and a==8 else 4096,f_bavail=a,f_blocks=99,f_favail=n,f_files=99)
    st=lambda ino:N(st_mode=0o40700,st_uid=m.UID,st_gid=99,st_dev=1,st_ino=ino)
    io=N(uname=lambda:N(nodename="newslab-server-241",machine="x86_64",sysname="Linux",release="5.15"),
         getuid=lambda:m.UID,geteuid=lambda:m.UID,W_OK=2,X_OK=1,ST_RDONLY=1,
         path=N(realpath=lambda p,strict:p,samestat=lambda a,b:a.st_ino==b.st_ino and a.st_dev==b.st_dev),
         access=lambda *a,**k:True,O_RDONLY=0,O_DIRECTORY=1,O_NOFOLLOW=2,O_CLOEXEC=4,
         open=lambda *a:7,close=lambda fd:None,fstat=lambda fd:st(44),stat=lambda *a,**k:st(45 if mode=="inode" else 44),fstatvfs=v)
    files={"/proc/meminfo":"MemAvailable: 200 kB","/proc/self/mountinfo":"1 0 1:1 / /sys/fs/cgroup rw - cgroup2 cgroup rw","/proc/self/cgroup":"0::/"}
    who=iter([42,42,42,0 if mode=="account" else 42])
    abi=N(word=8,fs=lambda fd:"ext-family",info=lambda fd,i:b"test" if i==2 and mode=="unknown" else None)
    out=m.measure(abi,io,iter([1,2,3,4,5,4 if mode=="time" else 6,7,8]).__next__,
        files.__getitem__,lambda:{2},lambda:dict.fromkeys(("AS","CPU","NPROC","NOFILE"),-1),who.__next__)
    assert reads==[7]*4
    q=out["quota"]
    assert q["policy"] is None and q["free"]==[7*4096,9]
    assert q["account_candidate"]==([None,None] if mode=="unknown" else q["free"])
    if mode=="bad_time":q["interval"][0]=4
    if mode=="bad_volume":q["device"]=2
    if mode=="bad_room":q["free"][0]=0
    if mode=="bad_policy":q["policy"]=0
    if mode=="bad_claim":q["status"][2]="active_unresolved"
    outb=recv.wire(out)
    meta=dict(rc=0,n=1,host="10.4.42.241",request_sha256=recv.REQUEST,stdout_sha256=recv.sha(outb),stderr_sha256=recv.sha(b""))
    r=recv.receive(res,b,outb,b"",meta,0,2 if mode=="bad_number" else 1)
    assert r["projection_sha256"]!=r["stdout_sha256"] and r["unit"]==4096
    assert r["frame"]["effective_quota"] is None and r["frame"]["commitments"] is None
for mode in ("ordinary","unknown"):
    exercise(mode)
    print("synthetic accepted",mode)
for mode in ("unit","time","account","inode","bad_time","bad_volume","bad_room","bad_policy","bad_claim","bad_number"):
    try:exercise(mode)
    except ValueError as e:print("synthetic rejected",mode,str(e))
    else:raise AssertionError(mode)
print("OK only synthetic transport, 2 accepted, 10 rejected")
