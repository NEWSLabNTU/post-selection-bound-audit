"""CL1327 local only. T5 cwd, WSL /usr/bin/python3 -I -B. No study inputs.
Replay exactly the generated CL1327 sample and compare the two C18 loop bodies.
"""
from pathlib import Path
import ast, hashlib, json, os, sys, textwrap
from time import monotonic_ns as tick
import numpy as np
folder=Path(__file__).resolve().parent
def read_pinned(p,h):
    b=p.read_bytes()
    if hashlib.sha256(b).hexdigest()!=h: raise ValueError(str(p))
    return b.decode('utf8')
def need(v):
    if not v: raise ValueError('source, layout, or byte mismatch')
fixture=read_pinned(folder.parent/'refit_cost27.py','d0b726edcc7ce17cd730c77e241deea4e207c320bc6fe43f6475b4c9cd0f16fe')
prev=read_pinned(folder.parent/'refit_cost27_01.txt','3cb45149ed078ea81807ab0a3f93ca17067754c7bb0d1ee743261ee5504cc7dd')
pin='0bb0052d5991b0137100177c2dcd852166afe0fc6dc9acf44629cdfba52e325e'
new=read_pinned(folder/'k6r3/refit19.py',pin)
# Original pinned grid, same 15 generated menus, y, dev, and index order.
exec(fixture[:fixture.index('# Source extraction.')])
exec(fixture[fixture.index('N=3247'):fixture.index('emit(source=')])
def body(s):
    lines=s.splitlines(True)
    beg=lines.index('            for i in pos:\n',lines.index('            chosen=np.empty(scores.shape,int)\n'))
    stop=lines.index('            for col,lam in enumerate(k9.LAM8):\n',beg)
    return textwrap.dedent(''.join(lines[beg:stop]))
old_loop,new_loop=map(body,(src,new))
op='cost(take[None]-target[:,None])'
replacement='_menu_cost(take,target,cost)'
need(old_loop.replace(op,replacement)==new_loop)
need(old_loop==textwrap.dedent(''.join(src.splitlines(True)[113:123])))
helper=ast.get_source_segment(new,next(n for n in ast.parse(new).body if getattr(n,'name',None)=='_menu_cost'))
exec(helper)
def kernel(loop,capture=False):
    if capture:
        expr=op if op in loop else replacement
        # Outside the timing pass, retain all candidate costs and values.
        part='values=cost(paths[0]-target)[:,None]-'+expr
        need(loop.count(part)==1)
        loop=loop.replace(part,'dist='+expr+'\n    values=cost(paths[0]-target)[:,None]-dist\n    retain.append((dist,values))')
    env=dict(np=np,k9=k9,_menu_cost=_menu_cost)
    exec('def run(actions,pos,y,dev,chosen,scores,utility,retain):\n'+textwrap.indent(loop,'    '),env)
    return env['run']
def arrays():return [np.empty((N,8),dtype=t) for t in (int,float,float)]
def equal(a,b):
    need(a.shape==b.shape and a.dtype==b.dtype and a.tobytes()==b.tobytes())
def pins(arr):return [hashlib.sha256(a.tobytes()).hexdigest() for a in arr]
def not_expected(_):raise ValueError('unexpected fallback')
def old_cost(delta):return 1000*np.linalg.norm(delta,axis=-1).sum(-1)/30
emit(script=sha(Path(__file__)),candidate=pin,original=sha(base/'k6r3/refit19.py'),system=os.uname().release,
     python=sys.version,numpy=np.__version__,seed=2500,L=L,R=R,windows=N,blocks=len(keys))
# Confirm the generated layout enters fast path. Check original fallback using
# the same coordinates with non-C-order storage, not a new timing sample.
sample=actions[0]
take=sample['Y'][sample['kind']==2]
target=sample['Y'][0]-np.array(k9.LAM8)[:,None,None]*y[0]
reference=old_cost(take[None]-target[:,None])
equal(reference,_menu_cost(take,target,not_expected))
col_major=np.asfortranarray(take)
fallback=[]
def record_cost(delta):
    fallback.append(True)
    return old_cost(delta)
equal(old_cost(col_major[None]-target[:,None]),_menu_cost(col_major,target,record_cost))
need(fallback==[True])
emit(native_path=True,other_layout_original=True)
def blocks():
    for j in range(len(keys)):yield np.arange(j,N,len(keys))
out=[arrays(),arrays()]
runners=[kernel(loop) for loop in (old_loop,new_loop)]
times=[]
for j,pos in enumerate(blocks()):
    dt=[0,0]
    for k in ([0,1] if j%2==0 else [1,0]):
        fn=runners[k]
        start=tick()
        fn(actions,pos,y,dev,*out[k],None)
        dt[k]=tick()-start
    times.append(dt)
for a,b in zip(*out):equal(a,b)
need(pins(out[0])==json.loads(prev.splitlines()[1])['output_sha'])
old_ns,new_ns=map(int,np.sum(times,axis=0))
emit(prior_ns=old_ns,candidate_ns=new_ns,ratio=old_ns/new_ns,saved_pct=100*(1-new_ns/old_ns),
     scaled_s=[n*len(keys)/1e9 for n in (old_ns,new_ns)],prior_candidate_output_sha=pins(out[0]),
     paired_ns_by_25_positions=[np.sum(times[i:i+25],axis=0).tolist() for i in range(0,len(keys),25)])
# Independent byte audit of all alternatives, with no extra trial inputs.
auditors=[kernel(loop,True) for loop in (old_loop,new_loop)]
audit=[arrays(),arrays()]
acc=[hashlib.sha256(),hashlib.sha256()]
count=0
for pos in blocks():
    held=[[],[]]
    for k,fn in enumerate(auditors):fn(actions,pos,y,dev,*audit[k],held[k])
    need(len(held[0])==len(held[1])==len(pos))
    for a,b in zip(*held):
        for m in (0,1):
            equal(a[m],b[m])
            acc[m].update(a[m].tobytes())
        count+=a[0].size
need(count==N*8*R)
for side in audit:
    for a,b in zip(side,out[0]):equal(a,b)
emit(byte_equal=True,each_cost_and_value_count=count,cost_sha=acc[0].hexdigest(),value_sha=acc[1].hexdigest(),
    selection_score_utility_entries_each=N*8,full_loop_scenario=N*len(keys))
