"""Per-attempt NDPNet account for the dedicated signed CPython parent, no CLI.
No kernel-wide subscription. Requires the original closed, immutable image and
clean isolated environment. Never supply a result, callback or account by hand.
"""
import dataclasses
import hashlib
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import select
import stat
import sys
import threading
import time
from collections import Counter
from types import ModuleType

GUARD='dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562'
DEPLOY='6d6b8f26f2a232f23879d324f77ded1697c14430198a0595be7d42a894b4264a'
BILL='c90e1b82662d4cce94eb4d58262d0e2d98ea83535082639443b09aad9814e708'
MAXLOG=8*1024*1024
SINGLE=threading.Lock()
WRITE=os.O_WRONLY|os.O_RDWR|os.O_TRUNC|os.O_CREAT|os.O_APPEND
ALLOWED_ENV=frozenset(('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS',
    'NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS','VECLIB_MAXIMUM_THREADS',
    'CUDA_VISIBLE_DEVICES','NVIDIA_VISIBLE_DEVICES','CUDA_CACHE_DISABLE','XDG_CACHE_HOME',
    'PATH','LANG','LC_ALL','LC_CTYPE','TZ','HOME','PYTHONDONTWRITEBYTECODE','PYTHONUTF8'))
BLAS_INIT=('OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE')
ALLOWED_ENV=ALLOWED_ENV.union(BLAS_INIT)
def startup_ok(env):
    return not set(env)-ALLOWED_ENV and all(env.get(k)=='1' for k in BLAS_INIT)
CONTROL=('label_calls','reservations','usage')
def need(x):
    if not x:
        raise ValueError('account-hold')

def digest(x):
    return hashlib.sha256(x).hexdigest()

def checked(path,h):
    p=Path(path)
    need(p.is_absolute() and p.resolve(strict=True)==p and p.is_file())
    b=p.read_bytes()
    need(digest(b)==h)
    return b

def companion(name,pin):
    path=Path(__file__).resolve().with_name(name)
    src=checked(path,pin)
    m=ModuleType('_signed_'+path.stem)
    m.__file__=str(path)
    exec(compile(src,str(path),'exec',dont_inherit=True),m.__dict__)
    return src,m

def locations(trust):
    view,sha,epoch=trust
    p=PurePosixPath(view)
    need(p.is_absolute() and '..' not in p.parts and str(p)==view and
         type(epoch) is str and epoch and type(sha) is str and len(sha)==64)
    token=digest(json.dumps(trust,ensure_ascii=True,separators=(',',':')).encode('ascii'))
    return tuple(str(p.parent/('ndq3-'+token+s)) for s in ('.in','.out')+tuple('.w%d.%s'%(i,op) for i in range(1,7) for op in ('in','out'))+('.journal',))

NUMERICAL=(('cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py', '6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83'), ('cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py', '377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc'), ('cl1329_keyan11/primary_29a/block_29g/blocks_29g.py', 'f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4'), ('cl1329_keyan11/primary_29a/block_29g/reduce_29g.py', 'b283eaf49b70d0a3200b73e97508e983181b5f8fad5af0b8c96e55ab1beea85f'), ('cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py', '76d30b76a7593dbb38bc03bac84b554d1e018d870929d15250cad2ccfc352555'), ('cl1329_keyan11/primary_29a/p12_29h/bound30p.py', '4b6a35de5948c7ac9323f05a3e93cc390c7331ce993b5fc394d1dee2a71043f2'), ('cl1329_keyan11/primary_29a/p12_29h/parts_30p.py', '89d1ec6fe9b6f86dda6e687b105efae6bf47dff91fa3975865449fcc6b5fb719'), ('cl1329_keyan11/primary_29a/p12_29h/pool_parts.py', 'f684b3a5b383d44fd2d9b5baa319b4e7adc4232f4d13b2f46ca0ced004f701e2'))
def prefix(guard,trust):
    need(type(guard) is bytes and digest(guard)==GUARD)
    pipes=locations(trust)[:-1]
    return ("""import os, sys, subprocess
from multiprocessing import Pipe
from multiprocessing.connection import Connection
from pathlib import Path
_nd_guard=%r
_nd_pipes=%r
def _nd_install(slot):
    exec(compile(_nd_guard,'<signed-q3>','exec'),
         dict(__name__='_nd_guard_q3',CHANNELS=_nd_pipes[2*slot:2*slot+2]))
if __name__!='__main__' or not (sys.flags.isolated and sys.dont_write_bytecode and __debug__) or os.sched_getaffinity(0)!=set(range(16,22)):
    raise SystemExit(2)
if len(sys.argv)==4 and sys.argv[1]=='--nd-f029-peer':
    _slot,_fd=map(int,sys.argv[2:])
    if not 1<=_slot<=6 or _fd<=2 or {'P12Q_SEND','P12Q_RECEIVE'} & os.environ.keys():
        raise SystemExit(2)
    os.set_inheritable(_fd,False)
    _nd_install(_slot)
    _base=Path(__file__).resolve().parents[6]
    _lib=('python'+str(sys.version_info.major)+'.'+str(sys.version_info.minor),'site-packages','dist-packages','lib-dynload')
    _roots=tuple(Path(p).resolve() for p in sys.path if os.path.isabs(p) and Path(p).name in _lib and os.path.isdir(p))
    sys.path[:]=[p for p in sys.path if os.path.isabs(p) and os.path.exists(p) and any(r==Path(p).resolve() or r in Path(p).resolve().parents for r in _roots)]
    _files=%r
    from hashlib import sha256
    for _rel,_pin in _files:
        _file=_base/_rel
        if _file.resolve()!=_file or sha256(_file.read_bytes()).hexdigest()!=_pin:
            raise SystemExit(2)
    sys.path[:0]=list(dict.fromkeys(str((_base/s).parent) for s,_ in _files))
    import parts_30p
    for _rel,_pin in _files:
        _file=_base/_rel
        if Path(sys.modules[_file.stem].__file__).resolve()!=_file:
            raise SystemExit(2)
    with Connection(_fd) as _channel:
        parts_30p.worker(_channel)
    raise SystemExit(0)
if sys.argv[1:]!=['--p12-meter-worker','NDPNet']:
    raise SystemExit(2)
_nd_jobs=[]
_nd_team=[]
_nd_team_owned=_nd_team
try:
    _env={k:v for k,v in os.environ.items() if k not in ('P12Q_SEND','P12Q_RECEIVE')}
    for _slot in range(1,7):
        _end,_far=Pipe(duplex=True)
        _nd_team.append(_end)
        with _far:
            _fd=_far.fileno()
            _nd_jobs.append(subprocess.Popen([sys.executable,'-IB','-X','utf8',__file__,
                '--nd-f029-peer',str(_slot),str(_fd)],pass_fds=(_fd,),close_fds=True,
                stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,env=_env))
    _nd_install(0)
"""%(guard,pipes,NUMERICAL)).encode('ascii')

def prepend(built,pre):
    need(set(built)=={'entry_n.py','keeper_n.py','issuer_n.py'})
    b=built['entry_n.py']
    need(type(b) is bytes and b.startswith(b'import sys\n') and not b.startswith(pre))
    b=b''.join(b'    '+line for line in b.splitlines(True))+b"""
finally:
    for _end in _nd_team_owned:
        _end.close()
    _codes=tuple(proc.wait() for proc in _nd_jobs)
    if _codes!=(0,)*6:
        raise SystemExit(1)
"""
    compile(pre+b,'entry_n.py','exec',dont_inherit=True)
    return dict(built,**{'entry_n.py':pre+b})

def augment(A,C,trust):
    """Before review and installation, independently in both original contexts."""
    pre=prefix(companion('worker_q3.py',GUARD)[0],trust)
    class Assembly:
        def build(self,issuer_bytes,independent_issuer_sha):
            return prepend(A.build(issuer_bytes,independent_issuer_sha),pre)
    class Custodian:
        def __getattr__(self,key):
            return getattr(C,key)
        def assemble_private(self,approved_issuer_sha,grant_path,grant_sha,epoch):
            need((grant_path,grant_sha,epoch)==trust)
            return prepend(C.assemble_private(approved_issuer_sha,*trust),pre)
    return Assembly(),Custodian()

def line(value):
    return json.dumps(value,ensure_ascii=True,allow_nan=False,sort_keys=True,
                      separators=(',',':')).encode('ascii')+b'\n'

class Journal:
    """Parent-only log. One owner under Gate.lock. A broken write is terminal."""
    def __init__(self,path):
        self.path=path
        self.fd=os.open(path,os.O_CREAT|os.O_EXCL|os.O_APPEND|os.O_WRONLY|
                        getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_CLOEXEC',0)|
                        getattr(os,'O_BINARY',0),0o600)
        self.n=self.total=0
        self.chain=digest(b'')
        self.broken=False
        s=os.fstat(self.fd)
        need(stat.S_ISREG(s.st_mode) and s.st_nlink==1 and s.st_size==0)
        self.identity=s.st_dev,s.st_ino
        if sys.platform=='linux':
            need(s.st_uid==os.geteuid() and stat.S_IMODE(s.st_mode)==0o600)
    def check(self):
        s=os.fstat(self.fd)
        need(not self.broken and s.st_size==self.total and s.st_nlink==1
             and os.path.samestat(s,os.lstat(self.path))
             and (s.st_dev,s.st_ino)==self.identity)
    def put(self,*parts):
        self.check()
        self.broken=True
        row=line([self.n+1,self.chain,time.time_ns(),*parts])
        need(len(row)<=16384 and self.total+len(row)<=MAXLOG)
        need(os.write(self.fd,row)==len(row))
        os.fsync(self.fd)
        self.n+=1
        self.total+=len(row)
        self.chain=digest(row)
        self.broken=False
    def close(self):
        os.close(self.fd)

def protected(folder):
    p=Path(folder)
    s=p.lstat()
    need(p.is_absolute() and p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode)
         and s.st_uid==os.geteuid() and not (s.st_mode & 0o077))

def pipe_pair(paths):
    result=[]
    try:
        for path in paths:
            os.mkfifo(path,0o600)
            fd=os.open(path,os.O_RDWR|os.O_NONBLOCK|os.O_NOFOLLOW|os.O_CLOEXEC)
            result.append(fd)
            s=os.fstat(fd)
            need(stat.S_ISFIFO(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600
                 and os.path.samestat(s,os.lstat(path)) and s.st_nlink==1
                 and s.st_uid==os.geteuid())
        return tuple(result)
    except BaseException:
        for fd in result:
            os.close(fd)
        raise

def authority(g):
    rights={}
    for r,info in g['files'].items():
        p=g['proofs'][r]
        need(p['epoch']==g['epoch'] and p['sha256']==info['sha256'] and
             p['isolated_no_label'] is True and
             all(x['isolated_no_label'] is True for x in p['embedded'].values()))
        rights[info['path']]=r
    need(len(rights)==len(g['files'])==9)
    return rights

def count(tally):
    # Raw totals of grant decisions, including denied requests. No worker counters.
    return dict(unlisted=sum(v for (source,k,allow),v in tally.items() if not allow),
                label_calls=sum(v for (source,k,allow),v in tally.items() if k=='label_calls'),
                reservations=sum(v for (source,k,allow),v in tally.items() if k=='reservations'),
                usage=sum(v for (source,k,allow),v in tally.items() if k=='usage' and allow))

def classify(name):
    if name.startswith(('p12.truth','p12.label')):
        return 'label_calls'
    if name.startswith('p12.reserve'):
        return 'reservations'
    if name.startswith('p12.usage'):
        return 'usage'
    return 'forbidden'

def packages():
    # Only isolated interpreter directories, never the working or data directory.
    return tuple(Path(p).resolve() for p in sys.path if p and Path(p).is_absolute()
                 and Path(p).is_dir() and Path(p).name in
                 ('python%d.%d'%sys.version_info[:2],'site-packages','dist-packages','lib-dynload'))

def readable(path,flags,software,admin,libs,dirs):
    if type(path) is not str or not path or '\0' in path or flags & WRITE:
        return None
    p=Path(path)
    if not p.is_absolute() or '..' in p.parts:
        return None
    if str(p) in software or str(p) in admin:
        return 'pinned' if p.resolve()==p else None
    if p.suffix=='.pyc' and p.parent.name=='__pycache__' and not p.exists():
        try:
            if importlib.util.source_from_cache(str(p)) in software:
                return 'absent-cache'
        except ValueError:
            return None
    if p.suffix in ('.py','.pyc','.so','.pyd','.zip','.pth','.txt','.json','.ini','.cfg','.pem'):
        if any(base in p.resolve().parents for base in libs):
            return 'runtime'
    if path in ('/etc/localtime','/usr/share/zoneinfo/UTC','/dev/urandom',
                '/etc/ld.so.cache','/sys/devices/system/cpu/possible',
                '/proc/stat','/proc/meminfo','/proc/filesystems','/proc/diskstats',
                '/proc/self/stat','/proc/self/statm','/proc/self/status','/proc/cpuinfo',
                '/proc/net/dev','/proc/net/snmp','/proc/net/netstat'):
        return 'runtime'
    return None

class Gate:
    def __init__(self,guard,g,trust,entry,attempt,root,bill):
        need(digest(bill)==BILL and g['epoch']==trust[2])
        self.guard=guard
        self.epoch=g['epoch']
        self.req=g['request_sha']
        self.proc=(os.getpid(),g['admitted_ns'])
        self.roles=authority(g)
        self.admin={trust[0],g['reference'],g['landing']}
        self.software={str(Path(root)/r.split('\t')[2]) for r in bill.decode('ascii').splitlines()}
        need(len(self.software)==65 and entry in self.software and len(self.admin)==3
             and not (set(self.roles)&(self.admin|self.software)))
        self.peers=[None]*6
        self.peer_seq=[0]*6
        self.peer_end=[False]*6
        self.arithmetic={str(Path(root)/p) for p,_ in NUMERICAL}
        need(self.arithmetic<=self.software)
        self.paths=locations(trust)
        need(not set(self.paths)&(set(self.roles)|self.software|self.admin|{g['observer']}))
        self.libs=packages()
        self.dirs={str(Path(p).parent) for p in self.software}
        self.out={str(Path(attempt)/(s+'.json')) for s in ('hold','end','limits')}
        self.entry=entry
        self.lock=threading.RLock()
        self.tally=Counter()
        self.traces=Counter()
        self.errors=[]
        self.active={}
        self.eligible=frozenset(self.roles.values())
        self.pending=None
        self.opened=set()
        self.serial=self.event_no=0
        self.pid=self.thread=self.audit_fds=None
        self.stop=threading.Event()
        self.probe=self.popen=self.ready=self.ended=self.exited=self.accepted=False
        self.phase=None
        self.tx=Journal(self.paths[-1])
        self.list_reported=False
        self.software_root=Path(root)
        self.interpreter_roots=frozenset(v for v in sys.path if type(v) is str and os.path.isabs(v))

    def decide(self,who,kind,value,flags):
        if kind=='control':
            return classify(value),False
        if kind=='fd':
            # Existing reviewed pipes/admin FDs only. No path capability conferred.
            return 'wrap',type(value) is int and value>=0
        if who=='numeric':
            if kind=='list':
                return 'imports',bool(value) and (value in {str(Path(p).parent) for p in self.arithmetic} or
                       any(Path(value)==p or p in Path(value).resolve().parents for p in self.libs))
            if kind!='open':return 'forbidden',False
            found=readable(value,flags,self.arithmetic,(),self.libs,())
            return found or 'unlisted',found is not None
        if kind=='list':
            return 'imports',bool(value) and (value in self.dirs or any(
                Path(value)==p or p in Path(value).resolve().parents for p in self.libs))
        if kind=='meter-list':
            return 'existing-meter',who=='child' and value=='/proc'
        if kind not in ('open','meter-open'):
            return 'forbidden',False
        if value in self.roles:
            role=self.roles[value]
            ok=(who=='parent' and self.pending==role and not flags&WRITE and
                role not in self.opened and role not in self.active)
            if ok:
                self.pending=None
                self.opened.add(role)
            return 'role',ok
        if value==os.devnull:
            return 'null',True
        if who=='parent' and value in self.out:
            return 'terminal',self.exited or value.endswith('/hold.json')
        if value in self.paths:
            return 'account',False
        if kind=='meter-open' and who=='child' and not flags&WRITE:
            p=Path(value)
            if len(p.parts)==4 and p.parts[1]=='proc' and p.parts[2].isdigit():
                if p.name=='statm' and value==str(p) and any(
                        v and not self.peer_end[i] and p.parts[2]==str(v) for i,v in enumerate(self.peers)):
                    return 'existing-meter',True
                if p.name=='stat' or (p.parts[2]==str(self.pid) and p.name in ('statm','status')):
                    return 'existing-meter',True
        result=readable(value,flags,self.software,self.admin,self.libs,self.dirs)
        return result or 'unlisted',result is not None

    def record(self,who,k,ok):
        self.tally[who,k,bool(ok)]+=1
        if not ok or k in ('role','terminal','popen','probe','end','ready'):
            self.tx.put('decision',who,k,bool(ok),self.serial)
        if not ok:
            self.errors.append('deny')
            raise PermissionError('account-denied')

    def audit(self,name,args):
        msg=self.guard.event(name,args)
        if msg is None:
            return
        with self.lock:
            if name=='p12.ready':
                self.record('parent','probe',not self.probe and self.phase is None)
                self.probe=True
            elif name=='subprocess.Popen':
                exe,argv,cwd,env=args
                extra={'P12Q_SEND','P12Q_RECEIVE'}
                ok=(not self.popen and self.phase=='before' and self.probe
                    and exe==sys.executable and cwd is None and
                    argv==[exe,'-IB','-X','utf8',self.entry,'--p12-meter-worker','NDPNet']
                    and set(env)==set(os.environ)|extra and
                    all(env[k]==v for k,v in os.environ.items())
                    and all(env[k].isdigit() and stat.S_ISFIFO(os.fstat(int(env[k])).st_mode)
                            for k in extra) and env['P12Q_SEND']!=env['P12Q_RECEIVE'])
                self.record('parent','popen',ok)
                self.popen=True
            else:
                self.decide_and_record('parent',*msg)

    def receive(self,raw,slot):
        with self.lock:
            need(raw.endswith(b'\n') and len(raw)<=4096 and not self.ended)
            seq,pid,kind,val,flags=json.loads(raw)
            if slot:
                i=slot-1
                need(type(seq) is int and seq==self.peer_seq[i]+1 and type(pid) is int
                     and pid>0 and type(flags) is int and not self.peer_end[i])
                if not self.peer_seq[i]:
                    self.record('numeric','ready',kind=='ready' and val==self.pid and
                                pid not in self.peers and pid not in (self.pid,self.proc[0]))
                    self.peers[i]=pid
                else:
                    need(pid==self.peers[i])
                    if kind=='end':
                        self.record('numeric','end',val==self.pid)
                        self.peer_end[i]=True
                    else:
                        self.decide_and_record('numeric',kind,val,flags)
                self.peer_seq[i]=seq
                return str(seq).encode('ascii')+b'+'
            need(type(seq) is int and seq==self.serial+1 and type(pid) is int
                 and pid==self.pid and type(flags) is int)
            self.serial=seq
            if not self.ready:
                self.record('child','ready',kind=='ready' and val==self.proc[0])
                self.ready=True
            elif kind=='end':
                self.record('child','end',val==self.proc[0] and all(self.peer_end))
                self.ended=True
            else:
                self.decide_and_record('child',kind,val,flags)
            return str(seq).encode('ascii')+b'+'

    def one(self,slot):
        rx,tx=self.audit_fds[2*slot:2*slot+2]
        msg=os.read(rx,4097)
        try:
            reply=self.receive(msg,slot)
        except BaseException:
            os.write(tx,b'-')
            raise
        need(os.write(tx,reply)==len(reply))

    def serve(self):
        try:
            reads=self.audit_fds[::2]
            while not self.stop.is_set() and not self.ended:
                for fd in select.select(reads,[],[],0.15)[0]:
                    self.one(reads.index(fd))
        except BaseException:
            with self.lock:
                self.errors.append('channel')
                self.tx.put('channel-failed',self.serial)

    def bind(self,pid):
        need(type(pid) is int and pid>0 and self.pid is None and self.popen)
        self.pid=pid
        until=time.monotonic()+30
        for slot,fd in enumerate(self.audit_fds[::2]):
            need(select.select([fd],[],[],max(0,until-time.monotonic()))[0])
            self.one(slot)
        need(self.ready and all(self.peers) and len(set(self.peers))==6)
        self.thread=threading.Thread(target=self.serve,name='nd-account')
        self.thread.start()

    def drain(self):
        self.stop.set()
        if self.thread is not None and self.thread.ident is not None:
            self.thread.join()
        if self.audit_fds and select.select(self.audit_fds[::2],[],[],0)[0]:
            self.errors.append('undrained')

    def physical(self,e):
        need(e.serial==self.event_no+1 and e.process==self.proc)
        self.event_no=e.serial
        if e.error:
            self.errors.append('physical')
        elif e.kind=='birth':
            need(e.serial==1)
        elif e.kind=='open':
            need(e.role in self.opened and e.role not in self.active and e.readonly)
            self.active[e.role]=e.handle
        elif e.kind=='close':
            need(self.active.pop(e.role)==e.handle)
        else:
            need(e.kind=='exit')

    def append(self,kind,*args):
        if kind=='exit':
            self.drain()
        with self.lock:
            dump=[dataclasses.asdict(v) if dataclasses.is_dataclass(v) else v for v in args]
            self.tx.put(kind,*dump)
            try:
                if kind=='spawn':
                    self.bind(*args)
                elif kind=='physical':
                    self.physical(*args)
                elif kind=='request' and args[0]=='open':
                    need(self.pending is None and args[1] in self.roles.values())
                    self.pending=args[1]
                elif kind=='progress':
                    need(not self.exited and len(args)==1 and type(args[0]) is str)
                elif kind=='worker':
                    self.traces[args[1]]+=1
                elif kind=='exit':
                    need(not self.exited and args[0]==self.pid)
                    self.exited=True
                    if args[1]!=0 or not self.ended:
                        self.errors.append('terminal')
                elif kind=='accepted':
                    need(self.phase=='after' and self.exited and args==(self.pid,)
                         and not self.errors and not self.active and self.pending is None
                         and self.opened==set(self.roles.values()) and self.traces['last']==1)
                    self.accepted=True
                elif kind in ('hold','protocol-failed','rejected','close-failed','aborted-close'):
                    self.errors.append(kind)
                else:
                    need(kind in ('account','request'))
                return True
            except BaseException:
                self.errors.append('transition')
                self.tx.put('transition-failed',kind)
                raise

    def account(self,phase,epoch,pid):
        with self.lock:
            need(epoch==self.epoch and pid==self.pid and os.getpid()==self.proc[0])
            if phase=='before':
                need(self.phase is None and pid is None and threading.active_count()==1
                     and startup_ok(os.environ))
                self.audit_fds=pipe_pair(self.paths[:-1])
                sys.addaudithook(self.audit)
                sys.audit('p12.ready')
                need(self.probe)
            elif phase=='after':
                need(self.exited)
            elif phase=='bound':
                need(self.phase=='before' and self.ready)
            else:
                need(phase in ('read','last') and self.phase in ('bound','read'))
                need(self.traces['snapshot']>=1 and self.traces['last']==int(phase=='last'))
            self.tx.check()
            status=count(self.tally)
            denied=sum(n for (a,k,ok),n in self.tally.items() if not ok)
            no_cap=(len(self.eligible)==9 and self.eligible.isdisjoint(CONTROL) and
                    not any(ok and n and k in CONTROL for (a,k,ok),n in self.tally.items()))
            isolated=(self.probe and no_cap and not denied and
                      all(not os.get_inheritable(f) for f in (*self.audit_fds,self.tx.fd)))
            covered=(isolated and not self.errors and
                     ((phase=='before' and not self.popen) or
                      (self.popen and self.ready and pid is not None and
                       (self.exited and self.ended if phase=='after' else
                        self.thread is not None and self.thread.is_alive()))))
            self.phase=phase
            row=dict(epoch=epoch,request_sha=self.req,phase=phase,pid=pid,
                     tree_covered=covered,isolated=isolated,no_label_capability=no_cap,
                     lost=len(self.errors),account=status,at_ns=time.time_ns())
            self.tx.put('barrier',row,self.serial,sorted(self.tally.items()),self.errors[:16])
            return row

    def close(self):
        try:
            self.drain()
            if self.audit_fds:
                for f in self.audit_fds:
                    os.close(f)
        finally:
            self.tx.close()

    def list_origin(self,value):
        # Lexical classification after a refusal. Never resolve, stat, open or log a name.
        if type(value) is not str or not value:
            return 'no-name'
        p=PurePosixPath(value)
        if not p.is_absolute() or '..' in p.parts or str(p)!=value:
            return 'noncanonical'
        if value=='/proc':
            return 'proc-unclassified'
        if self.software_root==p:
            return 'software-root'
        if self.software_root in p.parents:
            if value in self.dirs:
                return 'software-direct'
            if any(p in PurePosixPath(d).parents for d in self.dirs):
                return 'software-ancestor'
            return 'software-other'
        if value in self.interpreter_roots:
            return 'interpreter-search'
        if any(q==p or q in p.parents for q in self.libs):
            return 'interpreter-library'
        return 'other'

    def decide_and_record(self,who,kind,value,flags):
        category,ok=self.decide(who,kind,value,flags)
        try:
            self.record(who,category,ok)
        except PermissionError:
            if (kind=='list' and category=='imports' and not ok and not self.list_reported
                    and who in ('parent','child') and not self.tx.broken):
                self.list_reported=True
                self.tx.put('list-origin',who,self.list_origin(value),36,252,
                            309 if who=='parent' else 325)
            raise

def start(*,parent_home,independent_pin,root,entry_pair,attempt,bill,table,parent_map,
          index,approved_fields,g,witness,terms,trust,grant_bytes,grant_cap):
    """Invoke once under the authentic original grant, in an otherwise unused parent."""
    need(sys.platform=='linux' and sys.implementation.name=='cpython' and
         sys.flags.isolated and sys.dont_write_bytecode and __debug__ and
         os.getuid()==os.geteuid()!=0 and SINGLE.acquire(False))
    envelope,=[item for item in terms['chosen'] if item['cell']=='NDPNet']
    need(envelope['tasks']==16 and envelope['scratch']>=MAXLOG and envelope['inodes']>=3)
    protected(Path(trust[0]).parent)
    raw,guard=companion('worker_q3.py',GUARD)
    _,Z=companion('deploy_q2.py',DEPLOY)
    entry,pin=entry_pair
    need(checked(entry,pin).startswith(prefix(raw,trust)))
    gate=Gate(guard,g,trust,entry,attempt,root,bill)
    try:
        gate.tx.put('scope',gate.proc,gate.epoch,gate.req,attempt,pin,GUARD,DEPLOY)
        result=Z.start(parent_home=parent_home,independent_pin=independent_pin,root=root,
            entry_pair=entry_pair,attempt=attempt,bill=bill,table=table,parent_map=parent_map,
            index=index,approved_fields=approved_fields,g=g,witness=witness,terms=terms,
            trust=trust,grant_bytes=grant_bytes,grant_cap=grant_cap,
            append=gate.append,account=gate.account)
        need(gate.accepted and not gate.errors)
        gate.tx.put('complete',gate.pid,gate.serial,gate.event_no)
        return result
    except BaseException:
        if not gate.tx.broken:
            gate.tx.put('stopped',gate.phase,gate.pid,gate.serial,gate.errors[:16])
        raise
    finally:
        gate.close()
