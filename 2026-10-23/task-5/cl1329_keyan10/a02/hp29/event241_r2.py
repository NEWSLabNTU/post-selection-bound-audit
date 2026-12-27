"""Coordinator functions inside the original 241 scheduling process only.
The caller authenticates release evidence independently and keeps custody of
the actual slot through handover. No command parser, service or fallback."""
import hashlib,os,sys,time,resource,socket,stat,json,types,fcntl
from pathlib import Path
from contextlib import contextmanager
HOME=Path('/home/thsxw')
WF=HOME/'WF_CL1324'
MAN='ada8ae62927a476b2893e9330c3920c449c2e9fe515e4c707ada18cf4e240976'
PREP='2956760debc5e922077720e9fe27b5f38a349116714d41b2c5051601cc25b7e0'
HOOK='3ad2060765f83a66275ed7d6bdf3da343db8d72ebfd16153635ca3272d92b16c'
LOAD='509f7601164692b3972308e00858bbf29f17418cc94c85daeb5fc5fcb3caf681'
OFF='cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49'
COORD='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
OWNER='aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d'
def need(x):
    if not x: raise RuntimeError('241 HOLD')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def load(name,raw,pin):
    need(type(raw) is bytes and sha(raw)==pin)
    m=types.ModuleType(name)
    exec(compile(raw,name+'.py','exec',dont_inherit=True),vars(m))
    return m
def local():
    need(socket.gethostname()=='newslab-server-241' and os.geteuid()==os.getuid()==1000090)
    need(sys.flags.isolated and sys.dont_write_bytecode and __debug__ and os.getenv('TMUX_PANE'))
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    os.umask(0o077)
def hook():
    local()
    p=WF/'wf24/hook24.py'
    a=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(a.st_mode) and a.st_uid==os.getuid()
         and stat.S_IMODE(a.st_mode)==0o600 and a.st_nlink==1)
    return load('hook24',p.read_bytes(),HOOK)
def register(role,handler_sha):
    # Only for an actual authenticated persistent __main__ with external review.
    return hook().register_parent(role,MAN,PREP,handler_sha)
@contextmanager
def slot():
    # Shared local interlock supplements the scheduler's actual exclusive lease.
    # The lock belongs to the open directory description. No persistent service.
    local()
    fd=os.open(HOME,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY|os.O_CLOEXEC)
    try:
        a=os.fstat(fd)
        need(a.st_uid==1000090 and stat.S_IMODE(a.st_mode)==0o700)
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        yield
    finally:os.close(fd)
def wayformer(role,registration,decision_pin,decision,originals):
    need(role=='O' and sha(originals['pc_off'])==OFF)
    with slot():
        x=hook().dispatch(role,MAN,PREP,registration,decision_pin,decision,originals)
        need(set(x)=={'received','handover'})
        return x
def cpu_after_separate_grant(registration,decision_pin,decision,originals):
    # Distinct CPU process. Does not use or hold the GPU slot.
    return hook().dispatch('CPU',MAN,PREP,registration,decision_pin,decision,originals)
def hp07(loader,originals,site_pin,schedule_pin,lease,pc_off):
    # lease supplied by the original authority, never constructed from a local
    # success flag. Raw originals are the authenticated JSON administrative
    # fields only. Attach the independent pins after verifying the exact bytes.
    need(sha(pc_off)==OFF and sha(originals['owner'])==OWNER)
    need(lease.parent==os.getpid() and lease.authority==COORD)
    def checked(k,pin):
        b=originals[k]
        need(type(b) is bytes and sha(b)==pin)
        def unique(pairs):
            need(len(dict(pairs))==len(pairs))
            return dict(pairs)
        o=json.loads(b,object_pairs_hook=unique)
        need(not set(o).intersection({'release_pin','sha256'}))
        return types.SimpleNamespace(**o)
    site=checked('site',site_pin)
    schedule=checked('schedule',schedule_pin)
    site.release_pin=site_pin
    schedule.sha256=schedule_pin
    need(site.authenticated is True and schedule.authenticated is True)
    need(schedule.end_ns<=min(lease.until_ns,site.valid_until_ns))
    need(site.valid_from_ns<=time.time_ns()<site.valid_until_ns)
    with slot():
        entry,assets=load('load24',loader,LOAD).load_code()
        return load('accept24_split',entry,'280c864d0e48158736a43ab01ef616a40cce1f9e19304ca4d3629ac800ac39c4').receive(
            assets,site,schedule,originals,lease)
