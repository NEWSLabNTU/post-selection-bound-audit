"""Linux-only protection for exact direct children. Imports do not arm or spawn anything."""
import ctypes
import errno
import os
from pathlib import Path
import select
import signal
import sys

class LifetimeUnknown(RuntimeError):
    pass

def _libc():
    if sys.platform!='linux':
        raise LifetimeUnknown('Linux lifetime mechanisms required')
    return ctypes.CDLL(None,use_errno=True)

def _checked(result,operation):
    if result<0:
        number=ctypes.get_errno()
        raise OSError(number,operation+': '+os.strerror(number))
    return result

def parent_decision(expected,before,after,armed_signal):
    if expected<=1 or before!=expected or after!=expected or armed_signal!=signal.SIGKILL:
        raise LifetimeUnknown('parent identity changed or death signal not armed')
    return {'expected_ppid':expected,'before_ppid':before,'after_ppid':after,'death_signal':int(armed_signal)}

def arm_parent_death(expected_parent_pid):
    """Call on the main thread before role I/O or spawning. Expected PID comes from creator."""
    expected=int(expected_parent_pid)
    before=os.getppid()
    if before!=expected or before<=1:raise LifetimeUnknown('expected direct parent absent before arming')
    lib=_libc()
    prctl=lib.prctl
    prctl.argtypes=(ctypes.c_int,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_ulong,ctypes.c_ulong)
    prctl.restype=ctypes.c_int
    _checked(prctl(1,int(signal.SIGKILL),0,0,0),'PR_SET_PDEATHSIG')
    current=ctypes.c_int()
    _checked(prctl(2,ctypes.addressof(current),0,0,0),'PR_GET_PDEATHSIG')
    return parent_decision(expected,before,os.getppid(),current.value)

def snapshot(pid):
    """Inspect one already identified PID. ESRCH/ENOENT mean absent; permission failures propagate."""
    path=Path('/proc')/str(int(pid))
    try:
        stat=(path/'stat').read_text().rsplit(')',1)[1].split()
        return {'pid':int(pid),'ppid':int(stat[1]),'start_ticks':int(stat[19]),
                'uid':path.stat().st_uid,'boot_id':Path('/proc/sys/kernel/random/boot_id').read_text().strip()}
    except (FileNotFoundError,ProcessLookupError):
        return None

def open_pidfd(pid):
    if hasattr(os,'pidfd_open'):
        return os.pidfd_open(pid,0)
    f=getattr(_libc(),'pidfd_open',None)
    if f is None:
        # __NR_pidfd_open from the target x86_64 Linux headers.
        if os.uname().machine!='x86_64' or ctypes.sizeof(ctypes.c_void_p)!=8:
            raise LifetimeUnknown('pidfd_open syscall ABI unavailable')
        syscall=_libc().syscall
        syscall.restype=ctypes.c_long
        return _checked(syscall(ctypes.c_long(434),ctypes.c_int(pid),ctypes.c_uint(0)),
                        'pidfd_open')
    f.argtypes=(ctypes.c_int,ctypes.c_uint);f.restype=ctypes.c_int
    return _checked(f(pid,0),'pidfd_open')

def send_pidfd(fd,sig):
    if hasattr(signal,'pidfd_send_signal'):
        signal.pidfd_send_signal(fd,sig,None,0);return
    f=getattr(_libc(),'pidfd_send_signal',None)
    if f is None:
        # The target x86_64 Linux headers define __NR_pidfd_send_signal as 424.
        # Older libc/Python builds may omit the wrapper while the kernel supports it.
        if os.uname().machine!='x86_64' or ctypes.sizeof(ctypes.c_void_p)!=8:
            raise LifetimeUnknown('pidfd_send_signal syscall ABI unavailable')
        syscall=_libc().syscall
        syscall.restype=ctypes.c_long
        _checked(syscall(ctypes.c_long(424),ctypes.c_int(fd),ctypes.c_int(sig),
                         ctypes.c_void_p(),ctypes.c_uint(0)),'pidfd_send_signal')
        return
    f.argtypes=(ctypes.c_int,ctypes.c_int,ctypes.c_void_p,ctypes.c_uint);f.restype=ctypes.c_int
    _checked(f(fd,int(sig),None,0),'pidfd_send_signal')

def require_same(expected,observed,owner,fd_pid):
    keys=('pid','ppid','uid','boot_id','start_ticks')
    if not expected or not observed or any(expected.get(k)!=observed.get(k) or observed.get(k) is None for k in keys):
        raise LifetimeUnknown('owned child identity unresolved')
    if observed['ppid']!=owner or observed['pid']!=fd_pid or observed['uid']!=os.getuid():
        raise LifetimeUnknown('direct owner or pidfd identity differs')

def fd_pid(fd):
    for line in (Path('/proc/self/fdinfo')/str(fd)).read_text().splitlines():
        if line.startswith('Pid:'):return int(line.split()[1])
    raise LifetimeUnknown('pidfd identity unavailable')

def exited(fd):
    poll=select.poll();poll.register(fd,select.POLLIN)
    return any(v & select.POLLIN for _,v in poll.poll(0))

class OwnedProcess:
    """Adapter for the unchanged bounded join/terminate/kill loop. Never dispatch a signal by numeric PID."""
    def __init__(self,process,expected_parent_pid=None):
        self.process=process
        self.owner=os.getpid() if expected_parent_pid is None else int(expected_parent_pid)
        self.fd=None
        self.identity=None
        self.decisions=[]
    @property
    def pid(self):return self.process.pid
    @property
    def exitcode(self):
        return self.process.exitcode if hasattr(self.process,'exitcode') else self.process.poll()
    def start(self):
        self.process.start()
        self.bind()
    def bind(self):
        if self.owner!=os.getpid() or self.fd is not None or self.pid is None:
            raise LifetimeUnknown('cannot bind direct child')
        first=snapshot(self.pid)
        if first is None and self.exitcode is not None:
            self.decisions.append('direct handle already reaped');return self
        if first is None or first['ppid']!=self.owner:
            raise LifetimeUnknown('no live direct-child identity')
        fd=open_pidfd(self.pid)
        try:
            # A zombie is still an exact direct child until its owning wait reaps it.
            require_same(first,snapshot(self.pid),self.owner,fd_pid(fd))
            self.identity=first;self.fd=fd
        except BaseException:
            os.close(fd);raise
        return self
    def join(self,seconds):
        if hasattr(self.process,'join'):return self.process.join(seconds)
        import subprocess
        try:return self.process.wait(timeout=seconds)
        except subprocess.TimeoutExpired:return None
    def is_alive(self):
        return self.process.is_alive() if hasattr(self.process,'is_alive') else self.process.poll() is None
    def _signal(self,sig):
        if self.fd is None or self.owner!=os.getpid():raise LifetimeUnknown('signal refused without owned pidfd')
        if exited(self.fd):
            self.decisions.append('exit observed before signal');return
        require_same(self.identity,snapshot(self.pid),self.owner,fd_pid(self.fd))
        try:send_pidfd(self.fd,sig)
        except ProcessLookupError:
            if not exited(self.fd):raise
            self.decisions.append('concurrent exit confirmed on pidfd');return
        self.decisions.append('sent '+signal.Signals(sig).name+' on bound pidfd')
    def terminate(self):return self._signal(signal.SIGTERM)
    def kill(self):return self._signal(signal.SIGKILL)
    def evidence(self):
        return dict(owner=self.owner,identity=self.identity,fd_bound=self.fd is not None,decisions=list(self.decisions))
    def close(self):
        if self.fd is not None:
            os.close(self.fd);self.fd=None
    close_handle=close

def bind_process(process,expected_parent_pid):
    return OwnedProcess(process,expected_parent_pid).bind()
