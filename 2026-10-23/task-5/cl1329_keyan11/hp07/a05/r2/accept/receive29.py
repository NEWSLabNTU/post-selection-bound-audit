"""Research 11 HP07-a05. Single synchronous 241 entry inside the original
scheduling process. Inputs are from trusted dispatch, never supplied by a
holder child. Authority adjudicates the prepared order under the actual
exclusive interval. This module neither grants nor releases an interval.
"""
from pathlib import Path
from types import ModuleType
import os,sys,stat,hashlib,socket,json,threading,time,resource

ROOT=Path('/home/thsxw/KEYAN11_CL1329_HP_41f62856e11a3535')
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
DISK='41f62856e11a3535448c914526ded60f9f0ccad861c6ec1134a167b91fad1de1'
SUPPLY='56adcee5bd7a63a11dde1186cde27fd988197ae5031d4e38210ef62b751989ec'
A01='03f7569936c9a10f33a35bb8c4f7f65def2d9f638127cab1103837a5c5eb3bcd'
A02='b675386dfbb1ed6c18c7884bb0347506241f16a85a5f13108029bdd50cdaaaa7'
ONCE=threading.Lock()
def need(x):
    if not x:raise ValueError('HP07-a05 hold, preserve all prior records')
def sha(b):
    need(type(b) is bytes and b)
    return hashlib.sha256(b).hexdigest()
def module(name,pin):
    p=ROOT/name
    need(p.resolve(strict=True)==p)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        a=os.fstat(f.fileno())
        need(stat.S_ISREG(a.st_mode) and a.st_uid==1000090 and a.st_nlink==1)
        need(stat.S_IMODE(a.st_mode)==0o400 and 0<a.st_size<1048576)
        raw=f.read(a.st_size+1)
        need(len(raw)==a.st_size and sha(raw)==pin and os.path.samestat(a,p.lstat()))
        need(a.st_ctime_ns==os.fstat(f.fileno()).st_ctime_ns)
    m=ModuleType(p.stem)
    m.__file__=str(p)
    exec(compile(raw,str(p),'exec',dont_inherit=True),vars(m))
    return m

def receive(*,site,schedule,costs,allocation,commitments,commitments_pin,
            a01,a02,common,authenticate,retain,adjudicate):
    need(ONCE.acquire(False) and sys.platform=='linux' and os.geteuid()==os.getuid()==1000090)
    pid=os.getpid()
    need(socket.gethostname()=='newslab-server-241' and sys.executable==PY)
    need(__debug__ and sys.flags.isolated and sys.dont_write_bytecode and os.getenv('TMUX_PANE'))
    need(threading.active_count()==1 and len(os.listdir('/proc/self/task'))==1)
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    st=ROOT.lstat()
    need(st.st_uid==1000090 and stat.S_ISDIR(st.st_mode) and stat.S_IMODE(st.st_mode)==0o700)
    need(sha(a01)==A01 and sha(a02)==A02)
    need(allocation['parent']==pid and allocation['exclude_k6_until']=='Registry.close')
    need(site['valid_from_ns']<=time.time_ns() and schedule['start_ns']<=time.time_ns())
    need(0<schedule['full_run_ns']<=schedule['end_ns']-time.time_ns())
    need(schedule['end_ns']<=min(site['valid_until_ns'],allocation['until_ns']))
    need(site['boot']==allocation['boot']==Path('/proc/sys/kernel/random/boot_id').read_text().strip())
    need('mtr_accept_release' not in site['evidence'] and 'release_basis' not in schedule)
    need(callable(adjudicate) and callable(authenticate) and callable(retain))
    supply=module('supply25.py',SUPPLY)
    disk=module('disk26.py',DISK)
    terminal=supply.terminal()
    raw=supply.release_bytes(terminal,common,site,schedule)
    decisions=dict(common,release=raw)
    basis=sha(raw)
    site=dict(site,evidence=dict(site['evidence'],mtr_accept_release=basis))
    schedule=dict(schedule,release_basis=basis)
    # No provisional registry. Reject absent/negative original evidence
    # before asking the scheduler to decide about this exact order.
    verified=dict(terminal,**decisions)
    pins={k:sha(v) for k,v in verified.items()}
    need(authenticate('HP07-a05/MTR06-resource-clear',supply.GPU,dict(verified),dict(pins)) is True)
    need(retain(raw)==basis)
    def bound(kind,x,y,z):
        if kind=='HP07-a05/MTR06-resource-clear':
            return x==supply.GPU and y==verified and z==pins
        need(kind in ('K6_EXIT','HP07_DISK'))
        return authenticate(kind,x,y,z)
    args=dict(costs=costs,a01=a01,a02=a02,a02_pin=A02,allocation=allocation,authenticate=bound)
    use,left,right,order=disk.prepare(site=site,schedule=schedule,commitments=commitments,
        commitments_pin=commitments_pin,retain=retain,**args)
    # Independent scheduler returns its committed pin, not a digest from
    # this receiver. Bind it to the same PID before the sole invocation.
    order_pin=adjudicate(order)
    need(type(order_pin) is str and sha(order)==order_pin and os.getpid()==pid)
    return use(terminal=terminal,decisions=decisions,site=left,schedule=right,
               original_order_pin=order_pin,**args)
