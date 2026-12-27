nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader || exit 11
set -eu
cd /
umask 077
ulimit -c 0
date -Is
p=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
echo "observed $(hostname) $(id -un) $(id -u) expected newslab-server-241 thsxw 1000090"
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
h=$(sha256sum "$p" | cut -d' ' -f1)
echo "observed $h expected 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8"
test "$h" = 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
env -i HOME=/home/thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 nice -n 19 "$p" -I -B - <<'PY'
import fcntl,hashlib,os,sys,resource
def need(x):
    if not x:raise ValueError('WF operator hold')
def sha(b):return hashlib.sha256(b).hexdigest()
MFD_CLOEXEC,MFD_ALLOW_SEALING=1,2
F_ADD_SEALS,F_GET_SEALS=1033,1034
F_SEAL_SEAL,F_SEAL_SHRINK,F_SEAL_GROW,F_SEAL_WRITE=1,2,4,8
SEAL=F_SEAL_WRITE|F_SEAL_GROW|F_SEAL_SHRINK|F_SEAL_SEAL
def blank():
    import ctypes
    need(sys.platform=='linux' and os.uname().machine=='x86_64')
    create=ctypes.CDLL(None,use_errno=True).memfd_create
    create.argtypes=(ctypes.c_char_p,ctypes.c_uint)
    create.restype=ctypes.c_int
    fd=create(b'wf-private',MFD_ALLOW_SEALING|MFD_CLOEXEC)
    if fd<0:raise OSError(ctypes.get_errno(),'memfd_create')
    need(fd>2 and not os.get_inheritable(fd) and fcntl.fcntl(fd,F_GET_SEALS)==0)
    return fd
def seal(fd,data):
    need(os.fstat(fd).st_size==0 and len(data)>0)
    with os.fdopen(os.dup(fd),'wb',buffering=0) as dest:
        need(dest.write(data)==len(data))
    need(fcntl.fcntl(fd,F_ADD_SEALS,SEAL)==0)
    need(fcntl.fcntl(fd,F_GET_SEALS)==SEAL)
    return sha(data)
def take(fd,pin):
    need(fcntl.fcntl(fd,F_GET_SEALS)==SEAL)
    n=os.fstat(fd).st_size
    need(0<n<2**30)
    data=os.pread(fd,n,0)
    need(len(data)==n and sha(data)==pin)
    return data
def compare(key,x,y):
    print(key,'observed',x,'expected',y,flush=True)
    need(x==y)
compare('interpreter',sys.executable,'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
compare('runtime',(sys.version_info[:3],sys.flags.isolated,sys.dont_write_bytecode,sys.flags.optimize,os.nice(0),resource.getrlimit(resource.RLIMIT_CORE)[0],os.environ['CUDA_VISIBLE_DEVICES'],os.getcwd()),((3,10,22),1,True,0,19,0,'','/'))
data=b'abc'
expected='ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'
fd=blank()
try:
    compare('anonymous',(fd>2,os.get_inheritable(fd),os.fstat(fd).st_size,fcntl.fcntl(fd,F_GET_SEALS)),(True,False,0,0))
    pin=seal(fd,data)
    compare('written',(os.fstat(fd).st_size,pin),(3,expected))
    mask=fcntl.fcntl(fd,F_GET_SEALS)
    compare('mask',mask,15)
    for name,flag in [('WRITE',F_SEAL_WRITE),('GROW',F_SEAL_GROW),('SHRINK',F_SEAL_SHRINK),('SEAL',F_SEAL_SEAL)]:
        compare(name,mask&flag,flag)
    result=take(fd,expected)
    compare('readback',(result==data,len(result),sha(result)),(True,3,expected))
finally:
    os.close(fd)
print('PASS short public bytes only',flush=True)
PY
date -Is
