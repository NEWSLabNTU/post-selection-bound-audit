"""Synthetic controller and synthetic members only. No launcher or user records."""
from contextlib import contextmanager
from types import SimpleNamespace as NS
from pathlib import Path
from hashlib import sha256
import io,sys,json
D=Path(__file__).resolve().parent
def sha(v):return sha256(v).hexdigest()
def js(v):return json.dumps(v,separators=(',',':')).encode()
def mod(p,body):
    env={'__file__':str(p),'__name__':p.stem}
    exec(compile(body,str(p),'exec'),env)
    return env
def code(p,h):
    body=p.read_bytes()
    if sha(body)!=h:raise ValueError('code')
    return NS(**mod(p,body))
n=0
def eq(name,a,b):
    global n
    print(name,'observed',a,'expected',b,flush=True)
    if a!=b:raise AssertionError(name)
    n+=1
def fail(name,fn,reason):
    try:fn()
    except ValueError as e:eq(name,str(e),reason)
    else:eq(name,'accepted',reason)
a=code(D/'assemble.py','3de7dee16c38a32422068051385da8714239ddebf6a670e097f3ade31feeb346')
b=code(D.parent/'owner_bridge.py',a.BRIDGE)
p=code(D.parents[2]/'29n2/pair_n2.py','5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0')
issuer=b'def lease(request): raise RuntimeError("inert")\n'
bundle=a.build(issuer,sha(issuer))
eq('entry exact',bundle['entry_n.py']==b.entry(sha(bundle['keeper_n.py'])),True)
eq('citation counts',[len(a.registry()[k]) for k in p.KEYS],[3,3,3])
eq('script locks',len(a.registry()['scripts']),4)
fail('issuer',lambda:a.build(issuer,sha(b'bad')),'software-pin')
base=mod(D/'keeper_n.py',a.get(D/'keeper_n.py',a.BASE))
fail('no authority',lambda:base['acquire']().__enter__(),'unissued')
class Cap:
    epoch='attempt-one'
    def __init__(self,mutation=None):
        self.data=dict(native=b'N',cache=b'C',features=b'F')
        self.opened={}
        self.closed={}
        self.alert={}
        self.sink=[]
        self.mode=False
        self.request_sha=base['REQUEST']
        def tag(s):return sha(s.encode())
        cp=[tag('check'+s) for s in p.KEYS]
        ref=dict(INPUTS={v:sha(self.data[r]) for r,v in base['TABLES'].items()},CP=cp,rows=1,windows=1)
        refs={}
        files=[]
        locks=self.locks={'scripts':{x:tag(x) for x in ('run.py','emit.py','independent.py','FACTS.tsv')}}
        for i,k in enumerate(p.KEYS):
            common=dict(seed=int(k),checkpoint_sha256=cp[i],model='ndpnet',predictions=1,sqlite_bytes=47)
            db=tag('db'+k)
            rec=js(dict(common,rehearsal=False,prediction_sha256=db))
            rb=js(dict(common,sample=False,result='PASS',windows=1,sqlite_sha256=db,index_sha256=tag(k)))+b'\n'
            f=dict(seed=k,checkpoint_sha256=cp[i],rows='1',size='47',sha256=db,
                   index_sha256=tag(k),receipt_sha256=sha(rec),readback_sha256=sha(rb))
            locks[k]=dict(receipt=sha(rec),readback=sha(rb))
            if mutation==(k,'receipt'):rec+=b' '
            if mutation==(k,'readback'):rb=rb[:-1]
            stream=bytes([i])*2933
            e=dict(seed=int(k),file='s'+k,bytes=len(stream),sha256=sha(stream))
            state=[47,db,sha(rec)]
            m=dict(e,model='ndpnet',rows=1,row_bytes=2933,verified_windows=1,status='PASS',
                   source=f,source_before=[47,db,f['receipt_sha256']],source_after=[47,db,f['receipt_sha256']],
                   scripts=locks['scripts'],origin_receipt_utf8=rec.decode(),origin_readback_utf8=rb.decode())
            if mutation==(k,'source'):m['source_after'][0]+=1
            blob=self.data['manifest/'+k]=js(m)
            self.data['stream/'+k]=stream
            locks[k]['manifest']=sha(blob)
            e.update(manifest='ndpnet_'+k+'.manifest.json',manifest_sha256=sha(blob),manifest_bytes=len(blob))
            files.append(e)
            refs[k]=dict(checkpoint=cp[i],payload=sha(stream),manifest=e['manifest'],manifest_sha=sha(blob),S0_F0_sha=tag('s0'+k))
        self.reference_bytes=js(refs)
        ref['REF_SHA']=sha(self.reference_bytes)
        self.landing_bytes=js(dict(verified=True,model='ndpnet',files=files))
        locks['landing']=sha(self.landing_bytes)
        self.owner=NS(pair=p.pair,REF=ref,PIN=locks['landing'],load_n2=NS(origin=lambda:None))
        self.proofs={}
        for role,v in self.data.items():
            nested={}
            if role.startswith('manifest/'):
                k=role.split('/')[1]
                for field in ('source','receipt','readback'):
                    h=locks['scripts']['FACTS.tsv'] if field=='source' else locks[k][field]
                    nested[field]=dict(sha256=h,isolated_no_label=True)
            self.proofs[role]=dict(epoch=self.epoch,sha256=sha(v),isolated_no_label=True,embedded=nested)
    def snapshot(self):
        obs=dict(epoch=self.epoch,current=True,includes_children=True,members=self.opened.copy(),
                 closed=self.closed.copy(),unlisted=0,label_calls=0,reservations=0,usage_delta=0)
        obs.update(self.alert)
        return obs
    @contextmanager
    def open_readonly(self,r,h):
        self.opened[r]=self.opened.get(r,0)+1
        fd=io.BytesIO(self.data[r])
        try:
            with (fd if self.mode else io.BufferedReader(fd)) as f:yield f
        finally:self.closed[r]=self.closed.get(r,0)+1
    def retain_in_domain(self,out):self.sink.append(tuple(out))

def harness(cap):
    # Substitute only authority, independent fixture locks and already-loaded owner.
    # No production module or real process global is modified.
    env=mod(D/'keeper_n.py',bundle['keeper_n.py'])
    @contextmanager
    def lease(q):
        if q!=base['REQUEST']:raise ValueError('wrong request')
        yield cap
    env.update(_BIND=(sha(issuer),cap.locks),authority=lambda pin:lease,
               sys=NS(flags=sys.flags,dont_write_bytecode=sys.dont_write_bytecode,argv=['entry','--p12-meter-worker','NDPNet'],modules={'owner_n2':cap.owner}))
    return env['acquire']

order=('AB','none','A','B')
def exercise(cap,action='',fn=None):
    def child(get):
        with get() as obj:
            def take(r):
                with obj.open_member(r,obj.members[r]['sha256']) as fd:
                    if fd.read()!=cap.data[r]:raise AssertionError('same bytes')
            for r in cap.data:take(r)
            if action=='again':take('native')
            if action=='revoked':cap.alert['current']=False
            if action in ('members','closed'):cap.alert[action]={}
            if action in ('unlisted','label_calls','reservations','usage_delta'):cap.alert[action]=1
            if action=='omit':return
            obj.retain_in_domain(dict.fromkeys(order[::-1] if action=='order' else order))
            if action=='twice':obj.retain_in_domain(dict.fromkeys(order))
    b.install(NS(child=child),fn or harness(cap))
def reject(name,c,reason,before=False,action='',saved=0):
    fail(name,lambda:exercise(c,action),reason)
    eq(name+' sink/closure',(len(c.sink),c.opened==c.closed),(saved,True))
    if before:eq(name+' unopened',len(c.opened),0)

good=Cap()
roles=[v.split('\t')[0] for v in (D/'CHECKLIST.tsv').read_text(encoding='utf8').splitlines()[1:]]
eq('role list',roles,list(good.data))
fn=harness(good)
exercise(good,fn=fn)
eq('positive audit',(good.opened==good.closed==dict.fromkeys(roles,1),good.sink),(True,[order]))
fail('one attempt',lambda:exercise(good,fn=fn),'spent')
for attr,reason in [('reference_bytes','reference-pin'),('landing_bytes','landing-pin')]:
    c=Cap()
    setattr(c,attr,getattr(c,attr)+b' ')
    reject(attr,c,reason,True)
c=Cap()
c.proofs['other']={}
reject('extra',c,'roles',True)
c=Cap()
c.proofs['cache']['epoch']='stale'
reject('stale',c,'proof',True)
for r in roles:
    for field,v in [('isolated_no_label',False),('sha256',sha(b'outside'))]:
        c=Cap()
        c.proofs[r][field]=v
        reject(r+' '+field,c,'proof',True)
    c=Cap()
    c.data[r]+=b'x'
    reject('changed '+r,c,'stream-pin' if r.startswith('stream/') else 'content')
for k in p.KEYS:
    for field in ('source','receipt','readback'):
        c=Cap()
        e=c.proofs['manifest/'+k]['embedded'][field]
        e['isolated_no_label']=False
        reject('nested '+field+k,c,'embedded-proof',True)
        reject('rebound '+field+k,Cap((k,field)),'state' if field=='source' else field+'-bytes')
c=Cap()
c.mode=True
reject('writable',c,'mode')
for action,why in [('again','member'),('revoked','generation'),('order','retention'),
                   ('twice','retention'),('omit','no-retention')]+[(x,x) for x in
                   ('members','closed','unlisted','label_calls','reservations','usage_delta')]:
    reject(action,Cap(),why,action=action,saved=int(action=='twice'))
print('comparisons',n)
print('RESULT: PASS')
