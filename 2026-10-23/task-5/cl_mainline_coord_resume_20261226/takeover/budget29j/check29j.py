"""29J offline checks. The authenticated historic sample is never submitted as fresh."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import difflib
import json
import sys

here=Path(__file__).resolve().parent
base=here.parents[2]
old=base/'cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01'
def eq(label,got,want):
    print(label, 'observed', got, 'expected', want,flush=True)
    if got!=want:
        raise AssertionError(label)

def pin(path,expected):
    raw=path.read_bytes()
    eq('pin '+path.name,sha256(raw).hexdigest()==expected,True)
    return raw

plan_sha,check_sha=sys.argv[1:]
pin(here/'PLAN.txt',plan_sha)
pin(here/'check29j.py',check_sha)
candidate=pin(here/'desk29j.py','c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad')
original=pin(old/'desk.py','8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf')
pin(old/'prepare.py','45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423')
pin(base/'cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py','69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6')
raw=pin(base/'cl131_post_seed2_tools/phase_b/ssh_log/12774_10.4.42.241/stdout.txt','3103ec2c80254754bd377cfcb3edb41c848de36061537d92736a14254b064c5b')
diff=difflib.unified_diff(original.decode().splitlines(True),candidate.decode().splitlines(True),'desk.py','desk29j.py')
with (here/'records/desk.diff').open('x',encoding='utf8',newline='\n') as stream:
    stream.writelines(diff)
sys.path[:0]=[str(here),str(old)]
import desk29j as d
import prepare
eq('source location',Path(prepare.__file__).resolve()==old/'prepare.py',True)
eq('module location',Path(d.__file__).resolve()==here/'desk29j.py',True)

S=d.STEPS
GB=10**9
floor=100*GB
def buckets():
    return {k:dict(pending={},extra={},logs={}) for k in ('home','evo')}
def hold(label,fn,want):
    try:
        fn()
    except d.Hold as e:
        eq(label,str(e),want)
    else:
        raise AssertionError(label+' passed')

# Independent expected constants from original handoff L44-46 and director 29J.
for mode,main,backup in [('f3',268435456,268435456),('score',31788548096,21289803776)]:
    eq(mode+' example',d.budget(mode),dict(primary=main,backup=backup,control=67108864))
    for amount in (main,backup):
        eq(mode+' 6.6h',d.threshold(amount,23760),floor)
eq('triple last B',d.threshold(33333333333,1),floor)
eq('triple next B',d.threshold(33333333334,1),110*GB)
eq('duration exact',d.threshold(31*GB,9*3600),121*GB)
eq('duration ceil',d.threshold(31*GB,9*3600+1),121002777778)

# Only extract the two administrative figures and rate checks. No device material printed.
history=json.loads(raw)['packet']['body']
observed,dt=d.adapt(history,S[0],buckets())
for k,gross,margin in [('home',194055577600,93988468736),('evo',166962868224,66962868224)]:
    eq('historic gross '+k,observed[k]['free'],gross)
    eq('historic sector delta '+k,observed[k]['writes'],0)
    eq('historic rate within limit '+k,dt>0 and observed[k]['writes']*512*3600*GB<=10*GB*dt,True)
    ctrl=67108864 if k=='home' else 0
    eq('illustrative headroom BEFORE unknown commitments/logs '+k,gross-ctrl-floor,margin)
hold('historic cannot admit',lambda:d.decide({'fresh':False},S[0]),'stale')

def state(i=0,home=floor,evo=floor):
    step=S[i]
    cost=d.budget(step.split('_')[-1])
    rounds=[]
    for ns in [100,72000000100]:
        parents={}
        for idx,(k,n) in enumerate([('home',home+cost['control']),('evo',evo)]):
            parents[k]=dict(resolved=d.PARENTS[k],st_dev=idx+1,underlying=[str(idx+1)*64],
                            directory=True,searchable=True,writable=True,write_sectors=8,
                            f_bavail=n,f_frsize=1)
        rounds.append(dict(at_ns=ns,parents=parents))
    body=dict(rounds=rounds,control=d.CONTROL_ROOT+step,control_dev=1)
    return dict(fresh=True,disk_input=dict(step=step,body=body,cost=cost,charges=buckets(),expected_seconds=23760))
def parent(s,k='home',j=1):
    return s['disk_input']['body']['rounds'][j]['parents'][k]
def run(s):
    return d.decide(s,S[0])
def reject(label,s,reason):
    hold(label,lambda:run(s),reason)
for i,step in enumerate(S):
    s=state(i)
    eq('floor equality '+step,d.volumes(s,step.split('_')[-1],step=step),'evo')
    for k in ('home','evo'):
        t=deepcopy(s)
        parent(t,k)['f_bavail']-=1
        hold(step+' under by one '+k,lambda:d.decide(t,step),'capacity')
for k in ('home','evo'):
    s=state()
    parent(s,k)['write_sectors']+=390625
    eq('exact cap '+k,run(s)['primary'],'home' if k=='evo' else 'evo')
    t=deepcopy(s)
    parent(t,k)['write_sectors']+=1
    reject('one sector over '+k,t,'rate.'+k)
    s['disk_input']['body']['rounds'][1]['at_ns']-=1
    reject('one ns shorter '+k,s,'rate.'+k)
s=state(home=floor+1)
eq('equal write net tie-break',run(s)['primary'],'home')
parent(s)['write_sectors']+=1
eq('lower write first',run(s)['primary'],'evo')
s=state(evo=110*GB)
s['disk_input']['cost']['primary']=34*GB
parent(s,'evo')['write_sectors']+=1
eq('only evo can be primary',run(s)['primary'],'evo')
parent(s,'evo')['f_bavail']-=1
reject('no feasible role',s,'capacity')
s=state(home=floor+9,evo=floor+4)
s['disk_input']['charges']['home']=dict(pending={'A':2},extra={'B':3},logs={'L':4})
s['disk_input']['charges']['evo']['logs']={'local':4}
eq('net each charged once',run(s)['net'],dict(home=floor,evo=floor))
s['disk_input']['charges']['evo']['logs']['local']+=1
reject('log charged to actual disk',s,'capacity')
s['disk_input']['charges']['evo']['logs']['local']-=1
s['disk_input']['charges']['home']['extra']={'A':3}
reject('same commitment twice',s,'overlap')
s['disk_input']['charges']['home']['extra']={'control':3}
reject('control twice',s,'overlap')
for key in ('expected_seconds','cost','charges','body','step'):
    s=state()
    del s['disk_input'][key]
    reject('unknown '+key,s,'unknown')
s=state()
s['disk_input']['charges']['evo']['pending']=None
reject('unknown pending',s,'charges')
s=state()
s['disk_input']['charges']['evo']['pending']={'A':-1}
reject('negative charge',s,'charge')
s=state()
s['disk_input']['cost']['backup']=True
reject('bool budget',s,'budget')
s=state()
s['disk_input']['body']['rounds'][1]['at_ns']=100
reject('empty time interval',s,'clock')
s=state()
s['disk_input']['body']['control_dev']=2
reject('control wrong disk',s,'control_device')
s=state()
s['disk_input']['body']['control']=d.CONTROL_ROOT+S[1]
reject('control wrong step',s,'control')
for f,val,why in [('st_dev',4,'change'),('underlying',['3'*64],'change'),
                  ('resolved','wrong','parent'),('writable',False,'parent'),
                  ('write_sectors',7,'counter'),('write_sectors',None,'counter')]:
    s=state()
    parent(s)[f]=val
    reject('invalid '+f,s,why)
for f in ('st_dev','underlying'):
    s=state()
    for j in (0,1):
        parent(s,'evo',j)[f]=parent(s,'home',j)[f]
    reject('shared '+f,s,'device')
s=state()
s['volumes']=d.adapt(s['disk_input']['body'],S[0],s['disk_input']['charges'])[0]
eq('legacy fields consistent',run(s)['primary'],'evo')
s['volumes']['home']['writes']=999
reject('unbound old count',s,'conflicting_fields')
s=state()
hist=dict(path='synthetic',size=1,mtime_s=1)
refs=[dict(seed=6,h5=hist)]
s.update(exclusive=True,womd_clear=True,log_reconciled=True,unused=True,in_flight=False,
         detached=True,external_witness=True,stat=hist,primary='evo',owner_scope=(S[0],6,d.F),
         owner_checked=True,all_dependencies_verified=True,pending=[],approved_final=['a'*64]*3,
         readback=['a'*64]*3,gate_pin='b'*64,current_pin='b'*64)
eq('original review callback',d.review(0,s,[],refs),'PC_REVIEW_ONLY')
s['owner_checked']=False
hold('owner still mandatory',lambda:d.review(0,s,[],refs),'owner')
s['owner_checked']=True
s['disk_input']=state(2)['disk_input']
hold('same mode wrong step',lambda:d.review(0,s,[],refs),'step')
print('PASS PC ONLY. No current measurements, role approval or execution.',flush=True)
