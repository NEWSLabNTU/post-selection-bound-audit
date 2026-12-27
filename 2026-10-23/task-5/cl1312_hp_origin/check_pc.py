"""Static source, pure arithmetic and non-operational rejection checks only."""
import ast,hashlib,inspect,io,json,sys,zipfile
from types import SimpleNamespace as NS
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec

root=Path(__file__).resolve().parent
base=root.parent
def check(ok):
    if not ok: raise ValueError('check failed')
def load(p):
    spec=spec_from_file_location(p.stem,p)
    mod=module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
def order(s,*tokens):
    i=-1
    for t in tokens: i=s.index(t,i+1)
def reject(f,*args):
    try: f(*args)
    except (RuntimeError,ValueError): return
    raise ValueError('accepted violation')

op=load(root/'origin_outer.py')
obs=load(root/'observer.py')
rs=load(root/'resources.py')
act=load(base/'cl1311_hp_origin/activation.py')
a=load(base/'cl1308_hp_origin/adapter.py')
for p in root.glob('*.py'):ast.parse(p.read_bytes(),feature_version=(3,10))
check(op.MANIFEST==obs.MANIFEST==op.sha((root/'files.json').read_bytes()))
blob=(root/'code_only.zip').read_bytes()
files=op.check_payload(blob)
with zipfile.ZipFile(base/'cl1307_hp_fd_r2/code_only.zip') as z:
    old={n:z.read(n) for n in z.namelist()}
s='cl1307_hp_heldout/sources.py'
c='cl1307_keyan10/hp/controller.py'
check(set(files)==set(old) and {n for n in old if old[n]!=files[n]}=={s,c,'files.json'})
for k in (s,c): check(files[k]==(root/'changes'/k).read_bytes())
check(op.sha(files['hp07_fd.py'])==op.LINK)
for name,data in files.items():
    if name.endswith('.py'):ast.parse(data,filename=name,feature_version=(3,10))
order(files[s].decode(),'fd = hold(parts[-1]', 'opened = time.time_ns()', 'self.site.first_descriptor(',
      'st = os.fstat(fd)', 'ticket.accept_descriptor(', 'raw = f.read()', 'ticket.verified()')
order(files[c].decode(),'self.proof=combined(', "put(self.fd,'first.fd'", "put(self.fd,'admin.closed'", "put(self.fd,'pending.pc'")
order(files['cl1307_keyan10/hp/dispatch.py'].decode(),'proc.preflight_result()','interface.barrier(',
      'confirm_all_three_historical_checks()', 'confirm_mtr06_released_and_lease_241_gpu0()',
      'authorize_device_once()', 'proc.reconcile_terminal(')
order(files['hp07_fd.py'].decode(),'def supervise(', "record('bound'", "record('lease",
      'endpoint(pid,child,born_at,parent)',"record('claim",'deliver(server,req,','gpu(pid)',"record('gpu")
order(inspect.getsource(act.origin_once),'o.stage(', 'o.invoke(', 'obs = observe()', 'adapter.project(')
check(len(set(obs.OUTER))==15 and len(set(obs.INNER))==8)
check(not set(obs.INNER)&{'closed.json','intent','stop'} and len(obs.SEEDS)==3)
reject(obs.observation,op,None,None,{}, {})
reject(obs.decode,op,b'[1]  \n')
# A minimal non-operational two-member order exercise with no actual grant, plan,
# admission, signed receipt, PC entry, administrative file or guest.
class Toy:
    GRANT='unit-only'
    wire=staticmethod(op.wire)
    sha=staticmethod(op.sha)
group=[dict(item='toy',phase='test',members='2',historical_bindings='unit-only')]
def chain(ops):
    prev=Toy.GRANT
    buf=io.BytesIO()
    for t,(kind,item,idx,n) in enumerate(ops,1):
        line=Toy.wire([t,17,kind,item,idx,n,prev])
        buf.write(line)
        prev=Toy.sha(line)
    return buf.getvalue(),prev
ops=[('START','-',0,0),('CONSUME','toy',0,1),('OK','toy',0,1),
     ('CONSUME','toy',1,2),('OK','toy',1,2),('CLOSED','-',0,2)]
def validate(seq):
    data,d=chain(seq)
    tickets={}
    a.counter(Toy,group,obs.transitions(op,data),17,0,10,d,tickets)
    t=tickets['toy']
    check((t.attempts,t.verified,t.closed)==(1,2,2))
validate(ops)
reject(validate,ops[:2]+[('STOP','-',0,1)]+ops[3:])
reject(validate,ops[:3]+[ops[1]]+ops[4:])
reject(validate,ops+[ops[-1]])
# Anonymous RAM-only exercise of the decoder at full event cardinality.
# No authority, activation, custody flags, files or path-bearing inputs.
def test_projection():
    unit=NS(RUN='toy',GRANT='unit-only',wire=op.wire,sha=op.sha,decode=op.decode)
    admin={k:op.wire([]) for k in obs.OUTER}
    admin['start']=op.wire(['toy',op.MANIFEST,'x',obs.os.getpid(),1])
    admin['bound']=op.wire(['toy','x',2,[14,4]])
    out={'pending.pc':op.wire(['toy','unit-only','history','closed','PENDING_PC',9])}
    admin['exit']=op.wire(['toy',14,23,0,op.sha(out['pending.pc']),10])
    out['cpu.closed']=op.wire(['history'])
    kids={k:dict(process={},exit=0,raw_wait=0,weight='toy') for k in obs.SEEDS}
    out['admin.closed']=op.wire(['toy','unit-only',4,'history','closed',kids])
    def encoded(item,n):
        yield ('START','-',0,0)
        for i in range(n):
            yield ('CONSUME',item,i,i+1)
            yield ('OK',item,i,i+1)
        yield ('CLOSED','-',0,n)
    out['H.events']=chain(encoded('attributes',24104))[0]
    for s in obs.SEEDS: out[s+'.events']=chain(encoded('test',1))[0]
    out['first.fd']=op.wire(['toy','unit-only',4,4,'wrong'])
    reject(obs.observation,unit,NS(executor='test'),'x',admin,out)
    first=io.BytesIO(out['H.events'])
    next(first)
    out['first.fd']=op.wire(['toy','unit-only',4,4,op.sha(next(first))])
    view=obs.observation(unit,NS(executor='test'),'x',admin,out)
    check(not hasattr(view,'authenticated') and view.first_open==4 and len(view.counters)==4)
    # Invented item order must never pass the real plan check.
    reject(a.counter,unit,group,view.counters['H'],17,0,50000,'history',{})
test_projection()
print('PASS: anonymous decode shape, wrong first descriptor chain and wrong item order.')
check({x[0] for x in rs.TERMS}==op.PLANNED and len(rs.TERMS)==10)
print('PASS: 49 unchanged guest files, two changes, 51 total + manifest. Original FD code unchanged.')
print('PASS: source ordering, toy chain, STOP, duplicate, trailing event and absent receipt rejections.')
# Unit bytes for the pure capacity boundary only. Never an admission input.
one=lambda keys:dict.fromkeys(keys,1)
planned=one(op.PLANNED)
gpu=one(op.BUDGET['gpu'])
cpu={s:one(rs.CPU_DETAIL) for s in rs.SEEDS}
allow=dict.fromkeys(rs.SEEDS,5)
limits=dict(ram={'available':rs.BASE+23},gpu={'available':6},disk={'effective':2**31},
            process={s:{'residual':5} for s in rs.SEEDS})
def calc(x):return rs.compute(op,act,planned,cpu,allow,gpu,x)
check(calc(limits)[2]['memory_spare']==0)
for axis,lower in [('ram',rs.BASE+22),('gpu',5),('disk',2**31-1)]:
    reject(calc,{**limits,axis:{**limits[axis],'second_limit':lower}})
reject(calc,{**limits,'disk':{'quota':None}})
for k in op.PLANNED:reject(rs.compute,op,act,{n:v for n,v in planned.items() if n!=k},cpu,allow,gpu,limits)
for s in rs.SEEDS:reject(rs.compute,op,act,planned,{n:v for n,v in cpu.items() if n!=s},allow,gpu,limits)
print('PASS: all 10 omitted components and each omitted CPU rejected, byte boundaries, unknown cap rejected.')
print('Reference only. Not an upper bound or measured admission.')
for key,n,unit,missing in rs.TERMS:
    print(key,n if n is not None else 'UNMEASURED',unit,'|',missing,sep='\t')
print('Uncompressed placement bytes before admission and filesystem rounding',sum(map(len,files.values())))
print('Three H tasks blocked together, packed H outputs already inside final paths',3*rs.W*rs.FRAME)
print('Deliberately loose gather scenario using all actions as a single-window ceiling',rs.overlap(rs.N))
print('Earlier #9606 available minus base',115212005376-rs.BASE)
print('Before remaining unknowns, subtracting that numeric scenario',115212005376-rs.BASE-rs.overlap(rs.N)['three_numeric_scenario'])
print('No host observation, content, path traversal, live accounting, admission or launch.')
