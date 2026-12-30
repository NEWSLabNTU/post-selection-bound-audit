nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
printf '%s  %s\n' 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python | sha256sum -c --status -
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'DT30A1_PID'
"""Independent single live observation. One private start locator then a direct pair.
No enumeration, writes, requests for study data or changes to the approved entry.
"""
import os, sys, stat, json, re, resource, pwd, socket, time
from contextlib import ExitStack
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ENTRY='/home/thsxw/P12_DT_30A01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py'
LABEL='P12_DT_30A01_PID'
def need(ok):
    if not ok:raise ValueError
def pin(h):
    return type(h) is str and re.fullmatch('[0-9a-f]{64}',h) and h!='0'*64
def raw(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def locate(uid,control,generation):
    # Only the authentic supervisor's exclusive start is a locator.
    # Return its integer PID. No other marker, state or work file is opened.
    program=os.path.dirname(ENTRY)
    place=program+'/once'
    need(os.path.realpath(place,strict=True)==place)
    def directory(st):
        need(st.st_uid==uid and stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700)
        return st.st_dev,st.st_ino
    def item(st):
        need(st.st_uid==uid and stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600
             and st.st_nlink==1 and 0<st.st_size<1048576)
        return st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns
    outer=directory(os.lstat(program))
    slot=directory(os.lstat(place))
    with ExitStack() as guard:
        parent_fd=os.open(program,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
        guard.callback(os.close,parent_fd)
        need(directory(os.fstat(parent_fd))==outer)
        slot_fd=os.open('once',os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY,dir_fd=parent_fd)
        guard.callback(os.close,slot_fd)
        need(directory(os.fstat(slot_fd))==slot)
        before=item(os.stat('start',dir_fd=slot_fd,follow_symlinks=False))
        descriptor=os.open('start',os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=slot_fd)
        guard.callback(os.close,descriptor)
        need(item(os.fstat(descriptor))==before)
        data=os.read(descriptor,before[2]+1)
        need(len(data)==before[2] and item(os.fstat(descriptor))==before)
        need(item(os.stat('start',dir_fd=slot_fd,follow_symlinks=False))==before)
        need(directory(os.lstat(place))==slot and directory(os.lstat(program))==outer
             and os.path.realpath(place,strict=True)==place)
    start=json.loads(data)
    need(type(start) is dict and set(start)=={'pid','generation','lease','start'} and raw(start)==data)
    need(start['lease']==control and start['generation']==generation)
    need(type(start['start']) is int and 0<start['start']<=time.monotonic_ns()
         and type(start['pid']) is int and start['pid']>1)
    return start['pid']
def observe(control,generation):
    need(pin(control) and pin(generation))
    uid=os.getuid()
    need(uid==os.geteuid()==1000090 and pwd.getpwuid(uid).pw_name=='thsxw')
    need(socket.gethostname()=='newslab-server-241' and sys.platform=='linux')
    need(sys.executable==PY and sys.implementation.name=='cpython' and sys.version_info[:2]>=(3,10))
    need(sys.dont_write_bytecode and sys.flags.isolated and sys.flags.no_site and __debug__)
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and os.environ.get('CUDA_VISIBLE_DEVICES')==''
         and os.environ.get('NVIDIA_VISIBLE_DEVICES')=='void')
    supervisor=locate(uid,control,generation)
    def get(fd,name):
        obj=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd)
        try:
            need(stat.S_ISREG(os.fstat(obj).st_mode))
            b=os.read(obj,8192)
            need(0<len(b)<8192 and not os.read(obj,1))
            return b
        finally:os.close(obj)
    def info(fd,pid,role,tag):
        fields=get(fd,'stat')
        need(fields.startswith(str(pid).encode()+b' ('))
        values=fields.rsplit(b') ',1)[1].split()
        need(len(values)>19 and values[0] in (b'R',b'S',b'D') and int(values[19])>0)
        expected=[PY,'-IB','-X','utf8',ENTRY,role,tag]
        need(get(fd,'cmdline')==b'\0'.join(s.encode('ascii') for s in expected)+b'\0')
        return int(values[1]),int(values[19])
    with ExitStack() as held:
        def anchor(n):
            name='/proc/'+str(n)
            fd=os.open(name,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
            held.callback(os.close,fd)
            s=os.fstat(fd)
            need(s.st_uid==uid and stat.S_ISDIR(s.st_mode))
            return fd
        fp=anchor(supervisor)
        top=info(fp,supervisor,'--supervise',control)
        children='task/'+str(supervisor)+'/children'
        kids=get(fp,children).split()
        need(len(kids)==1 and kids[0].isdigit())
        worker=int(kids[0])
        need(worker>1 and worker!=supervisor)
        fc=anchor(worker)
        sub=info(fc,worker,'--p12-meter-worker','DenseTNT')
        need(sub[0]==supervisor and sub[1]>=top[1])
        need(get(fp,children).split()==kids and info(fc,worker,'--p12-meter-worker','DenseTNT')==sub)
        need(info(fp,supervisor,'--supervise',control)==top)
    return raw(dict(operation=LABEL,control=control,generation=generation,
        parent_pid=supervisor,parent_tick=top[1],child_pid=worker,child_tick=sub[1]))+b'\n'

def once(control,generation):
    try:
        data=observe(control,generation)
        sys.stdout.buffer.write(data)
        sys.stdout.buffer.flush()
        return 0
    except BaseException:return 1

raise SystemExit(once('b4e70ec63eab2244d316fccc31a661e47283a27f5b220857b195a7bd7b3b3fa7','7924658f6c9e66c94715c1376bfbd6c2899204ca5511e04e4494ec5bd0f55787'))
DT30A1_PID
