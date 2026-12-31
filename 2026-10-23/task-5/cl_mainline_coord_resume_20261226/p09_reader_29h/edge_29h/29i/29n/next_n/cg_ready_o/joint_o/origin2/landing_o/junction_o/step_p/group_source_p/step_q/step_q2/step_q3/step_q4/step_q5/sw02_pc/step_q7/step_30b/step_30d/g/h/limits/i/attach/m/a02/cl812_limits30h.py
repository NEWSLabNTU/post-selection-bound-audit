"""P09 single-use application confinement. Only an already-authenticated bootstrap.
No shell, grant generation, role discovery, identities or path defaults.
"""
import ctypes as c
import errno
import hashlib
import os
from pathlib import Path, PurePosixPath
import stat
import sys
import threading
import types

HOST='47b8bb5e1674feea26ad07ba928ea4b8f878374f3f3ca504414b72bd14d2301b'
PARENT='9f7ef2f266922fbf747468a231a24527cc9c1356cbe716e44c2023932a01fa7f'
ROUTE='2a05c944306145ad58e15f182d137ea635dec6174b9d4f0606a5d5982e81c70f'
KEY='cl812_limits30h'
SPENT=threading.Lock()
_STATE=None
READ_FILE=1<<2
READ_DIR=1<<3
WRITE_FILE=1<<1
MAKE_REG=1<<8
TRUNCATE=1<<14
READ=READ_FILE|READ_DIR
SPOOL=READ|WRITE_FILE|MAKE_REG|TRUNCATE
HANDLED=(1<<15)-1
ALLOW=0x7fff0000
DENY=0x00050000|errno.EPERM


def need(ok):
    if not ok:
        raise RuntimeError('CL812 process confinement unavailable')


def pin(data,expected):
    need(type(data) is bytes and hashlib.sha256(data).hexdigest()==expected)


def _checked(row):
    need(type(row) is tuple and len(row)==3)
    p,dev,ino=row
    need(type(p) is str and p.startswith('/') and not p.startswith('//') and
         str(PurePosixPath(p))==p and '..' not in PurePosixPath(p).parts and p!='/'
         and type(dev) is int and type(ino) is int and dev>0 and ino>0)
    return PurePosixPath(p)


def _overlap(a,b):
    return a==b or a in b.parents or b in a.parents


def _policy(role,protected,reads,spools):
    need(role in ('parent','child','source','holder') and
         all(type(x) is tuple for x in (protected,reads,spools)) and len(protected)==4)
    locked=[_checked(x) for x in protected]
    need(locked[:2]==[PurePosixPath('/home/thsxw/wf_cg_dev_29o_a02')/name
                       for name in ('admin','private')])
    need(all(not _overlap(a,b) for i,a in enumerate(locked) for b in locked[i+1:]))
    need(len({r[1:] for r in protected+reads+spools})==len(protected+reads+spools))
    need(role!='parent' or not (reads or spools))
    rules=[]
    for group,mask in ((reads,READ),(spools,SPOOL)):
        for row in group:
            p=_checked(row)
            need(all(not _overlap(p,q) for q in locked))
            need(all(not _overlap(p,PurePosixPath(x)) for x in ('/proc','/sys','/dev')))
            need(all(not _overlap(p,_checked(r)) for r,_ in rules))
            rules.append((row,mask))
    return tuple(rules)


def _open(row):
    path=Path(_checked(row))
    need(path.resolve(strict=True)==path)
    fd=os.open(path,os.O_PATH|os.O_DIRECTORY|os.O_CLOEXEC|os.O_NOFOLLOW)
    try:
        st=os.fstat(fd)
        need(stat.S_ISDIR(st.st_mode) and (st.st_dev,st.st_ino)==row[1:]
             and os.path.samestat(st,path.lstat()) and not os.get_inheritable(fd))
        return fd
    except BaseException:
        os.close(fd)
        raise


class Rule(c.Structure):
    _pack_=1
    _fields_=[('rights',c.c_uint64),('parent',c.c_int32)]


class Insn(c.Structure):
    _fields_=[('op',c.c_ushort),('yes',c.c_ubyte),('no',c.c_ubyte),('value',c.c_uint32)]


class Program(c.Structure):
    _fields_=[('length',c.c_ushort),('instructions',c.POINTER(Insn))]


def _filter():
    # Native x86-64 only. Layer metadata and process protections over Landlock.
    denied={
        90,91,92,93,94,268,260,452,             # chmod, chown families
        132,235,261,280,                        # file timestamps
        188,189,190,197,198,199,                # set/remove xattrs
        101,310,311,312,438,                    # ptrace, process_vm, kcmp, pidfd_getfd
        165,166,155,272,308,                    # mounts, pivot and namespace changes
        425,426,427,                            # no asynchronous alternate file operations
        428,429,430,431,432,433,442,            # mount APIs
        303,304,                                # open by handle
        59,322,                                 # no replacement after restriction
        246,298,321,                            # kexec, perf, bpf
        62,200,234,424,                          # signal delivery to other processes
    }
    # Deny legacy and x32 ABIs. Permit normal I/O only under the installed ruleset.
    code=[(0x20,0,0,4),(0x15,1,0,0xc000003e),(6,0,0,DENY),
          (0x20,0,0,0),(0x35,0,1,0x40000000),(6,0,0,DENY)]
    for number in sorted(denied):
        code.extend(((0x15,0,1,number),(6,0,0,DENY)))
    return code+[(6,0,0,ALLOW)]


def _call(fn,*args):
    result=fn(*args)
    if result<0:
        raise OSError(c.get_errno(),'process limit')
    return result


def _lib():
    need(sys.platform=='linux' and os.uname().machine=='x86_64' and c.sizeof(c.c_void_p)==8
         and sys.flags.isolated and sys.flags.dont_write_bytecode and not sys.flags.optimize
         and os.getuid()==os.geteuid()>0 and os.getgid()==os.getegid()>0)
    libc=c.CDLL(None,use_errno=True)
    libc.syscall.restype=c.c_long
    libc.prctl.argtypes=[c.c_int,c.c_ulong,c.c_ulong,c.c_ulong,c.c_ulong]
    return libc


def _drop(libc):
    # Unprivileged self-restriction. No UID, ACL or group changes.
    need(_call(libc.prctl,38,1,0,0,0)==0)  # no_new_privs
    need(_call(libc.prctl,4,0,0,0,0)==0)   # non-dumpable
    need(_call(libc.prctl,39,0,0,0,0)==1 and _call(libc.prctl,3,0,0,0,0)==0)


def _confine(libc,rules):
    need(_call(libc.syscall,444,None,0,1)>=3)
    handled=c.c_uint64(HANDLED)
    fd=_call(libc.syscall,444,c.byref(handled),c.sizeof(handled),0)
    try:
        for row,mask in rules:
            anchor=_open(row)
            try:
                rule=Rule(mask,anchor)
                need(_call(libc.syscall,445,fd,1,c.byref(rule),0)==0)
            finally:
                os.close(anchor)
        need(_call(libc.syscall,446,fd,0)==0)
    finally:
        os.close(fd)
    code=_filter()
    buf=(Insn*len(code))(*(Insn(*x) for x in code))
    prog=Program(len(code),buf)
    need(_call(libc.prctl,22,2,c.addressof(prog),0,0)==0)
    need(_call(libc.prctl,21,0,0,0,0)==2)


def _closed_world():
    # Only the current bootstrap's own thread IDs and fd types before any provider.
    need(os.listdir('/proc/self/task')==[str(os.getpid())])
    for key in os.listdir('/proc/self/fd'):
        fd=int(key)
        try:
            mode=os.fstat(fd).st_mode
        except OSError as e:
            if e.errno==errno.EBADF:
                continue  # the just-closed directory stream
            raise
        need(stat.S_ISFIFO(mode) or stat.S_ISSOCK(mode) or
             (fd in (0,1,2) and stat.S_ISCHR(mode)))


def _denied(row):
    fd=_open(row)
    try:
        try:
            reader=os.open('.',os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY|os.O_CLOEXEC,dir_fd=fd)
        except OSError as exc:
            need(exc.errno==errno.EACCES)
        else:
            os.close(reader)
            raise RuntimeError('custody directory exposed')
    finally:
        os.close(fd)


def require_guard(path):
    pid,role,roots=_STATE
    need(pid==os.getpid() and role=='child')
    row,=[x for x in roots if x[0]==path]
    _denied(row)


def _enter(role,protected,reads,spools):
    global _STATE
    need(SPENT.acquire(False) and sys.modules[KEY].require_guard is require_guard)
    rules=_policy(role,protected,reads,spools)
    libc=_lib()
    if role!='parent':
        _closed_world()
    for row in protected:
        fd=_open(row)
        try:
            st=os.fstat(fd)
            need(st.st_uid==os.geteuid() and stat.S_IMODE(st.st_mode)==0o700)
        finally:
            os.close(fd)
    _drop(libc)
    if role!='parent':
        _confine(libc,rules)
        for row in protected:
            _denied(row)
    _STATE=(os.getpid(),role,protected)


def _load(name,data,expected):
    pin(data,expected)
    need(name not in sys.modules)
    u=types.ModuleType(name)
    sys.modules[name]=u
    exec(compile(data,name+'.py','exec',dont_inherit=True),vars(u))
    return u


def _root(x):
    if type(x) is dict:
        return (x['path'],x['device'],x['inode'])
    return (x.path,x.device,x.inode)


def _bound_supply(route,supply,role,protected,seed):
    need(type(seed) is int and seed==20261006 and _STATE==(os.getpid(),role,protected))
    result=dict(supply(seed))
    plan=route._local_plan(result['plan'])
    need((_root(plan.admin),_root(plan.private))==protected[:2])
    if role=='parent':
        need((_root(result['watch']),_root(result['archive']))==protected[2:])
    return result


def run06(main_name,*,role,protected,reads,spools,route_bytes,image,live,
          host_bytes=None,parent_bytes=None,supply=None,**operation):
    """Once in the original file, before activation. Any failure ends this interpreter."""
    try:
        need((main_name,role) in (('__main__','parent'),('__mp_main__','child'),
                                   ('__main__','source'),('__main__','holder')))
        pin(route_bytes,ROUTE)
        if role in ('parent','child'):
            need(callable(supply) and not operation)
            pin(host_bytes,HOST)
            pin(parent_bytes,PARENT)
        else:
            need(host_bytes is None and parent_bytes is None and supply is None)
        _enter(role,protected,reads,spools)
        route=_load('cl812_route30h',route_bytes,ROUTE)
        if role=='source':
            return route.source06(image=image,live=live,**operation)
        if role=='holder':
            return route.holder06(image=image,live=live,**operation)
        app=_load('cl812_host30h_l',host_bytes,HOST)
        def local(seed):
            return _bound_supply(route,supply,role,protected,seed)
        return app.run06(main_name,role=role,route_bytes=route_bytes,
                         parent_bytes=parent_bytes,image=image,live=live,supply=local)
    except BaseException:
        raise SystemExit(1) from None
