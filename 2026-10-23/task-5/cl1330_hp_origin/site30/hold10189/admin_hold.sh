set -eu
export LC_ALL=C PATH=/usr/bin:/bin
cd /tmp
/usr/bin/python3 -IBS - <<'PY'
import os,sys,socket,fcntl,hashlib,stat,time,json
from pathlib import Path as P
def need(v):
    if not v:raise SystemExit('HOLD')
uid=1000090
boot=P('/proc/sys/kernel/random/boot_id').read_text().strip()
need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==uid and boot=='a11acd87-d3ec-4314-b818-3d5377592b66')
w=P('/home/thsxw/cl131/cl1005_multiobj/heldout')
s=w/'q6_cl1330_a01'
peer=s/'reader_env/lib/python3.10/site-packages/custody30'
for p in (w,s,peer):
    z=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(z.st_mode) and z.st_uid==uid)
def mark(p,digest=False):
    try:z=p.lstat()
    except FileNotFoundError:return None
    d=[z.st_uid,stat.filemode(z.st_mode),z.st_size,z.st_ctime_ns]
    if digest:
        need(z.st_uid==uid and stat.S_ISREG(z.st_mode) and z.st_nlink==1 and 0<z.st_size<=1048576)
        with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
            need(os.path.samestat(os.fstat(f.fileno()),z))
            b=f.read(z.st_size+1)
            need(len(b)==z.st_size and os.fstat(f.fileno()).st_ctime_ns==z.st_ctime_ns)
            d.append(hashlib.sha256(b).hexdigest())
    return d
f=w/'formal'
r={'formal':mark(f),'formal_launch':mark(w/'formal_launch'),'retained':mark(w/'q6_retained_CL1330_a01')}
if r['formal'] is not None:need(r['formal'][0]==uid and r['formal'][1].startswith('d'))
r.update(root=mark(f/'root'),server_log=mark(f/'ACCESS_LOG_HO7B_MULTI.jsonl'))
for p in (s/'label_ac.json',s/'RELEASE',s/'RELEASE.start_line',peer/'peer.json'):
    r[p.name]=mark(p,True)
print('ADMIN',time.time_ns(),uid,boot,json.dumps(r,sort_keys=True,separators=(',',':')),flush=True)
py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
need(hashlib.sha256(P(py).read_bytes()).hexdigest()=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
fd=os.memfd_create('empty',os.MFD_ALLOW_SEALING)
bits=fcntl.F_SEAL_WRITE|fcntl.F_SEAL_GROW|fcntl.F_SEAL_SHRINK|fcntl.F_SEAL_SEAL
get=fcntl.F_GET_SEALS
need(bits==15 and fcntl.fcntl(fd,get)==0 and os.fstat(fd).st_size==0)
fcntl.fcntl(fd,fcntl.F_ADD_SEALS,bits)
need(fcntl.fcntl(fd,get)==15)
os.set_inheritable(fd,True)
print('SYS',sys.version.split()[0],get,15,'empty',os.getpid(),fd,flush=True)
code="""import os,sys,fcntl
fd,cmd,pid=map(int,sys.argv[1:])
sym=getattr(fcntl,'F_GET_SEALS',None)
n=fcntl.fcntl(fd,cmd)
print('ENV',sys.version.split()[0],'symbol',sym,'system_command',cmd,'flags',n,'size',os.fstat(fd).st_size,'pid',os.getpid(),'fd',fd,flush=True)
assert os.getpid()==pid and os.fstat(fd).st_size==0 and n==15 and sym in (None,cmd)
os.close(fd)
"""
os.execve(py,[py,'-IB','-c',code,str(fd),str(get),str(os.getpid())],dict(PATH=os.path.dirname(py)+':/usr/bin:/bin',HOME='/tmp',LANG='C.UTF-8',CUDA_VISIBLE_DEVICES=''))
PY
