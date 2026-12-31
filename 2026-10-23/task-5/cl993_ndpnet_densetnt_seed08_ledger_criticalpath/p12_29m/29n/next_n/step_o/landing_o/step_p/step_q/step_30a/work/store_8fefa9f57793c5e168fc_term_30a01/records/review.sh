nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
printf '%s  %s\n' 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python | sha256sum -c --status -
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'DT30A1_TERM'
"""One authorized PID-fd TERM for this one verified simulation worker only."""
import signal, select, os, sys, stat, json, re, resource, pwd, socket, time
from contextlib import ExitStack
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
ENTRY='/home/thsxw/P12_DT_30A01/t5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py'
LABEL='P12_DT_30A01_TERM'
def need(ok):
    if not ok:raise ValueError
def pin(h):
    return type(h) is str and re.fullmatch('[0-9a-f]{64}',h) and h!='0'*64
def raw(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def finish(control,generation,pair):
    need(pin(control) and pin(generation))
    uid=os.getuid()
    need(uid==os.geteuid()==1000090 and pwd.getpwuid(uid).pw_name=='thsxw')
    need(socket.gethostname()=='newslab-server-241' and sys.platform=='linux')
    need(sys.executable==PY and sys.implementation.name=='cpython' and sys.version_info[:2]>=(3,10))
    need(sys.dont_write_bytecode and sys.flags.isolated and sys.flags.no_site and __debug__)
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and os.environ.get('CUDA_VISIBLE_DEVICES')==''
         and os.environ.get('NVIDIA_VISIBLE_DEVICES')=='void')
    supervisor,top,worker,sub=pair
    need(all(type(n) is int and n>0 for n in pair) and
         min(supervisor,worker)>1 and supervisor!=worker and top<=sub)
    def get(fd,name):
        obj=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=fd)
        try:
            need(stat.S_ISREG(os.fstat(obj).st_mode))
            b=os.read(obj,8192)
            need(0<len(b)<8192 and not os.read(obj,1))
            return b
        finally:os.close(obj)
    def exact(fd,pid,tick,ppid):
        v=get(fd,'stat')
        need(v.startswith(str(pid).encode()+b' ('))
        a=v.rsplit(b') ',1)[1].split()
        need(len(a)>19 and int(a[19])==tick and (ppid is None or int(a[1])==ppid))
        state=a[0].decode('ascii')
        need(state in ('R','S','D'))
        return state,int(a[11]),int(a[12])
    def command(fd,role,tag):
        expected=(PY,'-IB','-X','utf8',ENTRY,role,tag)
        need(get(fd,'cmdline')==b'\0'.join(s.encode('ascii') for s in expected)+b'\0')
    with ExitStack() as held:
        def anchor(n):
            fd=os.open('/proc/'+str(n),os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
            held.callback(os.close,fd)
            s=os.fstat(fd)
            need(s.st_uid==uid and stat.S_ISDIR(s.st_mode))
            return fd
        def handle(n):
            fd=os.pidfd_open(n,0)
            held.callback(os.close,fd)
            return fd
        parent=handle(supervisor)
        target=handle(worker)
        both=select.poll()
        both.register(parent,select.POLLIN)
        both.register(target,select.POLLIN)
        child=select.poll()
        child.register(target,select.POLLIN)
        fp=anchor(supervisor)
        fc=anchor(worker)
        def verify():
            need(not both.poll(0))
            exact(fp,supervisor,top,None)
            command(fp,'--supervise',control)
            exact(fc,worker,sub,supervisor)
            command(fc,'--p12-meter-worker','DenseTNT')
            need(get(fp,'task/'+str(supervisor)+'/children').split()==[str(worker).encode('ascii')])
            exact(fp,supervisor,top,None)
            exact(fc,worker,sub,supervisor)
            need(not both.poll(0))
        verify()
        verify()
        at=time.time_ns()
        signal.pidfd_send_signal(target,signal.SIGTERM,None,0)
        events=child.poll(60000)
        exited=any(fd==target and mask & select.POLLIN for fd,mask in events)
        end=time.time_ns()
    return raw(dict(operation=LABEL,control=control,generation=generation,
        parent_pid=supervisor,parent_tick=top,child_pid=worker,child_tick=sub,
        sent=True,at=at,checked=end,worker_exited=exited))+b'\n'

def once(control,generation,pair):
    try:
        data=finish(control,generation,pair)
        sys.stdout.buffer.write(data)
        sys.stdout.buffer.flush()
        return 0
    except BaseException:return 1

raise SystemExit(once('b4e70ec63eab2244d316fccc31a661e47283a27f5b220857b195a7bd7b3b3fa7','7924658f6c9e66c94715c1376bfbd6c2899204ca5511e04e4494ec5bd0f55787',(1727381, 118211261, 1727388, 118211330)))
DT30A1_TERM
