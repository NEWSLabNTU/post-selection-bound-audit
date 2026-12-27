"""Future 142 CPU supervisor. The external operator verifies entry bytes before invocation."""
import os
import sys
import resource
import socket
import stat
import subprocess
from pathlib import Path

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from contract import (RUN,WF,PY,EXE,ROOT,ENTRY,CONTROL,OUTPUT,RECORDS,MODULE,ADDENDUM,
                      IDENTITY,ADMIN,OUTPUTS,need,valid,wire,sha,once,now,stamp,validate)
import json

INBOX=ENTRY/'receipts'
PKG='cl1308_wf_womd_tables'
CODE={'supervisor.py','contract.py','outer.sh'}|{PKG+'/'+n for n in
      ('__init__.py','private.py','tables.py','independent.py','identity.json','consumer.py')}
OUTPUT_RECEIPTS=('start.json','pid.json','claim.json','runtime.json','close.json','raw.json')


def safe(path,directory=False):
    s=path.lstat()
    need(path.resolve(strict=True)==path and s.st_uid==os.geteuid())
    if directory:
        need(stat.S_ISDIR(s.st_mode) and stat.S_IMODE(s.st_mode)==0o700)
    else:
        need(stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600 and s.st_nlink==1 and s.st_size>0)


def get(p,h=None):
    safe(p)
    b=p.read_bytes()
    if h is not None:need(sha(b)==h)
    return b


def load(n):return json.loads(get(CONTROL/n))
def save(n,v):once(CONTROL/n,wire(v))


def common(mh,pc):
    need(valid(mh) and valid(pc) and HERE==ENTRY and Path(__file__)==ENTRY/'supervisor.py')
    need(ROOT.resolve(strict=True)==ROOT and ROOT.stat().st_uid==os.geteuid())
    need(socket.gethostname()=='arm-a100' and sys.executable==PY and sha(Path(PY).read_bytes())==EXE)
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and not os.getenv('LD_PRELOAD'))
    safe(ENTRY,True)
    safe(ENTRY/PKG,True)
    files=json.loads(get(ENTRY/'FILES.json',mh))
    safe(INBOX,True)
    allowed=CODE|{PKG,'FILES.json','receipts'}|{'receipts/'+n for n in (*ADMIN,'ACTIVE.json')}
    need(set(files)==CODE and {p.relative_to(ENTRY).as_posix() for p in ENTRY.rglob('*')}==allowed)
    for n,h in files.items():get(ENTRY/n,h)
    need(Path(sys.modules['contract'].__file__).resolve()==ENTRY/'contract.py')
    need(set(os.listdir(INBOX))==set(ADMIN)|{'ACTIVE.json'})
    active=json.loads(get(INBOX/'ACTIVE.json',pc))
    record=active['record']
    raw={n:get(INBOX/n,record['source'][n]) for n in ADMIN}
    validate(record,raw,mh)
    need(stamp(record['times']['effective'])<=stamp(active['reserved'])<=stamp(now()))
    return record,raw,files


def runtime(record,files):
    import numpy as np
    need(np.__version__==record['runtime']['numpy_version'])
    need(np.lib.NumpyVersion(np.__version__)>='1.22.0')
    lib=Path(PY).parents[1]/'lib/python3.10/site-packages/numpy'
    core=[m for n,m in tuple(sys.modules.items()) if n in
          ('numpy.core._multiarray_umath','numpy._core._multiarray_umath')
          and str(getattr(m,'__file__','')).endswith('.so')]
    need(len(core)==1)
    src=Path(np.__file__).resolve()
    ext=Path(core[0].__file__).resolve()
    need(src==lib/'__init__.py' and lib in ext.parents)
    need(sha(src.read_bytes())==record['runtime']['numpy_init_sha256'])
    need(sha(ext.read_bytes())==record['runtime']['numpy_core_sha256'])
    names=(PKG,PKG+'.private',PKG+'.tables',PKG+'.independent')
    modules={}
    for name in names:
        p=Path(sys.modules[name].__file__).resolve()
        rel=PKG+'/'+('__init__' if name==PKG else name.split('.')[-1])+'.py'
        need(p==ENTRY/rel and sha(p.read_bytes())==files[rel])
        modules[rel]=files[rel]
    need(not any(n=='torch' or n.startswith('torch.') for n in sys.modules))
    return dict(pid=os.getpid(),python=sys.version,exe=PY,exe_sha256=EXE,modules=modules,
                numpy=np.__version__,numpy_path=str(src),core_path=str(ext),
                numpy_init_sha256=record['runtime']['numpy_init_sha256'],
                numpy_core_sha256=record['runtime']['numpy_core_sha256'],utc=now())


class Owner:
    def __init__(self,record,raw,files,pc):
        self.record,self.raw,self.files,self.pc=record,raw,files,pc
        self.sent=self.claimed=self.closed=False
        self.terminal=sha(raw['terminal.json'])

    def verified_wft_receipts(self,wf):
        need(wf==WF and not self.sent)
        self.sent=True
        return tuple(self.raw[n] for n in ADMIN)

    def claim_postfreeze_once(self,run,wf,terminal,module,addendum,identity,source,dest):
        need(self.sent and not self.claimed and not self.closed)
        need((run,wf,terminal,module,addendum,identity,source,dest)==
             (RUN,WF,self.terminal,MODULE,ADDENDUM,IDENTITY,str(RECORDS),str(OUTPUT)))
        need(not os.path.lexists(OUTPUT) and load('start.json')['outer_pid']==os.getppid())
        validate(self.record,self.raw,self.record['manifest'])
        save('runtime.json',runtime(self.record,self.files))
        save('claim.json',dict(pid=os.getpid(),run=RUN,pc_claim=self.pc,terminal_sha256=terminal,
                               manifest=self.record['manifest'],utc=now()))
        self.claimed=True
        return True

    def confirm_closed_private(self,run,terminal,hashes):
        need(self.claimed and not self.closed and run==RUN and terminal==self.terminal)
        need(set(hashes)==OUTPUTS and all(valid(h) for h in hashes.values()))
        safe(OUTPUT,True)
        need(set(os.listdir(OUTPUT))==OUTPUTS)
        for name in OUTPUTS:safe(OUTPUT/name)
        # Metadata only. The original writer supplied digests after write, sync and close.
        for fd in Path('/proc/self/fd').iterdir():
            try:target=os.readlink(fd)
            except FileNotFoundError:continue
            need(target not in (str(RECORDS),str(OUTPUT)) and not target.startswith(str(OUTPUT)+'/'))
        save('close.json',dict(pid=os.getpid(),run=RUN,terminal_sha256=terminal,
                               sha256=hashes,independent_match=True,closed=now()))
        self.closed=True
        return True

    def hold_without_retry(self,run):
        need(run==RUN)
        save('child_hold.json',dict(run=RUN,pid=os.getpid(),utc=now()))


def child(mh,pc):
    safe(CONTROL,True)
    start=load('start.json')
    need(start['outer_pid']==os.getppid() and start['pc_claim']==pc and start['manifest']==mh)
    need(start['argv']==[PY,'-I','-B',*sys.argv])
    record,raw,files=common(mh,pc)
    need(not any(n.split('.')[0]==PKG for n in sys.modules))
    from cl1308_wf_womd_tables import private
    owner=Owner(record,raw,files,pc)
    result=private.guarded(owner)
    need(owner.closed and result==dict(run=RUN,terminal_sha256=owner.terminal,sha256=load('close.json')['sha256']))


def supervise(mh,pc):
    record,raw,_=common(mh,pc)
    need(not os.path.lexists(OUTPUT))
    CONTROL.mkdir(mode=0o700)
    d=os.open(ROOT,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(d)
    finally:os.close(d)
    safe(CONTROL,True)
    argv=[PY,'-I','-B',str(ENTRY/'supervisor.py'),mh,pc,'child']
    save('start.json',dict(run=RUN,outer_pid=os.getpid(),started=now(),pc_claim=pc,
                           argv=argv,argv_sha256=sha(wire(argv)),manifest=mh))
    with subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,
                          stderr=subprocess.DEVNULL,cwd=ENTRY,close_fds=True) as proc:
        save('pid.json',dict(pid=proc.pid,utc=now()))
        rc=proc.wait()
    save('raw.json',dict(pid=proc.pid,outer_pid=os.getpid(),rc=rc,utc=now()))
    need(rc==0 and not os.path.lexists(CONTROL/'child_hold.json'))
    need(set(os.listdir(CONTROL))==set(OUTPUT_RECEIPTS))
    for n in OUTPUT_RECEIPTS[1:]:need(load(n)['pid']==proc.pid)
    claim=load('claim.json')
    close=load('close.json')
    need(claim['pc_claim']==pc and claim['manifest']==mh)
    need(claim['terminal_sha256']==close['terminal_sha256']==sha(raw['terminal.json']))
    need(close['independent_match'] is True and set(close['sha256'])==OUTPUTS)
    need(all(valid(h) for h in close['sha256'].values()))
    save('complete.json',dict(run=RUN,pc_claim=pc,manifest=mh,terminal_sha256=close['terminal_sha256'],
         receipts={n:sha(get(CONTROL/n)) for n in OUTPUT_RECEIPTS},sha256=close['sha256'],utc=now()))


if __name__=='__main__':
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    try:
        if len(sys.argv)==3:supervise(*sys.argv[1:])
        elif len(sys.argv)==4 and sys.argv[3]=='child':child(*sys.argv[1:3])
        else:raise ValueError()
    except BaseException:
        # Exclusive control/PC reservations are never cleared, including on a signal or missing receipt.
        sys.exit(41)
