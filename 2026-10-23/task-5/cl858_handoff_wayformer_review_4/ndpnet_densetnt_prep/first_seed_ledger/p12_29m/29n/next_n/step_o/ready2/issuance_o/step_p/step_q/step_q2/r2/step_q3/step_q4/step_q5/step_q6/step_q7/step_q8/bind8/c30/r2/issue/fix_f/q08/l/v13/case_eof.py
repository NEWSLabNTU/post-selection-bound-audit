from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace as NS
from contextlib import contextmanager
from contextvars import ContextVar
import sys,os,json,ast,time,math

here=Path(__file__).resolve()
r=here.parent
base=r.parent
def source(path,pin):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==pin
    return raw
def load(path,pin,names=None,**extra):
    raw=source(path,pin)
    ns=dict(__file__=str(path),__name__='fixture',**extra)
    tree=ast.parse(raw)
    if names:
        tree.body=[x for x in tree.body if isinstance(x,(ast.FunctionDef,ast.ClassDef)) and x.name in names]
        assert {x.name for x in tree.body}==set(names)
    exec(compile(tree,str(path),'exec'),ns)
    return NS(**ns)

client=load(base/'v12/support/parent/client_q.py','288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319')
ctl=load(Path('cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py'),
    'ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e',
    ('_number','_project','_decode'),LABELS=('total','read','project-and-draw'),WORLDS=(),json=json,math=math)
if len(sys.argv)>1:
    assert sys.argv[1:]==['--p12-meter-worker','NDPNet']
    link=load(r/'w6/rev/link_n.py','be5b6cdbc94e0e9d972d4157676695562d29837932c5585ec089a586a0a184da')
    issuer=load(base/'v12/entry/step_o/ready2/issuance_o/step_p/step_q/step_q2/issuer_joint.py',
        '8069264860287563a34355ce77b5b9c7afd091ea74d4e4522416705e27ee5be6',('session',),contextmanager=contextmanager)
    profile=load(r/'w6/rev/parts_30p.py','89d1ec6fe9b6f86dda6e687b105efae6bf47dff91fa3975865449fcc6b5fb719',
        ('_Team','attached'),contextmanager=contextmanager,_current=ContextVar('fixture',default=None),check=link.need)
    profile.TEAM_SIZE=6
    profile.require_team=lambda:None
    class Meter:
        def __init__(self): self.rows={}
        @contextmanager
        def measure(self,report):
            report['stages']=self.rows
            with self.stage('total'): yield
        @contextmanager
        def stage(self,key):
            try: yield
            except BaseException:
                self.rows[key]=dict(status='failed',samples=1,seconds=0,misses=0)
                raise
    mod=NS(paired_h=profile,Meter=Meter)
    job=load(r/'w6/rev/job29r2.py','b54366e8df28b6637d4c2cee1abc8e1cedb7c4cb2b7dc7b41455fd717be87f1c',
             ('workload',),need=link.need,link=mod,f=NS(NAMES=('NDPNet',)),control=ctl)
    ctx=NS(name='NDPNet',job=job)
    def fail_read(): raise ValueError('private fixture message')
    def owner(run):
        try:
            with issuer.session(client.Client.from_parent('fixture',request)) as c:
                run(fail_read)
        finally:
            # The parent must see Q-EOF while the sole admin writer is still alive.
            time.sleep(0.3)
    request='3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494'
    class Peer:
        def __init__(self,i): self.i=i
        def recv(self): return self.i
        def close(self): pass
    channels=[Peer(i+1) for i in range(6)]
    sys.exit(link.worker(ctx,owner,lambda:None,channels=channels))

q=load(r/'support/parent/parent_q.py','30f817daeda60984ad91fada1178a5a9f57423686021654b5a52791aa0d3d91d')
events=[]
def sink(*row):
    events.append(row)
    return True
def receive(fd):
    try:return client.receive(fd)
    except EOFError as exc:
        events.append(('eof',str(exc),len(parent.admin)))
        raise
def account(phase,epoch,pid):
    # Child failed. The original post-wait coverage check must still reject.
    return dict(epoch=epoch,request_sha=q.REQUEST,phase=phase,pid=pid,isolated=True,
        no_label_capability=True,tree_covered=phase!='after',lost=0,at_ns=time.time_ns(),
        account=dict(usage=0,reservations=0,unlisted=0,label_calls=0))
wire=NS(receive=receive,frame=client.frame)
events_stub=NS(Ledger=lambda *_:NS(complete=lambda:None),Recorder=lambda _:NS(birth=lambda _:None))
runtime=NS(__file__=str(base/'w6/rev/runtime_n.py'),s=NS(load=lambda:(None,NS(ROOT=r,engine=lambda:NS(control=ctl)),None,None)))
epoch=time.time_ns()
grant=dict(epoch='fixture',files={},admitted_ns=epoch,valid_until_ns=epoch+60*10**9)
entry=(str(here),sha256(here.read_bytes()).hexdigest())
parent=q.Bound(events_stub,wire,runtime,grant,sink,account,entry)
try:parent.supervise(*entry)
except ValueError as err:
    rejected=str(err)=='Q-hold' and isinstance(err.__context__,EOFError) and str(err.__context__)=='Q-EOF'
else:rejected=False
observed=[v for v in events if v[0] in ('progress','eof','exit','hold','accepted')]
expected=[('progress','read'),('eof','Q-EOF',0),('exit',parent.pid,1),('hold',parent.pid,'read','ValueError',False)]
print('Q-EOF preserved across after rejection observed',rejected,'expected True')
print('ordered read, empty-admin EOF, rc=1, hold(read,ValueError,False), no acceptance observed',observed==expected,'expected True')
assert rejected and observed==expected
