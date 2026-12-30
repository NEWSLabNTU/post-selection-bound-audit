"""Only the incremental close + journal connector. No reader, service, authorization, fit or seal."""
from hashlib import sha256
from pathlib import Path
from types import ModuleType,SimpleNamespace as Obj
from difflib import unified_diff
import sys
D=Path(__file__).resolve().parent
PINS={"6422":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/origin_ready.py","a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c"],"6425":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/projection_ready.py","fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49"],"6426":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/reader_ready.py","504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571"],"6505":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/cg_supervisor_o.py","dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d"],"6529":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/native_s0.py","a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094"],"6530":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/holder_o.py","cac6de2e5ac56bf08930ea42da10a857531d33332e2f53b3ced2825de74888b2"],"6750":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/holder_o.py","a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a"]}
def hashit(x):return sha256(x).hexdigest()
def eq(name,a,b):
    print(name,'observed',repr(a),'expected',repr(b),flush=True)
    if a!=b:raise AssertionError(name)
def get(i):
    loc,pin=PINS[str(i)]
    data=Path(loc).read_bytes()
    eq('C'+str(i),hashit(data),pin)
    return data
def module(i):
    loc=PINS[str(i)][0]
    m=ModuleType(Path(loc).stem)
    m.__file__=loc
    sys.modules[m.__name__]=m
    exec(compile(get(i),loc,'exec'),vars(m))
    return m
def check_pins():
    eq('script',hashit(Path(__file__).read_bytes()),sys.argv[1])
    eq('plan',hashit((D/'PLAN_ACCESS2.tsv').read_bytes()),sys.argv[2])
check_pins()
old=get(6530).decode().splitlines(keepends=True)
new=get(6750).decode().splitlines(keepends=True)
eq('unchanged before audit',old[:199]==new[:199],True)
eq('unchanged binding',old[old.index(next(t for t in old if t.startswith('def bind('))):]==
   new[new.index(next(t for t in new if t.startswith('def bind('))):],True)
with (D/'records'/'audit_source.diff').open('x',encoding='utf8',newline='') as out:
    out.writelines(unified_diff(old,new,'original/holder_o.py','access2/holder_o.py'))
origin=module(6422)
for i in (6425,6426,6529):module(i)
holder=module(6750)
sup=module(6505)
keys=('α-2','窗一','0')
wire='["α-2","窗一","0"]\n'.encode('utf-8')
seed=20261006
pin=hashit(b'fictional-binding')
gen=(1,31,4141,1234567890000000000,1234567890000000001)
scope=dict(seed=seed,binding_sha256=pin,generation=hashit(b'fictional-snapshot'))
eq('UTF8 literal',origin.canon(keys),wire)
eq('supervisor bytes',sup.wire(keys),wire)
eq('typed list bytes',sup.wire(list(keys)),wire)
for label,other in [('none',wire[:-1]),('double',wire+b'\n'),('CRLF',wire[:-1]+b'\r\n')]:
    eq('changing final LF '+label,hashit(other)==sup.digest(wire),False)
class Observation:
    def __init__(self):
        self.events=[]
        self.data=dict(scope=dict(scope),closed=True,h5_checks=1,activations=1,
                       attempts=list(keys),completed=tuple(keys),generation=list(gen))
    def end(self,s):
        self.events.append('end')
        return s==scope
    def journal(self,s):
        self.events.append('journal')
        eq('scope only',s,scope)
        return self.data
def start():
    # Stage a fictional CLOSED port, exercising the real two production methods, no earlier steps.
    p=holder.Port.__new__(holder.Port)
    p.seed,p.binding_sha256=seed,pin
    p.phase='CLOSED'
    p.reader,p.stream=Obj(closed=True,gets=3),Obj(closed=True,starts=1)
    p.hash_verified=True
    p.proved=p.taken=p.audited=False
    p.next_key=3
    p.snap=Obj(keys=keys)
    p.generation=tuple(list(gen))
    p.receipt=dict(scope)
    p.proof=Observation()
    return p
def close(p):
    return p.close_receipt(seed,pin,1,1,3,3)
def take(p):
    return p.audit_source(seed,pin)
count=0
def deny(label,action,reason):
    global count
    try:action()
    except origin.Stop as e:
        eq(label,str(e),reason)
    else:raise AssertionError(label)
    count+=1
p=start()
eq('unconfirmed',p.audited,False)
eq('close',close(p),True)
eq('before journal',p.audited,False)
a=take(p)
b=dict(seed=seed,binding_sha256=pin,activations=1,h5_checks=1,fetches=3,unique=3,closed=True,
       keys_sha256=sup.digest(wire),attempts=3,lookups=3,generation=gen)
eq('eleven',len(a),11)
eq('wire against supervisor',sup.wire(a),sup.wire(b))
eq('top level tuple',type(a['generation']) is tuple,True)
eq('count type',type(a['attempts']) is type(a['lookups']) is int,True)
eq('confirmed',p.audited,True)
deny('consumed',lambda:take(p),'audit once')
eq('success events',p.proof.events,['end','journal'])
p=start()
deny('premature',lambda:take(p),'audit once')
eq('premature state',(p.audited,p.proof.events),(False,[]))
p=start()
p.reader.closed=False
deny('reader open',lambda:close(p),'accounting')
eq('reader state',(p.proved,p.audited,p.proof.events),(False,False,[]))
cases=[
('missing descriptor',lambda d:d.pop('generation'),'journal identity'),
('missing completed',lambda d:d.pop('completed'),'journal identity'),
('extra',lambda d:d.update(extra=False),'journal identity'),
('open witness',lambda d:d.update(closed=False),'journal identity'),
('wrong scope',lambda d:d['scope'].update(generation='e'*64),'journal identity'),
('missing attempt',lambda d:d['attempts'].pop(),'journal key order'),
('missing completion',lambda d:d.update(completed=keys[:-1]),'journal key order'),
('attempt order',lambda d:d['attempts'].reverse(),'journal key order'),
('completion order',lambda d:d.update(completed=keys[::-1]),'journal key order'),
('typed key',lambda d:d['attempts'].__setitem__(-1,0),'journal key order'),
('count instead of sequence',lambda d:d.update(completed=3),'journal key order'),
('wrong descriptor',lambda d:d['generation'].__setitem__(2,4150),'journal descriptor'),
('bool alias',lambda d:d['generation'].__setitem__(0,True),'journal descriptor'),
('snapshot as descriptor',lambda d:d.update(generation=scope['generation']),'journal descriptor'),
('bad descriptor length',lambda d:d['generation'].pop(),'journal descriptor'),
('activation bool',lambda d:d.update(activations=True),'journal passes'),
('second hash',lambda d:d.update(h5_checks=2),'journal passes')]
for label,change,reason in cases:
    p=start()
    eq('close '+label,close(p),True)
    change(p.proof.data)
    deny(label,lambda:take(p),reason)
    eq(label+' state',(p.audited,p.taken),(False,True))
    deny(label+' no retry',lambda:take(p),'audit once')
    eq(label+' events',p.proof.events,['end','journal'])
eq('fault count',len(cases),17)
eq('expected refusals',count,37)
for i in PINS:get(i)
check_pins()
print('PASS incremental holder and wire only. 1 synthetic close, 17 witness defects, 37 planned refusals. No joint supervisor call or data source.')
