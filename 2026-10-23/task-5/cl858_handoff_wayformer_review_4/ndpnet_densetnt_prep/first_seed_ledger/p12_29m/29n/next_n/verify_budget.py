import sys,ast,io,json,hashlib
from pathlib import Path
from copy import deepcopy
from types import SimpleNamespace as NS
from contextlib import nullcontext
D=Path(__file__).resolve().parent
T=D.parents[5]
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def reject(k,f):
    try:f()
    except ValueError as e:ck(k,str(e),k)
    else:raise AssertionError(k)
def doc_hash(p):return hashlib.sha256(p.read_bytes()).hexdigest()
sys.path.insert(0,str(D))
import start_n as start,demand as cost,run_budget as schedule,owner_bridge as bridge
stub=bridge.entry('a'*64)
compile(stub,'in-memory-only','exec')
ck('worker-only',b'owner_bridge.install(start_n,keeper_n.acquire)' in stub and b'--p12-meter-worker' in stub,True)
reject('keeper',lambda:bridge.entry('a'*63))
x=start.module()
o,link,ctx,fn=x.s.load()
import numpy as np
import ndp_m as m,preflight_n as pf
ck('registration',(o.REF['windows'],o.REF['live'],o.REF['rows']),(5858,3247,3299254))
check0=D.parent/'verify_n.py'
ck('builder',doc_hash(check0),'79b88ba489b4f70a037f10d79282b37b29cd083e8fd6d07a656f7e1ac9af3e6b')
nodes=[n for n in ast.parse(check0.read_bytes()).body if isinstance(n,(ast.FunctionDef,ast.ClassDef))
       and n.name in ('sha','enc','pin','body','Handle','fixture')]
exec(compile(ast.Module(body=nodes,type_ignores=[]),str(check0),'exec'),globals())
seen,handles,trace=[],[],[]
_,land,e,old,fetch,ref=fixture('',seen,handles,trace)
b=enc(e['refs'])
a=enc(dict(verified=True,files=[dict(z,manifest_bytes=1) for z in land],model='ndpnet'))
ref['REF_SHA']=sha(b)
class Source:
    members=e['members']
    reference_bytes=b
    landing_bytes=a
    def open_member(self,k,h):
        f=fetch(k,h)
        return io.BufferedReader(f)
    def counts(self):
        return dict(members={k:seen.count(k) for k in seen},unlisted=0,label_calls=0,reservations=0,usage_delta=0)
    def retain_in_domain(self,out):self.kept=tuple(out)
src=Source()
scope=NS(REF=ref,BASE=o.BASE,PIN=sha(a),KEYS=o.KEYS,q=o.q,identity=o.identity,Opens=o.Opens,
         pair=o.pair,project=o.project,load_n2=o.load_n2)
def consume(read):
    proj,v=read()
    ck('all, independent, live',(v.axis,proj.view==v,proj.view is not v,proj.cell.live),(('Y','X','Z'),True,True,(1,)))
    ck('anchors',v.pins==tuple(pin([w,i,20,[0,0,0]]) for w,i in [('Y',44),('X',0),('Z',44)]),True)
    basis=ctx.job.f.prepare(proj,v,'NDPNet')
    toy=x.simulation_teacher(lambda r,bank:len(bank))
    for code in ('AB','none','A','B'):
        bank=ctx.job.f.bank_for(basis,code)
        ck(code+' complete',toy(basis,bank),3)
    y=bank[0][2].copy()
    y[29,0]=np.nan
    reject('simulated-validity',lambda:toy(basis,((bank[0][0],bank[0][1],y),)+tuple(bank[1:])))
    reject('target-count',lambda:toy(basis,bank[:-1]))
    return dict.fromkeys(('AB','none','A','B'))
x.owner(scope,ctx,lambda:nullcontext(bridge.Intake(src)))(consume)
ck('one physical pass',(len(seen),len(set(seen)),sum(h.closed for h in handles)),(9,9,9))
# Distinct hand-constructed negatives. Bind changed artificial bytes, never production.
def axes(idx=2,anchor=20,omit=False):
    raw={'native':body([dict(window_id='x',scenario_id='x',roster=[7],pose=[1,2,3],anchor=anchor,sdc_id=7)]),
         'cache':body([] if omit else [dict(window_id='x',scenario_id='x',status='cached',superset_index=idx)])}
    z=dict(windows=1,INPUTS=dict(cache_sha=sha(raw['cache']),roster=sha(raw['native']),order_sha=pin([['x',2,0]])))
    return x.registered(o,raw,z)
ck('physical',axes()==(('x',pin(['x',7,20,[1,2,3]])),),True)
reject('order',lambda:axes(idx=3))
reject('physical-anchor',lambda:axes(anchor=19))
reject('registered',lambda:axes(omit=True))
root=T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime'
ck('cost source',doc_hash(root/'joint_budget.py'),'7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6')
sys.path.insert(0,str(root))
import joint_budget as jb
ck('same budget',Path(jb.__file__).resolve()==root/'joint_budget.py',True)
ck('components',(cost.ARRAYS,cost.SCHEDULE,cost.KEPT,cost.WIRE,cost.MANIFEST),
   (5768527728,93728000,38964,29030135946,4471259))
G=2**30
scenario=dict(source_buffers=29034607205,base_and_decoded=2*G,python_per_action=256,per_kept=65536,
              fit_and_draw_extra=4*G,process_overhead=2*G,margin=2*G)
terms=cost.estimate(**scenario)
print('conditional only',terms)
v=cost.demand(jb,terms,100,3,0,0)
ck('scenario only',v.rss_limit,50721652949)
reject('bound',lambda:cost.estimate(**dict(scenario,per_kept=None)))
def sample(extra=0,now=3):
    available=v.rss_limit+100+60
    h=dict(state='sample_only',version=1,start_ns=1,end_ns=2,usable_bytes=available,
           hard_headroom_bytes=available,host_bytes=available,quota_microcores=1000000,pid_headroom=3)
    env=jb.Envelope(2,5,available,(('pending',100+extra,40),),100,1000000,3,0,0,True)
    return cost.assess(jb,h,env,(v,),now)
ck('fits',sample()[0][2],50721652949)
reject('insufficient',lambda:sample(extra=1))
reject('generation',lambda:sample(now=5))
cand=schedule.request(jb,3,0,0)
ck('approved terms',(cand.rss_limit,cand.wall_limit_s,cand.work),(34359738368,86400,29220745337))
print('estimate',schedule.components())
def proposal(extra=0,now=3):
    available=98547527680
    sample=dict(state='sample_only',version=1,start_ns=1,end_ns=2,usable_bytes=available,
               hard_headroom_bytes=available,host_bytes=available,quota_microcores=24000000,pid_headroom=3)
    env=jb.Envelope(2,5,available,(('other',available-40*G+extra,0),),8*G,1000000,3,0,0,True)
    return schedule.candidates(jb,sample,env,(cand,),now)
ck('one case',proposal()[0][:3],('NDPNet',86400,34359738368))
reject('insufficient',lambda:proposal(extra=1))
reject('generation',lambda:proposal(now=5))
keep=NS(reference_bytes=b'',landing_bytes=b'',members={'stream/1':dict(sha256=sha(b'A'),isolated_no_label=True)},
        open_member=lambda k,h:io.BufferedReader(io.BytesIO(b'B')))
def wrong():
    with bridge.Intake(keep).open_member('stream/1',sha(b'A')):pass
reject('stream-pin',wrong)
print('RESULT: PASS')
