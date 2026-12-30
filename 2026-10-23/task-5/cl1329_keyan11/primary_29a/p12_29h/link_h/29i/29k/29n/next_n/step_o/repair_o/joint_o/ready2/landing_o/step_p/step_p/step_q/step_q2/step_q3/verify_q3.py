from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[17]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "4708": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/events_p.py",
  "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
 ],
 "5114": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/deploy_q2.py",
  "f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b"
 ],
 "5144": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/worker_q3.py",
  "dfcfdeefa75a2b8857c946cc8e95b09bfb4b12cfe7c4d18b20251034eeba0562"
 ],
 "5145": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/service_q3.py",
  "01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d"
 ],
 "5146": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/CALL_Q3.txt",
  "7e687af5fea688d03a67d8744b424336a56956ec39d94eb1801a052f977e6b03"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,inspect,json,os,sys,threading,time
from collections import Counter
from types import ModuleType
def load(i):
    raw(i)
    p=T/ref[str(i)][0]
    module=ModuleType(p.stem)
    module.__file__=str(p)
    sys.modules[p.stem]=module
    exec(compile(p.read_bytes(),str(p),'exec'),module.__dict__)
    return module

def reject(why,cls,fn):
    try:
        fn()
    except cls:
        ck(why,cls.__name__,cls.__name__)
    else:
        ck(why,'accepted',cls.__name__)

E=load(4708)
S=load(5145)
Z=load(5114)
buf,W=S.companion('worker_q3.py',S.GUARD)
ck('guard pin',S.digest(buf),ref['5144'][1])
ck('loader pin',S.DEPLOY,ref['5114'][1])
note=raw(5146)
for i in (5144,5145,5114):
    path,h=ref[str(i)]
    ck('call pin '+str(i),note.count(Path(path).name+' '+h),1)

print('Q31 entry and reviewer')
trust=('/offline/fiction/view','a'*64,'artificial')
source={'entry_n.py':b'import sys\npass\n','issuer_n.py':b'pass\n','keeper_n.py':b'pass\n'}
class Shapes:
    def build(self,b,h):
        return dict(source)
    def assemble_private(self,approved,*t):
        return dict(source)
A,C=S.augment(Shapes(),Shapes(),trust)
v=A.build(b'pass\n','fixture')
ck('two build paths',v==C.assemble_private('fixture',*trust),True)
ck('prefix only',v==dict(source,**{'entry_n.py':S.prefix(buf,trust)+source['entry_n.py']}),True)
ck('three distinct leaves',len(set(S.locations(trust))),3)
reject('other epoch',ValueError,lambda:C.assemble_private('fixture',trust[0],trust[1],'other'))
reject('unapproved guard',ValueError,lambda:S.prefix(buf+b' ',trust))
reject('duplicate prefix',ValueError,lambda:S.prepend(v,S.prefix(buf,trust)))

print('Q32 actual in-process journal')
logfile=R/'offline_q3.journal'
tx=S.Journal(str(logfile))
tx.put('start','artificial')
tx.check()
ck('exclusive bytes',os.fstat(tx.fd).st_size,tx.total)
reject('occupied leaf',FileExistsError,lambda:S.Journal(str(logfile)))
p=R/'piece_q3.dat'
with p.open('xb') as fp:
    fp.write(b'LOCAL-ONLY')
def mechanical():
    # Only the component under test. Never call the real launcher or issue a grant.
    b=S.Gate.__new__(S.Gate)
    b.tx=tx
    b.lock=threading.RLock()
    b.guard=W
    b.roles={str(p):'native'}
    b.software=set()
    b.admin=set()
    b.dirs=set()
    b.libs=()
    b.paths=()
    b.out=set()
    b.tally=Counter()
    b.traces=Counter()
    b.active={}
    b.opened=set()
    b.pending=None
    b.proc=(os.getpid(),time.time_ns())
    b.errors=[]
    b.event_no=b.serial=0
    b.ready=b.ended=b.popen=b.probe=b.exited=False
    b.phase=None
    b.pid=None
    return b

b=mechanical()
ck('retained birth',b.append('physical',E.Event(1,'birth',b.proc)),True)
ck('logical request',b.append('request','open','native'),True)
selected=[]
def local_hook(name,args):
    if name=='open' and args[0]==str(p):
        selected.append(args[0])
        b.audit(name,args)
sys.addaudithook(local_hook)
fd=os.open(str(p),os.O_RDONLY)
try:
    st=os.fstat(fd)
    file_id=(st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns)
    ck('actual open',b.append('physical',E.Event(2,'open',b.proc,role='native',handle=fd,
            file_id=file_id,readonly=True)),True)
    ck('read identity',file_id[2],len(b'LOCAL-ONLY'))
finally:
    os.close(fd)
ck('actual close',b.append('physical',E.Event(3,'close',b.proc,role='native',handle=fd)),True)
ck('actual hook',selected,[str(p)])
ck('closed',b.active,{})
reject('same role from child',PermissionError,
       lambda:b.record('child',*b.decide('child','open',str(p),os.O_RDONLY)))
reject('serial gap',ValueError,lambda:b.append('physical',E.Event(5,'exit',b.proc)))

print('Q33 enforcement, independent totals')
a=mechanical()
a.pending='native'
ck('allow named request',a.decide('parent','open',str(p),os.O_RDONLY),('role',True))
ck('same without request',a.decide('parent','open',str(p),os.O_RDONLY),('role',False))
ck('software read',S.readable(str(p),os.O_RDONLY,{str(p)},set(),(),set()),'pinned')
ck('software write',S.readable(str(p),os.O_WRONLY,{str(p)},set(),(),set()),None)
cp=S.count(a.tally)
ck('fresh local decision total',cp,dict(unlisted=0,label_calls=0,reservations=0,usage=0))
for q,k in [('p12.truth','label_calls'),('p12.reserve','reservations'),
            ('p12.usage','usage'),('os.fork','forbidden'),('socket.connect','forbidden')]:
    msg=W.event(q,())
    decision=a.decide('child',*msg)
    ck('refuse '+q,decision,(k,False))
    reject('no grant '+q,PermissionError,lambda:a.record('child',*decision))
ck('retained attempts',S.count(a.tally),dict(unlisted=5,label_calls=1,reservations=1,usage=0))
d=a.tally.copy()
d['child','usage',True]=7
ck('nonzero accounting arithmetic only',S.count(d)['usage'],7)
ck('no truth fallback',S.count(a.tally)['usage'],0)

print('Q34 actual local pipe frames and barrier loss')
a=mechanical()
a.pid=os.getpid()
a.proc=(os.getppid(),a.proc[1])
r,w=os.pipe()
rr,ww=os.pipe()
try:
    a.audit_fds=r,ww
    def deliver(seq,action,expected):
        msg=S.line([seq,os.getpid(),action,os.getppid(),0])
        ck('whole frame',os.write(w,msg),len(msg))
        a.one()
        ck('ack',os.read(rr,64),expected)
    deliver(1,'ready',b'1+')
    reject('same frame wrong pid',ValueError,lambda:a.receive(S.line([2,a.pid+1,'end',a.proc[0],0])))
    deliver(2,'end',b'2+')
    reject('after end',ValueError,lambda:a.receive(S.line([3,a.pid,'end',a.proc[0],0])))
    a.epoch='artificial'
    a.req='artificial'
    a.proc=(os.getpid(),a.proc[1])
    a.eligible=frozenset(E.ROLES)
    a.exited=True
    # No live probe and no real spawn. Even an acknowledged handshake cannot certify.
    row=a.account('after',a.epoch,a.pid)
    ck('no launch evidence',row['tree_covered'],False)
    reject('wrong epoch',ValueError,lambda:a.account('after','changed',a.pid))
finally:
    for f in (w,rr,r,ww):
        os.close(f)
tx.check()
tx.close()
records=logfile.read_bytes().splitlines(keepends=True)
prev=S.digest(b'')
for n,x in enumerate(records,1):
    fields=json.loads(x)
    ck('chain '+str(n),fields[:2],[n,prev])
    prev=S.digest(x)
ck('full chain end',prev,tx.chain)
ck('full records',len(records),tx.n)
ck('observed retained roles',[json.loads(x)[4]['kind'] for x in records if json.loads(x)[3]=='physical'],
    ['birth','open','close','exit'])

print('Q35 holder interface only')
sig=inspect.signature(S.start)
keys=list(inspect.signature(Z.start).parameters)
ck('original keys',list(sig.parameters),keys[:-2])
ck('bound locally',keys[-2:],['append','account'])
call='\n'.join(note[next(i for i,l in enumerate(note) if 'result = S.start(' in l):]).split('Do not invoke')[0]
node=ast.parse(call.strip()).body[0].value
ck('documented kwargs',[i.arg for i in node.keywords],keys[:-2])
args={k:None for k in keys[:-2]}
ck('bind only',len(sig.bind(**args).arguments),16)
reject('injected account',TypeError,lambda:sig.bind(**args,account=None))
tree=ast.parse((D/'service_q3.py').read_bytes())
calls=[ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call)]
ck('sole outer call',calls.count('Z.start'),1)
ck('no launch or child wait in service',[c for c in calls if c.endswith(('.Popen','.wait','.waitpid'))],[])
for i in (5144,5145,5146):
    raw(i)
print('RESULT: PASS')
