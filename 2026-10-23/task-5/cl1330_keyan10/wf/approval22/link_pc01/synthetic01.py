"""Synthetic rows only. Original split.py functions, no service imports."""
from pathlib import Path
from types import ModuleType
import hashlib
import ast

D=Path(__file__).resolve().parent
T=D.parents[3]
assert __debug__ and T==Path.cwd()
def read(p,pin):
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==pin
    return b

def load(f,h):
    m=ModuleType('fixture')
    exec(compile(read(f,h),str(f),'exec'),vars(m))
    return m

u=load(D/'link_only.py','7951ea17e5c77fcf318876902fae31da59b07d39765df6f9aedfa43840e5ecf1')
s=load(T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/split/split.py',
    '7f2121a5217c4adacd0ff6788b01dd2a6c918db0da06f6feaa38a25b0a9552f3')
launch=read(D.parent/'preflight13/project_pc02/launch_project.py','20be8fee82ad2414ec430f876d6e4aaf0d3b57954a18eb0259cbaddc0ca3a83c')
fields={n.targets[0].id:n.value.value for n in ast.parse(launch).body
        if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant)}
assert fields['ITEM']==u.ITEM and fields['PAIR']==u.INVENTORY
assert s.PHASES[2:6]==u.STAGES
H=lambda x:s.canonical_hash(['synthetic',x])
keys=[['fixture',i] for i in range(4817)]
windows=[dict(key=k,window_id=s.canonical_hash(k),slot_ids=[],candidate_ids=[],
              vehicle_day='mock',shard_sha256=H(k)) for k in keys]
cache=dict(schema='cl787-history-v1',windows=windows,K=31,slots=32,
           bindings=dict(window_manifest_sha256=s.phase_hash(keys),projection_sha256=H(1)))
cache_sha=s.phase_hash(cache)
proj=dict(common={'sha256':s.phase_hash(keys)},preflight={'sha256':H(2)},
          comparison={'sha256':u.COMPARISON},windows=len(windows),actions=len(windows),cache_sha256=cache_sha)
pin=s.project_pin(proj,cache)
stages=[]
previous=[]
def check(st,kw):
    return u.derive(st,**kw)
count=0
def reject(st,kw):
    global count
    try:
        check(st,kw)
    except ValueError:
        count+=1
    else:
        raise AssertionError('missed negative')
for i,st in enumerate(u.STAGES):
    if not i:
        members=s.cache_members(cache,cache_sha)
    else:
        rows=[dict(w,shard_sha256=H([st,w['window_id']]),actions=[0]) for w in windows]
        side={r['window_id']:r for r in rows}
        header=dict(cache_sha256=cache_sha,store='full',packing='formal',batch_size=128,
                    control_protocol='04r5-r1',controls_sha256=H(['c',st]))
        index=dict(header_sha256=s.phase_hash(header),windows=rows)
        complete=dict(windows=len(rows),actions=len(rows),ledger_sha256=s.phase_hash(index))
        pins={'HEADER':index['header_sha256'],'INDEX':complete['ledger_sha256'],
              'COMPLETE':s.phase_hash(complete),'controls':header['controls_sha256'],
              'sidecars':{k:s.phase_hash(r) for k,r in side.items()}}
        members=s.ledger_members(int(st[1:]),cache,cache_sha,header,index,complete,pins,side)
    done=H(['done',st])
    digest=s.canonical_hash(members)
    stages.append(dict(stage=st,done=done,manifest_sha256=digest,files=len(members)))
    kw=dict(item13=u.ITEM,inventory=u.INVENTORY,project_pin=pin,stages=stages,previous=previous)
    expected=s.handoff_link(u.ITEM,u.INVENTORY,st,done,pin,members,[v for _,v in previous])
    assert expected==check(st,kw)
    assert expected!=s.handoff_link(u.ITEM,u.INVENTORY,st,done,pin,digest,[v for _,v in previous])
    for x in (dict(kw,item13=H('bad')),dict(kw,inventory=H('bad')),
              dict(kw,project_pin=dict(pin,windows=True)),
              dict(kw,project_pin=dict(pin,comparison_sha256=H('bad'))),
              dict(kw,stages=stages[:-1]),dict(kw,previous=previous+[(st,expected)])):
        reject(st,x)
    for field,value in [('files',len(members)-1),('stage','other'),('done','bad'),('manifest_sha256','bad')]:
        reject(st,dict(kw,stages=stages[:-1]+[dict(stages[-1],**{field:value})]))
    reject(st,dict(kw,stages=[dict(stages[0],manifest_sha256=cache_sha)]+stages[1:]))
    if i:
        reject(st,dict(kw,previous=previous[:-1]+[(previous[-1][0],H('bad'))]))
        reject(st,dict(kw,stages=[dict(stages[0],done=H('bad'))]+stages[1:]))
    if i>1:
        reject(st,dict(kw,previous=previous[::-1]))
    print(st,len(members),'same link; double-hashing differs')
    previous.append((st,expected))
assert count==52
print('PASS',count,'refusals; public pins and synthetic objects only. No offers or transport.')
