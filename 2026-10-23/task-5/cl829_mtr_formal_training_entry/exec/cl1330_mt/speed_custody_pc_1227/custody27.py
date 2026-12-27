"""In-domain, one foreground invocation. No ticket minting, transport or default station access."""
from pathlib import Path
from types import ModuleType
from collections import deque
import os,time,json
import numpy as np
from admin27 import project,digest,demand,parse,zero,H,ARMS

M=Path(__file__).resolve().parent.parent
ROUTE=M/'speed_route_pc_1227/join_route27.py'
PIN='530648fe458c794d691cef6cb0e0bcb5f40fb20bf21abfe22b9337e785fb2841'
CODE=(PIN,'40d4044f6ed4c6001d7718afef8bfa6860f496820e91ad359cbb3c7c5e4eafb0',
      '2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09',
      '1deacf02b8945df96654d2b7e52a79e94a626953beb49937bdaa8d1780b8a29f',
      '527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af')
def module(path,pin,name):
    b=path.read_bytes()
    demand(path.resolve(strict=True)==path and H(b)==pin,'software')
    m=ModuleType(name)
    m.__file__=str(path)
    exec(compile(b,str(path),'exec'),m.__dict__)
    return m
j=module(ROUTE,PIN,'routed')
s=module(j.CODE[0][1],CODE[1],'speed_schema')
post=module(M/'postjoint_pc_1227/post27.py',CODE[4],'post_schema')
wire=j.wire

def capacity(m):
    # All inputs are authenticated byte quantities, not a projection of elapsed time.
    for a in ('memory','disk'):
        f,c,b,h=(m[a][k] for k in ('free','promised','budget','peak'))
        demand(all(type(v) is int and v>=0 for v in (f,c,b,h))
               and b>0 and f-c>=max(b,h),'capacity')

def allowed(ticket,auth):
    x=auth.status(ticket)
    demand(x['ticket']==ticket and x['revoked'] is False and x['sole'] is True
           and x['begin']<=time.time()<x['end'],'revoked')
    capacity(x)
    return x

def exit_ok(x):
    demand(zero(x['rc']) and digest(x['out']) and digest(x['err']) and x['at']
           and type(x['seconds']) in (int,float) and x['seconds']>=0,'exit')

def project_role(l,k,body,read,locations):
    # body is the role-specific signed/independently authenticated projection.
    # Its digest must already have been supplied by the original authority.
    r=s.CASES[k]
    base=s.ROOTS[k]
    seeds=s.SEEDS if k==2 else s.SEEDS[:1]
    parent=l['parent']
    rel=body['release']
    demand(body['role']==r and body['root']==base and body['parent']==parent
           and body['input']==l['input'] and body['npz_root']==l['npz_root']
           and body['counts'][0]==parent['n'] and body['latest_closed'] is True
           and body['hold']==[] and body['release_verified'] is True
           and digest(rel) and digest(body['design_proof']) and digest(body['programs']),'release')
    if k==2:
        demand(rel==s.RUN1 and body['kind']=='MTR_WOMD_FIRST_READ' and
               body['run']=='mtr_womd_first_read_run1' and
               body['joint']==dict(attempt='joint/a01',exited=True,exit_rc=0,
                                   acceptance=2,disposition='HELD'),'formal')
    else:
        demand(body['programs']==s.MADE_CODE and body['joint'] is None and rel!=s.RUN1
               and body['made_design_and_release_match'] is True,'made')
    pins=body['admin']
    seen=set()
    def get(name):
        h=pins[name]
        demand(digest(h) and name not in seen,'admin-key')
        seen.add(name)
        b=read(base+'/admin/'+name,h)
        demand(type(b) is bytes and H(b)==h,'admin-pin')
        return b
    for t in s.SEEDS:
        pre=parse(get('PRELABEL_%d.json'%t))
        demand(pre['seed']==t and pre['release']==rel and pre['index']==parent['index'],'prelabel')
        exit_ok(parse(get('EXIT_prelabel_%d_01.json'%t)))
    entries=[]
    for t in seeds:
        exit_ok(parse(get('EXIT_%d_01.json'%t)))
        name='CHECK_%d_01.json'%t
        c=get(name)
        h=get('HANDED_%d.json'%t)
        v=project(c,h,t,base,parent['n'],pins[name])
        demand(v['index']==parent['index'] and v['release']==rel,'identity')
        fs=v['folders']
        final={}
        for arm,m in v['latest'].items():
            if len(fs)==1:
                item=dict(**m,folder=fs[0],copies=1)
            else:
                item=locations.get(str(t),{}).get(arm)
                demand(type(item) is dict and set(item)=={'folder','copies','name','sha256'}
                       and all(item[z]==m[z] for z in m),'missing-position')
            final[arm]=item
        receipts={'F':v['source'],**{u['name']:u['sha256'] for u in v['latest'].values()}}
        state=dict(seed=t,index=v['index'],receipts=receipts)
        entries.append(dict(seed=t,exit_rc=0,check_rc=0,exited=True,open=[],judged='none',
            acceptance=0,head='gate passed',tail='F ACCEPTED, C accepted',latest_complete=True,
            past_label_opens=None,evidence=v['handed'],folders=fs,handed=state,final=final))
    demand(seen==set(pins),'excess')
    return dict(role=r,root=base,release=rel,parent=parent,administrative=H(wire(body)),
                programs=body['programs'],design_proof=body['design_proof'],entries=entries,
                prelabel_codes=[0,0,0],exited=True,unresolved_HOLD=[],proof_complete=True,joint=body['joint'])

def main_point(vectors,reference,n):
    demand(set(reference)=={'member','line','unit','column','raw'} and
        [reference[k] for k in ('member','line','unit','column')]==['joint','MTR-F','mm','S_S0_mm']
        and tuple(vectors)==s.SEEDS,'reference')
    ref=float(reference['raw'])
    z=np.zeros((n,8))
    z[:,6]=np.stack(list(vectors.values())).mean(axis=0)
    demand(reference['raw']==repr(ref) and float(z[:,6].mean()).hex()==ref.hex(),'point')

class Holder:
    def __init__(self,authority,reviewer,storage=None):
        # authority and reviewer are separately authenticated endpoints within custody.
        # storage=None uses the original POSIX opener. An injected fixture has no live path.
        self.auth,self.reviewer=authority,reviewer
        self.io=storage
        self.phase='new'
        self.k=0
        self.q=deque()
        self.used=set()
        self.S={}
        self.confirmations=[]
    def acquire(self,scope,code):
        demand(self.phase=='new' and scope==j.SCOPE and tuple(code)==CODE,'entry')
        self.phase='retired'
        a=self.auth.claim(scope,CODE)
        self.ticket=t=a['ticket']
        demand(digest(t),'ticket')
        allowed(t,self.auth)
        demand(a['scope']==scope and tuple(a['code'])==CODE and a['exclusive'] is True
               and a['receiver']=='custodian-summary-only' and a['new_label_access'] is False
               and a['input_authority']==a['parent']['root_binding']
               and not a.get('spare_pins') and set(a['location_pins'])==set(s.CASES)
               and type(a['parent']['n']) is int and 0<a['parent']['n']<=32768,'capability')
        for key in ('body_pins','admin_pins','case_pins'):
            demand(len(a[key])==len(set(a[key]))==3 and all(map(digest,a[key])),'commitments')
        if self.io is None:
            demand(os.name=='posix' and os.getuid()==1000090 and a['parent']['n']==5858,'host')
            self.io=j.ReadOnly(self.consume)
        else:
            demand(a['lab_only'] is True and self.io.lab_only is True,'backend')
            self.io.consume=self.consume
        self.a=a
        self.phase='ready'
        return wire(a)
    def consume(self,t,key,path,h):
        demand(self.phase in ('reading','identity') and t==self.ticket,'closed')
        allowed(t,self.auth)
        demand(self.q and self.q.popleft()==(key,path,h) and path not in self.used,'route')
        self.used.add(path)
        return 1000090
    def admin(self,t,role):
        demand(self.phase=='ready' and t==self.ticket and not self.q and role==s.CASES[self.k],'order')
        self.phase='identity'
        allowed(t,self.auth)
        a,k=self.a,self.k
        body,loc=self.auth.open_role(t,role,tuple(self.confirmations))
        demand(H(wire(body))==a['body_pins'][k],'authority')
        def read(path,h):
            key=('admin',role,path.rsplit('/',1)[-1])
            self.q.append((key,path,h))
            return self.io.take(t,key,path,h)
        x=project_role(a,k,body,read,loc)
        parent=s.Parent(**a['parent'])
        case,states,paths=j.projection(s,post,parent,k,x,a['location_pins'][role],None)
        raw=wire(x)
        demand(H(raw)==a['admin_pins'][k] and s.fingerprint(case)==a['case_pins'][k],'projection')
        def add(seed,arm):
            name,path,h=paths[seed,arm]
            self.q.append(((role,seed,name),path,h))
        for seed in states:add(seed,post.AC)
        if k==0:self.q.append((('speed','INPUT'),a['input'],parent.manifest))
        for seed in states:
            add(seed,post.ST)
            add(seed,post.PR)
        self.phase='reading'
        return raw
    def take(self,t,key,path,h):
        demand(self.phase=='reading' and t==self.ticket and self.q and self.q[0]==(key,path,h),'wrong-item')
        b=self.io.take(t,key,path,h)
        demand(type(b) is bytes and H(b)==h,'material')
        if key==('speed','INPUT'):
            parent=s.Parent(**self.a['parent'])
            rows=s.manifest(parent,b,post)
            base=j.absolute(self.a['npz_root'])
            self.q.extendleft(reversed([(('speed',name),str(base/name),pin) for _,name,pin in rows]))
        if key[0]=='formal' and key[2].startswith(post.ST):
            self.S[key[1]]=post.decode(b,key[2],h,key[1],(post.S,),self.a['parent']['n'])[1][post.S]
        return b
    def confirm(self,t,z,summary):
        demand(self.phase=='reading' and t==self.ticket and not self.q,'premature')
        self.phase='review'
        allowed(t,self.auth)
        k=self.k
        role=s.CASES[k]
        if k==2:
            ref=self.auth.primary(t,tuple(self.confirmations))
            demand(H(wire(ref))==self.a['primary_pin'],'main-binding')
            main_point(self.S,ref,self.a['parent']['n'])
            self.S.clear()
        reply=self.reviewer.verify(t,k,z,summary)
        demand(reply==(t,role,z['review_pin'],'accepted'),'confirmation')
        allowed(t,self.auth)
        self.confirmations.append(z['review_pin'])
        self.k+=1
        self.phase='ready' if self.k<3 else 'complete'
        return reply

def run(holder):
    try:
        res=j.once(holder)
        if res['status']!='aggregate':
            return res
        demand(holder.phase=='complete' and len(holder.confirmations)==3,'unfinished')
        allowed(holder.ticket,holder.auth)
        return res
    finally:
        holder.S.clear()
        holder.phase='retired'
