"""Trusted custodian interface for the common read stage. Not a launcher.
Import after the pinned F0-29 consumer. No default permit or filesystem fallback.
No caller-selected paths. Only the parent constrains the process and its children.
"""
from pathlib import Path
import os
import sys
import hashlib
import threading
from types import SimpleNamespace

HERE=Path(__file__).resolve().parent
PINS={
 "anchor_n": "328014397b852ae1ce91a4d60c587631a64ee50feb633332e7f7f6ebacf7deda",
 "project_n": "ea27e3ac706e3b5d4704558384f4c9de78947eb1c603c484912196af6a53d9cc",
 "packet_n": "035c31b3162c81b3a633ece84104c1750d1c50dd57aad0d0d132bd1686b53d12",
 "r9_n": "82a37cf25a9db8b8f9ac7b2aadda8fc5e764a2ee9d15d98875e01a442ba119c3",
 "primitives_n": "5a735fa673c1d86b2d14c5d3dab84a16614547db0c63ee79866e7dfc14d8a969"
}

def check(condition,stage):
    if not condition:
        raise ValueError(stage)

for _name,_pin in PINS.items():
    _p=HERE/(_name+'.py')
    check(_p.resolve()==_p and hashlib.sha256(_p.read_bytes()).hexdigest()==_pin,'local-code')
    check(_name not in sys.modules or Path(sys.modules[_name].__file__).resolve()==_p,'shadow')
import anchor_n as a
import project_n as core
for _name in PINS:
    check(Path(sys.modules[_name].__file__).resolve()==HERE/(_name+'.py'),'origin')
for _module,_pin in ((core.m.intake,'6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf'),(core.m.link,'78c7ab85c6584dd2a6d46350d4db0847595bd79c4e61b42a458f1fdd2b35c3ae')):
    check(hashlib.sha256(Path(_module.__file__).read_bytes()).hexdigest()==_pin,'common-code')
check(core.m.link.project is core.m.intake.project and core.m.r9.r is sys.modules['primitives_n'],'type-origin')

def contract():
    # Mirrors deep_dt_b_02, CL1318 and the B4 independent reader in the approved code tree.
    return SimpleNamespace(SEEDS=a.SEEDS,SHARED=dict(a.SHARED),FIXED=dict(a.FIXED),TAG=a.TAG,
        WEIGHTS=dict(a.WEIGHTS),B1_ATTEMPT=dict(a.B1_ATTEMPT),INDEX=a.INDEX,ACT=a.ACT,
        CLOSE_IDENT=a.CLOSE_IDENT,N=a.N,ROWB=a.ROWB,NWIN=a.NWIN,SUPERSET=5867,LIVE=3247,
        REFERENCE=a.T1_SOFTWARE['bridge/reader.py'])

def _site():
    import pwd,socket,resource
    check(sys.platform=='linux' and sys.flags.isolated and sys.dont_write_bytecode and __debug__
          and os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
          and socket.gethostname()=='newslab-server-241' and resource.getrlimit(resource.RLIMIT_CORE)[0]==0,
          'site')

def _fetch(role,sizes,stamp):
    p=a.FIXED[role]
    check(a.metadata(role)==stamp,'before-open')
    # Walk fixed absolute parents without following links, even during a directory swap.
    flags=os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW
    parent=os.open(p.anchor,flags)
    try:
        for part in p.parts[1:-1]:
            child=os.open(part,flags,dir_fd=parent)
            os.close(parent)
            parent=child
        fd=os.open(p.name,os.O_RDONLY|os.O_NONBLOCK|os.O_NOFOLLOW,dir_fd=parent)
    finally:
        os.close(parent)
    with os.fdopen(fd,'rb') as f:
        check(a.state(os.fstat(fd))==stamp,'opened-identity')
        spans=sizes or (stamp[5],)
        check(sum(spans)==stamp[5] and all(type(x) is int and x>0 for x in spans),'member-length')
        chunks=tuple(f.read(n) for n in spans)
        check(tuple(map(len,chunks))==spans and f.read(1)==b'','changed-size')
        check(a.state(os.fstat(fd))==stamp==a.metadata(role),'after-read')
    return chunks

def _drive(keeper,constants,closed,document,pin,identity,fetch):
    check(type(document) is bytes and a.pin(pin) and a.sha(document)==pin,'scope-bytes')
    release=a.strict(document)
    expected,_=core.scope(closed,constants,release)
    # No file is opened to discover suitability. All twelve roles are independently selected
    # and verified by the owner BEFORE their filesystem metadata is consulted.
    check(keeper.confirm(pin,tuple(expected.items())) is True,'independent-proof')
    stamps={k:identity(k) for k in expected}
    check(len(set((s[0],s[1]) for s in stamps.values()))==len(expected),'aliased-file')
    seen=[]
    def read_member(role,sizes):
        check(role==tuple(expected)[len(seen)] and keeper.current(pin) is True,'current')
        chunks=fetch(role,sizes,stamps[role])
        seen.append((role,stamps[role]))
        return chunks
    projected=core.assemble(closed,constants,release,read_member)
    check(tuple(k for k,_ in seen)==tuple(expected) and keeper.current(pin) is True,'read-set')
    # Independently compare actual opens including descendants and counters, not merely this list.
    check(keeper.reconcile(pin,tuple(seen)) is True,'open-audit')
    return projected

def _once(op):
    lock=threading.Lock()
    def read():
        check(lock.acquire(blocking=False),'consumed')
        # Intentionally never release: success, exception and reentry all consume this handle.
        return op()
    return read

def bind(keeper):
    """Called in the CPU worker by its original custodian, after separate live review.
    keeper.admit validates the externally authenticated scope, enforces the allowlist,
    starts file-open observation, and returns (original B4 close bytes, scope bytes,
    externally bound scope sha256). It may not infer evidence from the products.
    The outer custodian is responsible for auditing failures and genuine final exit.
    """
    def take():
        _site()
        close,document,pin=keeper.admit(a.TAG,a.CLOSE_IDENT,tuple(a.FIXED))
        try:
            check(type(close) is bytes,'original-close')
            closed=a.close_record(close)
            return _drive(keeper,contract(),closed,document,pin,a.metadata,_fetch)
        except BaseException:
            keeper.failed()
            raise
    return _once(take)
