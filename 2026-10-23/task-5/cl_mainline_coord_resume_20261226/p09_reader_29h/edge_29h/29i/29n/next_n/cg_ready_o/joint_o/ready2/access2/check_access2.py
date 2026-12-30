"""Only the closed-cursor boundary. No real acquisition, store, launch, fitting or seal."""
from pathlib import Path
import sys
from types import SimpleNamespace
from hashlib import sha256

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[9]
WF = BASE/'cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o'
NEW = WF/'joint_o/access2'
sys.path[:0] = list(map(str,(NEW,WF/'joint_o',WF,HERE.parents[1],HERE.parents[2])))
import holder_o as h
import joint_o as j
import origin_ready as o
from native_s0 import Snapshot
from reader_ready import DevelopmentCursor

s = j.sup
A,B,C = s.SEEDS


def check(title,obs,want):
    print(title,'observed',obs,'expected',want,flush=True)
    if obs!=want:
        raise AssertionError(title)


def tag(name):
    return sha256(name.encode()).hexdigest()


check('C6654 path',Path(h.__file__).resolve()==NEW/'holder_o.py',True)
check('C6654 pin',sha256(Path(h.__file__).read_bytes()).hexdigest()==
      'a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a',True)
keys = ('000000000000:甲','000000000001:乙')
hand = ((HERE/'HAND_CASE.txt').read_text('utf8').splitlines()[1]+'\n').encode('utf8')
check('two codecs',o.canon(list(keys))==s.wire(keys)==hand,True)
check('newline matters',s.digest(hand)!=s.digest(hand[:-1]),True)


class Witness:
    def __init__(self,case,pin):
        self.calls = 0
        self.case = case
        self.scope = dict(seed=20261006,binding_sha256=pin,generation=tag('snapshot'))
        self.log = dict(scope=self.scope,activations=1,h5_checks=1,closed=True,
            attempts=['000000000000:甲','000000000001:乙'],
            completed=['000000000000:甲','000000000001:乙'],generation=[7,11,29,31,37])
        if case=='missing':
            self.log.pop('generation')
        if case=='order':
            self.log['completed'].reverse()
        if case=='descriptor':
            self.log['generation'][4]=38
        if case=='closed':
            self.log['closed']=False
        if case=='scope':
            self.scope['generation']=tag('unrelated')
    def end(self,scope):
        return self.case!='end'
    def journal(self,scope):
        self.calls+=1
        return self.log


def make_root(case,name):
    p = HERE/'records'/case/name
    p.mkdir(parents=True)
    st = p.lstat()
    return s.Root(str(p),st.st_dev,st.st_ino)


def example(case,want):
    b = s.wire(dict(seed=A,arm=o.ARM,profile='PC_SYNTHETIC',windows=2,
        common=dict(roster=tag('list'),columns=tag('col'),runtime=tag('pc')),
        system=dict(projection=tag('proj'),authorization=tag('example'),reservation=tag('case'))))
    pin = s.digest(b)
    t = s.Ticket(A,'invented',pin)
    p = s.Plan('pc','PC_SYNTHETIC',tag('pc'),(t,),make_root(case,'admin'),make_root(case,'private'))
    src = dict(fiction=True)
    snap = Snapshot(A,o.basis(A,src),tag('snapshot'),{},keys,{},
                    dict(roster=tag('list'),columns=tag('col'),projection=tag('proj')))
    proof = Witness(case,pin)
    port = h.Port(snapshot=snap,src=src,expected_sha256=pin,binding_bytes=b,
                  authority=None,dev=None,proof=proof)
    wrap = j._Port(p,t,port,lambda a,x,z:(a,x,z)==(A,pin,'audit'),port.audit_source)
    c = DevelopmentCursor(A,pin,keys,{},wrap,None)
    wrap.cursor = c
    # Only prior observations and site state are hand-set. Neither audit function is replaced.
    c.closed = True
    c.stream = port.stream = SimpleNamespace(closed=True,starts=1)
    port.reader = c.reader = SimpleNamespace(closed=True,gets=2)
    c.opens=c.hashes=1
    c.attempts=c.lookups=port.next_key=2
    port.phase='CLOSED'
    port.hash_verified=True
    port.generation=(7,11,29,31,37)
    c.generation=(7,11,29,31,38 if case=='cursor' else 37)
    if case=='spent':
        port.taken=True
    observed=[]
    def watch(frame,event,obj):
        if frame.f_code is h.Port.audit_source.__code__ and event=='return' and type(obj) is dict:
            observed.append(obj)
    check(case+' identity',wrap.independent.__self__ is wrap.holder is port and
          c.port is wrap and wrap.cursor is c and c.reader is port.reader,True)
    status='ok'
    sys.setprofile(watch)
    try:
        wrap.close_receipt(A,pin,c.opens,c.hashes,c.attempts,c.lookups)
        if case=='repeat':
            port.audit_source(A,pin)
    except (s.Hold,o.Stop) as e:
        status=str(e)
    finally:
        sys.setprofile(None)
    check(case+' stage',status,want)
    check(case+' journal calls',proof.calls,0 if case in ('end','spent') else 1)
    issued=case in ('ok','repeat','cursor')
    written=case in ('ok','repeat')
    check(case+' audited',(port.audited,len(observed)),(issued,int(issued)))
    eight=dict(seed=A,binding_sha256=pin,activations=1,h5_checks=1,fetches=2,unique=2,
               closed=True,keys_sha256=sha256(hand).hexdigest())
    if issued:
        check(case+' full eleven',observed[0]==dict(eight,attempts=2,lookups=2,
              generation=(7,11,29,31,37)) and len(observed[0])==11,True)
    markers=sorted(x.name for x in p.admin.checked().iterdir())
    check(case+' only access',markers,[str(A)+'.access'] if written else [])
    if written:
        check(case+' durable eight',s._record(p,A,'access')==wrap.audit==eight and len(wrap.audit)==8,True)
    check(case+' no acceptance or next slot',any(x in markers for x in
          [str(A)+'.closed',str(B)+'.slot',str(C)+'.slot']),False)


for name,reason in dict(ok='ok',missing='journal identity',order='journal key order',
        descriptor='journal descriptor',cursor='independent access',scope='journal identity',
        end='journal close',closed='journal identity',spent='audit once',repeat='audit once').items():
    example(name,reason)
print('RESULT: PASS')
