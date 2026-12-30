"""New boundary tests only. No real release. Use local synthetic fixtures."""
import ast,sys,json,os,time
from pathlib import Path
from contextlib import contextmanager
from types import SimpleNamespace as NS
from hashlib import sha256
D=Path(__file__).resolve().parent
F=D/'records'/'artificial'
F.mkdir()
def sha(b):return sha256(b).hexdigest()
def js(v):return json.dumps(v,separators=(',',':')).encode()
def mod(path,pin):
    raw=path.read_bytes()
    if sha(raw)!=pin:raise ValueError('source')
    env={'__file__':str(path),'__name__':path.stem}
    exec(compile(raw,str(path),'exec'),env)
    return NS(**env)
def eq(key,a,b):
    print(key,'observed',a,'expected',b,flush=True)
    if a!=b:raise AssertionError(key)
def refuse(key,fn,why):
    try:fn()
    except (ValueError,FileExistsError) as e:eq(key,'exists' if isinstance(e,FileExistsError) else str(e),why)
    else:eq(key,'accepted',why)
def save(name,raw):
    q=F/name
    with q.open('xb') as f:f.write(raw)
    return str(q)
soft=mod(D/'software.py','cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82')
ctl=mod(D/'control.py','ba79cda570e753407b66a2b352103355eb7e8ca3a9953aa4a2bb3a39125c25f2')
bill=(D/'SOFTWARE.tsv').read_bytes()
blob=(D/'software.zip').read_bytes()
pin='5c7f00be25149fde47ace85ac0267ed803e605296e7f3a5bc6718f1684d8e36f'
eq('archive',len(soft.verify(blob,bill,pin)),55)
refuse('archive byte',lambda:soft.verify(blob[:-1]+bytes([blob[-1]^1]),bill,pin),'archive')
refuse('unsafe',lambda:soft.valid('t5/../bad.py'),'path')
root=F/'tree'
soft.write_new(root,{'t5/lib/test.py':b'# ok'})
eq('exclusive readback',(root/'t5/lib/test.py').read_bytes(),b'# ok')
refuse('occupied',lambda:soft.write_new(root,{}),'exists')
meta=dict(n=3,host='fake',start='a',end='b',request_sha256=sha(b'q\n'),
          stdout_sha256=sha(b'ok'),stderr_sha256=sha(b''),rc=0)
parts={'meta.json':js(meta),'index.jsonl':js(meta)+b'\n','request.txt':b'q\r\n','stdout.txt':b'ok','stderr.txt':b''}
expected=dict(host='fake',request=b'q\n',rc=0)
idx=dict(cell='NDPNet',purpose='synthetic',attempt='trial',domain='test',sequence=3)
eq('all audit',ctl.reconcile(parts,expected,idx,dict(idx)),True)
for k in parts:
    refuse('missing '+k,lambda:ctl.reconcile({x:y for x,y in parts.items() if x!=k},expected,idx,idx),'streams')
refuse('domain',lambda:ctl.reconcile(parts,expected,idx,dict(idx,domain='wrong')),'index')
# Use only the artificial Cap constructor of the previous test. No earlier tests.
p=mod(D.parents[3]/'29n2/pair_n2.py','5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0')
bridge=mod(D.parents[1]/'owner_bridge.py','737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a')
base=vars(mod(D.parent/'keeper_n.py','a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626'))
raw=ctl.checked(D.parent/'check_e.py','7ff0a9cc53672ecb2abc302745efe9feae26d156893fb69bc420623a08fb830b')
node,=[n for n in ast.parse(raw).body if isinstance(n,ast.ClassDef) and n.name=='Cap']
exec(compile(ast.Module(body=[node],type_ignores=[]),'synthetic','exec'))
c=Cap()
iss=mod(D/'issuer_candidate.py',ctl.BASE)
t=time.time_ns()
sec=10**9
g=dict(request_sha=iss.REQUEST,epoch=c.epoch,purpose='P12-NDPNet-F0-29',proofs=c.proofs,files={},
       admitted_ns=t,valid_from_ns=t-100*sec,valid_until_ns=t+90000*sec,
       confirmed_row=['NDPNet',86400,34359738368,t-300*sec,t-10*sec],
       reference=save('ref',c.reference_bytes),reference_sha=sha(c.reference_bytes),
       landing=save('landing',c.landing_bytes),landing_sha=sha(c.landing_bytes),observer=str(F/'observer'))
for j,(role,data) in enumerate(c.data.items()):
    path=save('art'+str(j),data)
    s=os.stat(path)
    g['files'][role]=dict(path=path,id=[s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns],sha256=sha(data))
def check(x):iss.authorize(x,iss.REQUEST,c.epoch,t)
refuse('late admission',lambda:check(g),'time')
g['confirmed_row'][-1]=t+10*sec
check(g)
eq('earlier admission still valid after intake expiry',iss.authorize(g,iss.REQUEST,c.epoch,t+11*sec),None)
refuse('wrong attempt',lambda:check(dict(g,epoch='other')),'scope')
refuse('wrong purpose',lambda:check(dict(g,purpose='other')),'scope')
refuse('short grant',lambda:check(dict(g,valid_until_ns=t+86399*sec)),'time')
refuse('missing proof',lambda:check(dict(g,proofs={})), 'roles')
files=dict(g['files'])
files['native']=dict(files['native'],sha256='wrong')
refuse('member lock',lambda:check(dict(g,files=files)),'member')
grant=save('fake-control',js(g))
issuer=ctl.render('/synthetic',sha(js(g)),c.epoch)
assembled=ctl.assemble_private(sha(issuer),'/synthetic',sha(js(g)),c.epoch)
eq('generated entry',bridge.entry(sha(assembled['keeper_n.py']))==assembled['entry_n.py'],True)
_,private=soft.split(bill)
pair={'reference_n.py':b'# artificial 1','landing_pin.py':b'# artificial 2'}
pins={n:sha({**pair,**assembled}[Path(n).name]) for n in private}
eq('five independent slots',len(ctl.overlay(assembled,pair,pins,bill)),5)
refuse('private pin',lambda:ctl.overlay(assembled,pair,{**pins,next(iter(pins)):'wrong'},bill),'private-pin')
# Real lease code with artificial paths and a separately simulated observer.
env={'__name__':'issuer_n','__file__':str(F/'issuer_n.py')}
exec(compile(issuer,'issuer_n.py','exec'),env)
env['TRUST']=(grant,sha(js(g)),c.epoch)
original=env['fd_open']
paths={v['path']:k for k,v in g['files'].items()}
opened={}
closed={}
snap=[]
@contextmanager
def observe(n):
    if n==g['observer']:
        obs=dict(epoch=c.epoch,request_sha=iss.REQUEST,pid=os.getpid(),current=True,includes_children=True,
                 sequence=len(snap),at_ns=t,expires_ns=t+800*sec,members=opened,closed=closed,
                 unlisted=0,label_calls=0,reservations=0,usage_delta=0)
        snap.append(1)
        obs.update(alert)
        n=save('ob'+str(len(snap)),js(obs))
    with original(n) as f:
        if n in paths:opened[paths[n]]=1
        yield f
    if n in paths:closed[paths[n]]=1
env['fd_open']=observe
for alert,reason in [({'current':False},'observer'),({'includes_children':False},'observer')]:
    refuse(str(list(alert)),lambda:env['Issued'](g),reason)
alert={}
keep={'__name__':'keeper_n','__file__':str(F/'keeper_n.py')}
exec(compile(assembled['keeper_n.py'],'keeper_n.py','exec'),keep)
keep.update(_BIND=(sha(issuer),c.locks),authority=lambda pin:env['lease'],
            sys=NS(flags=sys.flags,dont_write_bytecode=sys.dont_write_bytecode,argv=['test','--p12-meter-worker','NDPNet'],modules={'owner_n2':c.owner}))
with keep['acquire']() as src:
    intake=bridge.Intake(src)
    for r in c.data:
        with intake.open_member(r,sha(c.data[r])) as f:
            if f.read()!=c.data[r]:raise ValueError('bytes')
    intake.retain_in_domain(dict.fromkeys(('AB','none','A','B')))
eq('independent file closures',opened==closed==dict.fromkeys(iss.ROLES,1),True)
refuse('second lease',lambda:env['lease'](iss.REQUEST).__enter__(),'unissued')
print('RESULT: PASS')
