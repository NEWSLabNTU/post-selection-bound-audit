"""No site, no operator input, no path from a record. Synthetic pure admin objects only."""
import sys,json,types,hashlib
from pathlib import Path
from copy import deepcopy
D=Path(__file__).resolve().parent
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b: raise SystemExit(1)
def sha(buf): return hashlib.sha256(buf).hexdigest()
def tag(x): return sha(('fixture '+str(x)).encode())
def load(name,h):
    p=D/(name+'.py')
    b=p.read_bytes()
    check(name,sha(b),h)
    m=types.ModuleType(name)
    sys.modules[name]=m
    m.__file__=str(p)
    exec(compile(b,str(p),'exec'),m.__dict__)
    return m
L=load('link28','70b829e3adb3e2cd43f79063810e7dd93027a2c04e30064f2d06a07f05d085ac')
H=load('holder_once28','975368cba0bb4d1d2f8d4666f9e83d74709de268f5ed02eb7aa157963932dc01')
def wire(x):return json.dumps(x,ensure_ascii=False,sort_keys=True).encode()
def canonical(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
seeds=(20261006,20261007,20261008)
snap=((0o40700,22),(0o100600,22,1),(0o40700,22))
class Port:
    def __init__(self):
        self.buf={}
        self.uses=0
        self.calls=[]
        self.A={}
        self.mode=''
    def consume(self,issue,pin):
        self.uses+=1
        if self.uses!=1 or self.mode=='lost':return None
        return issue,pin
    def index(self,h):
        if h!=L.AB_INDEX:raise ValueError()
        return self.A
    def bound_root(self):return tag('root')
    def codec_identity(self,key):
        return tag('wrong' if self.mode=='codec' else 'codec')
    def once(self,slot,loc,proof,cap):
        self.calls.append(slot)
        if loc!=tag('at'+slot) or proof!=tag('scope'+slot):raise ValueError()
        if self.mode=='interrupted':raise InterruptedError()
        b=self.buf[slot]
        if self.mode=='wrong' and slot=='accepted-20261006':b=self.buf['accepted-20261007']
        if self.mode=='swapped' and slot=='product-20261006': b=self.buf['product-20261007']
        return b, (snap[:2]+((0o100700,22),) if self.mode=='notdir' else snap)
    def project(self,k,b):
        d=json.loads(b)
        if k=='deployment':return d
        return canonical(d['members']),tuple(map(tuple,d['members'])),d['context']
def start(model):
    return dict(model=model,host='241',purpose='missing-administrative-identities-only',
        order='31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd',
        source='70b829e3adb3e2cd43f79063810e7dd93027a2c04e30064f2d06a07f05d085ac',holder=tag('role'),issue=tag('job-'+model),
        program=tag('demo-program'),command=tag('demo-envelope'),objects={},prior={})
def targets(m,t):
    for k,v in t.buf.items():
        m['objects'][k]=dict(locator=tag('at'+k),history=sha(v),clearance=tag('scope'+k))
    return m,t
def ndp():
    t=Port()
    m=start('NDPNet')
    p=dict(session=tag('session'),release=tag('release'),config_pin=tag('cfg'),pid=37,uid=22,
           root=tag('root'),prefix={},accepted={})
    m['prior']=p
    t.buf['deployment']=wire(dict(session=p['session'],attempt='NDPNet-CL1330-T1-a01',release=p['release'],
        config_pin=p['config_pin'],pid=37,kit=L.KIT,package=L.P01,reader=L.READER,writer=L.WRITER,members=L.KIT_MEMBERS))
    def put(name,h,b):
        t.buf[name]=wire(dict(attempt='NDPNet-CL1330-T1-a01',session=p['session'],previous=h,stage=name,body=b))
        return sha(t.buf[name])
    labels=['begin']
    for s in seeds:
        i=str(s)
        p['prefix'][i]=tag('reserve'+i)
        p['accepted'][i]=put('accepted-'+i,p['prefix'][i],dict(seed=s,private=tag(i)))
        end=put('closed-'+i,p['accepted'][i],dict(seed=s))
        labels.extend(['reserve-'+i,'accepted-'+i,'closed-'+i])
    hand=dict(primary='accepted',supplement='demo')
    p['terminal']=dict(previous=tag('bridge'),last_closed=end,through=['primary'],handoff=hand)
    put('complete',tag('bridge'),dict(stages=labels+['primary'],handoff=hand))
    t.buf['exit']=wire(dict(pid=37,rc=0))
    return targets(m,t)
def ab():
    m=start('AutoBot')
    t=Port()
    for s in seeds:
        k=str(s)
        idx=dict(entry='e',entry_sha256=tag('e'),environment='v',environment_sha256=tag('v'))
        members=[(n,tag(k+n)) for n in ('ARM_GAINS.csv','SEED_AGGREGATES.json','window_quantities.csv')]
        d=dict(writer=tag('w'+k),codec=tag('codec'),deployment=tag('version'+k),issuer=tag('issuer'))
        prod=sha(canonical(members))
        # independent prior vs decoded admin projection
        day=None if s==20261007 else tag('days'+k)
        m['prior'][k]=dict(d,day_order=day,members=dict(members),product=prod)
        ctx=dict(idx,model='AutoBot',seed=s,**d)
        if day is not None:ctx['day_order']=day
        t.buf['product-'+k]=wire(dict(members=members,context=ctx))
        t.A[k]=dict(idx,products_sha256=prod)
    return targets(m,t)
def bound(m):return {k:m[k] for k in ('program','source','command','order','holder','issue','host','model')}
def run(m,t):
    return H.run(m,sha(canonical(m)),bound(m),t,L)
def result(m,b):
    return dict(issue=m['issue'],command=m['command'],pin=sha(canonical(m)),rc=0,child=0,stderr=b'',stdout=b,stop=False)
def expected(model,only=False):
    rows=[]
    for s in seeds:
        if model=='AutoBot':
            ok=['product']+([] if s==20261007 else ['day_order'])
            missing=['day_order'] if s==20261007 else []
        elif only:
            ok=['closed'] if s==20261007 else []
            missing=['deployment','accepted']+([] if s==20261007 else ['closed'])+['complete','exit']
        else:ok=['deployment','accepted','closed','complete','exit'];missing=[]
        rows.append(dict(seed=s,verified=ok,missing=missing))
    return canonical(rows)
for maker,count in [(ndp,9),(ab,3)]:
    m,t=maker()
    model=m['model']
    pin=sha(canonical(m))
    check(model+' review',H.review(m,L)==canonical(m),True)
    rc,b=run(m,t)
    check(model+' delivery',(rc,b==expected(model),t.uses,len(t.calls),len(set(t.calls))),(0,True,1,count,count))
    r=result(m,b)
    check(model+' true exits',H.finish(m,pin,L,r)==b,True)
    for k,v in [('rc',2),('child',1),('stderr',b'warning'),('stop',True),('pin',tag('other')),
                ('command',tag('other')),('issue',tag('other')),('stdout',b+b' ')]: 
        q=dict(r);q[k]=v
        try:H.finish(m,pin,L,q)
        except H.Hold:reject=True
        else:reject=False
        check(model+' finish '+k,reject,True)
    rc,b=run(m,t)
    check(model+' spent, no new reads',(rc,len(b),len(t.calls)),(1,0,count))
m,t=ndp()
m['objects']={'closed-20261007':m['objects']['closed-20261007']}
m['prior'].update(prefix={},accepted={'20261007':m['prior']['accepted']['20261007']},terminal=None)
rc,b=run(m,t)
check('closed only',(rc,b==expected('NDPNet',True),t.calls),(0,True,['closed-20261007']))
for maker,case,uses,reads in [
    (ndp,'mixed',0,0),(ab,'missing',0,0),(ab,'codec',0,0),(ndp,'holder',0,0),
    (ndp,'lost',1,0),(ab,'interrupted',1,1),(ndp,'wrong',1,2),(ndp,'notdir',1,2),
    (ndp,'prior',1,2),(ndp,'writer',1,1),(ndp,'tail',1,8),(ndp,'exit',1,9),
    (ab,'swapped',1,1),(ab,'member',1,1),(ab,'version',1,1),(ab,'days',1,3)]:
    m,t=maker()
    t.mode=case
    if case=='mixed':m['objects']['primary']=dict(m['objects']['deployment'])
    if case=='missing':m['objects']['product-20261006']['clearance']=None
    if case=='prior':m['prior']['prefix']['20261006']=tag('other')
    if case=='writer':m['prior']['config_pin']=tag('other')
    if case=='tail':m['prior']['terminal']['previous']=tag('other')
    if case=='exit':
        # prior pins to this administrative exit, but its rc is a failure
        t.buf['exit']=wire(dict(pid=37,rc=1))
        m['objects']['exit']['history']=sha(t.buf['exit'])
    if case=='member':m['prior']['20261006']['members']['ARM_GAINS.csv']=tag('other')
    if case=='version':m['prior']['20261006']['writer']=tag('other')
    if case=='days':m['prior']['20261008']['day_order']=tag('other')
    job=bound(m)
    if case=='holder':job['holder']=tag('another')
    rc,b=H.run(m,sha(canonical(m)),job,t,L)
    check(case,(rc,len(b),t.uses,len(t.calls)),(1,0,uses,reads))
print('Only synthetic administrative interfaces. No credentials or site.')
