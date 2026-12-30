"""PC delta test using invented keys. No active study, installed launcher, real data or live admission."""
import sys,hashlib,ast,json,re
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS
from copy import deepcopy
D=Path(__file__).resolve().parent
if sha256((D/'build_30a.py').read_bytes()).hexdigest()!='2580408a9442ca907ac6adaaa1f481f8c0000eee1b3a0bc590c3fe03f2c11976':raise ValueError('program')
sys.path.insert(0,str(D))
from build_30a import P,src,s,read,sha,eq
read(Path(__file__),sys.argv[1])
files=json.loads(read(D/'records/control.json','3ab356a269ae67ed9ee96981c7f42abf1a9d7f83744bb2c00cc1127080e8d93a'))['files']
def new(k):return read(P/files[k][0],files[k][1])
def funcs(blob,names,**extra):
    mod=ast.parse(blob)
    keep=[n for n in ast.walk(mod) if isinstance(n,ast.FunctionDef) and n.name in names]
    if len(keep)!=len(names):raise ValueError('function scope')
    env=dict(hashlib=hashlib,json=json,sha=sha,sha256=sha256,SimpleNamespace=NS,**extra)
    exec(compile(ast.Module(body=keep,type_ignores=[]),'<verified-method>','exec'),env)
    return NS(**{n:env[n] for n in names})
def need(b,k='generator'):
    if not b:raise ValueError(k)
def pin(v):return type(v) is str and len(v)==64
def pinned(v):need(pin(v))
def fields(blob,line):
    node,=[n for n in ast.walk(ast.parse(blob)) if isinstance(n,ast.Assign) and n.lineno==line]
    return node
def same(blob,name):return ast.dump(next(n for n in ast.walk(ast.parse(blob)) if isinstance(n,ast.FunctionDef) and n.name==name))
def refuse(tag,expect,fn):
    try:fn()
    except ValueError as e:out=e.args[0] if e.args==(expect,) else 'other'
    else:out='accepted'
    eq(tag,out,expect)
reader=src('orig_bridge/reader.py')
generator=funcs(reader,['ident']).ident
base=funcs(src('anchor_n.py'),['ident','strict','pairs','require'])
gen=funcs(src('orig_bridge/downstream.py'),['independent_unlabelled_match','accept_b4_once'],need=need,ident=generator,pinned=pinned)
record=funcs(src('orig_bridge/controller.py'),['record'],ident=generator,need=need).record
body_code=src('rAB_inputs22.py')
ref=sha(reader)
t1=sha(src('bReader'))
kit=json.loads(src('KIT24.json'))
ab={b:a for a,b in (line.split('  ') for line in src('rAB.sha256').decode().splitlines())}
eq('historical source, not T1',ab['bridge/reader.py']==ref==kit['code/bridge/reader.py']!=t1,True)
eq('producer algorithm stable',same(reader,'prepare_b4')==same(src('bReader'),'prepare_b4'),True)
eq('selected by plan',b"independent_code=layout['files'][layout['root']+'/bridge/reader.py']" in body_code,True)
eq('body, not enclosing receipt',b"return self.record('rebound',s,row)" in src('orig_bridge/downstream.py') and
   b'h = ident(body)' in src('orig_bridge/controller.py'),True)
eq('same constraints',src('project_joint.py')==read(Path.cwd()/s['project_joint.py'][0],s['project_joint.py'][1])
   and same(new('batch_n.py'),'derive')==same(src('batch_n.py'),'derive'),True)
eq('retained T1 pin',t1.encode() in src('anchor_n.py') and ref.encode() not in src('anchor_n.py'),True)
eq('unique old cause',[(n.value,n.lineno) for n in ast.walk(ast.parse(src('batch_n.py'))) if type(n)==ast.Constant
    and n.value in ('independent-B4','order-sha','B4-order-folds','view-order-anchor')],[('independent-B4',72)])
ids=['case:alpha','case:é','case:2']
mapping=dict(zip(ids,[15,3,21],strict=True))
seedkeys=('20261006','20261007','20261008')
const=NS(SEEDS=seedkeys,SHARED={},FIXED={},TAG='test',WEIGHTS={},B1_ATTEMPT={},INDEX='test',ACT='test',
         CLOSE_IDENT='test',N=len(ids),ROWB=1,NWIN=len(ids),T1_SOFTWARE={'bridge/reader.py':t1})
former=funcs(src('read_joint.py'),['contract'],a=const).contract()
current=funcs(new('read_joint.py'),['contract'],a=const).contract()
eq('producer identity selected',current.REFERENCE==ref and former.REFERENCE==t1,True)
eq('contract changed properties',[k for k in vars(former) if getattr(former,k)!=getattr(current,k)],['REFERENCE'])
for a in (former,current):a.LIVE=0
# Extract the original software functions. The byte streams here are invented.
pr=funcs(src('orig_primitives.py'),['fold','encode'])
k31=funcs(src('A9'),['fold'])
ordered=[dict(id=w,index_number=mapping[w],lexical=sorted(ids,key=str.encode).index(w),fold=k31.fold(w))
         for w in sorted(ids,key=mapping.get)]
for row in ordered:
    key=row['id']
    need(type(row['fold']) is int and row['fold']==pr.fold(key)==
         int.from_bytes(sha256(('womd-fold-v1|'+key).encode('utf8')).digest(),'big')%5)
eq('registration ordering and non-positional rank',[v['lexical'] for v in ordered],[2,1,0])
eq('fold type and producer formula','womd-fold-v1|' in src('A8').decode() and
   b"order==basis['order_sha'] and folds==basis['folds']" in reader,True)
scope=dict(ordered=ordered,ident=generator)
exec(compile(ast.Module(body=[fields(reader,i) for i in (135,136)],type_ignores=[]),'<generator>','exec'),scope)
order,folds=scope['order'],scope['folds']
eq('exact JSON coding',generator(ordered)==base.ident(ordered)==sha(pr.encode(ordered)),True)
closed=dict(intakes={},ledgers={})
saved={}
def record_private(plan,action,s,h,body):
    need(action=='rebound' and str(s) not in saved and h==generator(body))
    saved[str(s)]=dict(body)
    return True
obj=NS(checked={},pin='synthetic',order=[],grants={},basis=dict(order_sha=order,folds=folds),
     reg=NS(append_private_once=record_private),p=dict(independent_code=ref,intakes=closed['intakes']))
obj.record=lambda *args:record(obj,*args)
for key in seedkeys:
    z=int(key);g=dict(synthetic=key)
    closed['intakes'][key]=generator(g)
    obj.order.append(z);obj.grants[key]=g
    h=generator(['invented',key])
    need(gen.independent_unlabelled_match(obj,z,g,h,order,folds))
    rb=gen.accept_b4_once(obj,z,g,h,order,folds)
    closed['ledgers'][key]=dict(S0_F0_sha=h,readback_sha=rb)
    eq('body fields '+key,set(saved[key])=={'seed','intake','S0_F0_sha','order','folds','reference'}
      and type(saved[key]['seed']) is int and saved[key]['reference']==ref,True)
def roster(plan,small):
    need(plan['order_sha']==order and plan['folds']==folds and plan['axis']==tuple(x['id'] for x in ordered))
    return {w:dict(outside=[],actions=1) for w in ids},plan['axis'],plan['anchors']
m=NS(series=lambda x,n:len(x)==n,world=NS(link=NS(View=lambda *args:args)),roster=roster)
core=funcs(src('project_joint.py'),['lines','compact','shared_axis'],ident=base.ident,strict=base.strict,check=need,m=m)
core.m=m
r=NS(a=base,core=core)
batch=new('batch_n.py')
schema=ast.literal_eval(fields(batch,17).value)
fn=funcs(batch,['derive'],SCHEMA=schema,need=need,COLUMNS=('invented',)).derive
def item(kind,w,**kw):
    u={k:0 for k in schema[kind].split()}
    u.update(window_id=w,scenario_id=w,**kw)
    return u
native=[item('native',w,sdc_id=i,anchor=20,pose=[i,0,1]) for i,w in enumerate(ids)]
cache=[item('cache',w,status='cached',superset_index=mapping[w]) for w in reversed(ids)]
features=[{'id':w,'fold':pr.fold(w)} for w in ids]
def stream(rows):return b''.join(pr.encode(z)+b'\n' for z in rows)
def check1(a,c):return fn(r,a,c,stream(native),stream(cache))
def check2(a,c):return core.shared_axis(dict(native=native,cache=cache,features=features),c,a)
events=[]
def audit(event,args):
    if event in ('open','os.listdir','os.scandir','subprocess.Popen','os.system') or event.startswith('socket.'):
        events.append(event)
        raise RuntimeError('I/O')
sys.addaudithook(audit)
one=check1(current,closed)
two=check2(current,closed)
eq('same invented axis and anchors',one[3:]==two[1:],True)
for target,call,reason in [('first',check1,'independent-B4'),('projection',check2,'B4-order-folds')]:
    refuse(target+' old selector',reason,lambda:call(former,closed))
    for key in seedkeys:
        for field in ('seed','intake','S0_F0_sha','order','folds','reference'):
            copy=deepcopy(closed)
            row=saved[key].copy()
            row[field]=key if field=='seed' else t1 if field=='reference' else generator(['swapped',field])
            copy['ledgers'][key]['readback_sha']=generator(row)
            refuse(target+' '+key+' '+field,reason,lambda:call(current,copy))
eq('external access during focused checks',events,[])
print('DELTA ACCEPTED ON INVENTED ROWS. NO CLAIM OF FULL LIVE ACCEPTANCE.')
