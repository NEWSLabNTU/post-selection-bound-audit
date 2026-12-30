from pathlib import Path
from hashlib import sha256
from contextlib import contextmanager
from types import ModuleType
import ast,difflib,os,io,time,json
D=Path(__file__).resolve().parent
T=D.parents[10]
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def h(b):return sha256(b).hexdigest()
def read(p,pin):
    raw=p.read_bytes()
    eq(p.name,h(raw),pin)
    return raw
def reject(k,why,f):
    try:f()
    except (ValueError,RuntimeError) as e:actual=str(e)
    else:actual='accepted'
    eq(k,actual,why)
def module(p,b):
    m=ModuleType(p.stem)
    m.__file__=str(p)
    exec(compile(b,str(p),'exec'),vars(m))
    return m
z=read(D/'records/zero_q.txt','4d41e9ebc16f1605860934e73798950f1ddaab5ac7fe5431176eaa2a50363792').decode('utf-8-sig').splitlines()
eq('base',z[-1],'RESULT: PASS')
def original(i):
    row,=[x for x in z if x.startswith('C%d | sha | '%i)]
    _,_,rel,pin=row.split(' | ')
    p=T/rel[3:]
    return p,read(p,pin)
pins={
 'PORT_Q2.txt':'7d0d5537a8482cde9302b39c1d2f9d08e1790e042a11a63c1fe107dca74f626f',
 'PLAN_Q2.txt':'d6438ec4b7db7f70a578ce14742e167789f1703ac3b3b74da8133e118b1adb93',
 'issuer_q2.py':'352bd70ac54012129c383c59c02ef4422126de098c50cd16f7119e5af96ddef8',
 'keeper_n.py':'8bd766168178f5148efdc76f057d22480bb7311378e8b0251b480cf5c6f62e5a',
 'assemble.py':'2e4282cff7add8cebe8dde02bbe8e0ffe4bd31c099d0c928a985e942773ad5f1',
 'control_q2.py':'2a2cc2c465fe7665f6ec92e96f8c069835bd7990944785043f30eea0029160ef',
 'owner_q2.py':'ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3'}
raws={n:read(D/n,v) for n,v in pins.items()}
I,B,A,M,U=[module(D/n,b) for n,b in raws.items() if n.endswith('.py')]
K=module(*original(1575))
P=module(*original(1606))
for i,n in [(1227,'issuer_q2.py'),(6363,'keeper_n.py'),(1247,'assemble.py'),(1228,'control_q2.py')]:
    p,b=original(i)
    print(''.join(difflib.unified_diff(b.decode().splitlines(True),raws[n].decode().splitlines(True),p.name,n)))
eq('base-chain',(M.BASE,M.ASM,A.BASE),(pins['issuer_q2.py'],pins['assemble.py'],pins['keeper_n.py']))
eq('old-host',(M.D/'software.py',A.D.parent/'owner_bridge.py'),(original(1214)[0],original(6283)[0]))
eq('software-lock',M.SOFT,h(original(1214)[1]))
eq('bridge-lock',A.BRIDGE,h(original(6283)[1]))
tree=ast.parse(raws['issuer_q2.py'])
eq('fd_open callers',[f.name for f in tree.body if isinstance(f,ast.FunctionDef) and any(isinstance(v,ast.Call) and isinstance(v.func,ast.Name) and v.func.id=='fd_open' for v in ast.walk(f))],['admin'])
def need(x,k):
    if not x:raise ValueError(k)
row,=[a for a in ast.parse(original(4847)[1]).body if getattr(a,'name',None)=='_blocks']
exec(compile(ast.Module(body=[row],type_ignores=[]),'reader_n.py','exec'))
class Trace:
    def __init__(self,err):
        self.err=err
        self.log=[]
    @contextmanager
    def open_readonly(self,r,p):
        self.log.append('open')
        if self.err=='open':raise ValueError('open')
        with io.BufferedReader(io.BytesIO(bytes(2933))) as f:
            self.f=f
            try:yield f
            finally:self.log.append('exit')
        self.log.append('closed')
        if self.err=='close':raise ValueError('close')
def state(err=''):
    tr=Trace(err)
    cap=object.__new__(I.Issued)
    cap.client=tr
    cap.active=True
    cap.final=False
    cap.used=set()
    r='stream/20261006'
    cap.g={'files':{r:{'sha256':'test'}}}
    cap.proofs=cap.g['files']
    c=object.__new__(B.Custody)
    c.cap=cap
    c.active=True
    c.started=set()
    c.closed=set()
    c.saved=c.failed=False
    c.pins={r:'test'}
    c.audit=lambda last=False:tr.log.append('last' if last else 'audit')
    return r,c,tr
def blocks(c,r):
    return _blocks(c.open_member,r,'test',[('k',0,1,None,None)],2933)
r,c,tr=state()
b=blocks(c,r)
eq('create',tr.log,[])
eq('first',len(next(b)[1]),2933)
eq('first trace',tr.log,['audit','open'])
eq('end',next(b,None),None)
eq('closed',(tr.log,tr.f.closed,c.closed),(['audit','open','exit','closed','audit'],True,{r}))
r,c,tr=state()
b=blocks(c,r)
next(b)
reject('body','body',lambda:b.throw(RuntimeError('body')))
eq('body stop',(tr.f.closed,c.failed,c.cap.active),(True,True,False))
r,c,tr=state()
reject('denied','take',lambda:next(blocks(c,'outside')))
eq('no fd',(tr.log,c.cap.active),(['audit'],False))
for err in ('open','close'):
    r,c,tr=state(err)
    reject(err,err,lambda:list(blocks(c,r)))
    eq('stop '+err,(c.failed,c.cap.active),(True,False))
r,c,tr=state()
c.started=c.closed={r}
c.saved=True
c.counts(last=True)
eq('post-retention',tr.log,['last'])
c.saved=False
reject('premature','no-retention',lambda:c.counts(last=True))
tree=ast.parse(raws['keeper_n.py'])
eq('last call',[ast.unparse(v) for v in ast.walk(tree) if isinstance(v,ast.Call) and any(k.arg=='last' and isinstance(k.value,ast.Constant) and k.value.value is True for k in v.keywords)],['c.counts(last=True)'])
s=object.__new__(I.Issued)
s.seq=0
s.epoch='local'
now=time.time_ns()
s.g={'admitted_ns':now,'valid_until_ns':now+10**10}
ob=dict(epoch='local',current=True,includes_children=True,request_sha=I.REQUEST,pid=os.getpid(),sequence=1,at_ns=now,expires_ns=now+10**10)
eq('increment',s.check(ob)['sequence'],1)
reject('stale','observer',lambda:s.check(ob))
marker=b'# inert, no client or authority'
C=M.Bound(marker,h(marker))
reject('pin','client-pin',lambda:M.Bound(marker,'0'*64))
g=dict.fromkeys(I.FIELDS,None)
g.update(files={'r':dict(path='omit',sha256='x')},proofs={'r':dict(extra='omit',epoch='fixture',sha256='x',isolated_no_label=True,embedded={'ref':dict(extra='omit',sha256='y',isolated_no_label=True)})})
eq('no path',b'omit' in M.projection(g),False)
bill=original(1211)[1]
loader=original(710)[1]
names=K.slots(bill)
# Suppress registry access by substituting a literal only in this local module instance.
A.registry=lambda:{'test':'fixture'}
trust=('/synthetic',h(b'fixture'),'local')
exp,pin,caps=U.independent(P,K,C,A,bill=bill,loader=loader,original_sizes={n:1 for n in K.PAIR},trust=trust)
eq('issuer',pin,h(C.render(*trust)))
eq('count',len(exp),5)
eq('original sources',{n:exp[names[n]][0] for n in K.PAIR},K.originals(loader))
eq('caps',len(U.approve(P,K,bill,exp,dict(exp),caps)),5)
caps[names['keeper_n.py']]-=1
reject('one cap','cap',lambda:U.approve(P,K,bill,exp,dict(exp),caps))
print('RESULT: PASS')
