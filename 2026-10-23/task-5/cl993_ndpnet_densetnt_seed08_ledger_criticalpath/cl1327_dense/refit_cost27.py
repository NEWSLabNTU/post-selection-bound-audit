"""PC synthetic CL1327, T5 cwd. Time C18 lines 114-123 only, no fits or data.
Same WSL environment and CL1325 generated array/menu conventions as timing27.
A systematic 1/150 sample spans all 150 loop positions, not 150 full sweeps.
"""
from pathlib import Path
from time import monotonic_ns as tick
from types import SimpleNamespace
import hashlib, ast, sys, json, os, textwrap
import numpy as np
base=Path('cl1324_keyan10/dense/numeric_a02_r2')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pinned(p,h):
    if sha(p)!=h:raise ValueError('source digest')
    return p.read_text(encoding='utf8')
def emit(**v):print(json.dumps(v,sort_keys=True),flush=True)
src=pinned(base/'k6r3/refit19.py','e24dafdb8d20774ec25ce4048a435971403dc2e5ee4b315f5bc3bc53243acd1e')
code=base/'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298'
grid=pinned(code/'cl253_core.py','e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2')
mapping=pinned(code/'cl259_core.py','1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68')
def constant(n):
    return ast.literal_eval(next(s.value for s in ast.parse(grid).body if isinstance(s,ast.Assign) and getattr(s.targets[0],'id',None)==n))
k9=SimpleNamespace(LAM8=constant('LAM_GATED_B'),ALPHAS=constant('ALPHAS_B'))
if not ('LAM8 = K5.LAM_GATED_B' in mapping and 'ALPHAS = K5.ALPHAS_B' in mapping and len(k9.LAM8)==8 and len(k9.ALPHAS)==5):raise ValueError('grid')
# Source extraction. No import of a study runtime or of a study entry point.
snippet=textwrap.dedent(''.join(src.splitlines(True)[113:123]))
def make(split):
    lines=['def run(actions,pos,y,dev,chosen,scores,utility,spans):']
    cuts={115:0,117:1,120:2,122:3,124:4}
    for n,ln in enumerate(snippet.splitlines(),114):
        if split and n in cuts:lines.append('        t%d=tick()'%cuts[n])
        lines.append('    '+ln)
    if split:lines+=['        t4=tick()','        spans.append((t1-t0,t2-t1,t3-t2,t4-t3))']
    ns=dict(tick=tick,np=np,k9=k9)
    exec(compile(chr(10).join(lines),'refit19.py:L114-123','exec'),ns)
    return ns['run']
plain,split=make(False),make(True)
N=3247
total=5858
# Each eligible menu contains 31 D and 31*L R. O is excluded by reader_r2.
# L=30 is a feasible equal-width scenario, not an observed width.
L=30
R=31*L
remainder=3299254-total-N*(62+R)
if remainder%2 or not 0<=remainder<=62*(total-N):raise ValueError('width')
rng=np.random.default_rng(2500)
# 15 menu templates. Use the same normal-array family and <f8 coordinates.
templates=[dict(Y=rng.normal(size=(32+R,30,2)),kind=np.array([0]+[1]*31+[2]*R)) for i in range(15)]
actions=[templates[i%15] for i in range(N)]
y,dev=rng.normal(size=(2,N,30,2))
keys=[(s,v,a,al) for s in (20261006,20261007,20261008) for v in ('F0-29','F0-36-weight6') for a in range(5) for al in k9.ALPHAS]
if len(keys)!=150: raise ValueError('block count')
emit(source=sha(Path(__file__)),kernel_sha=hashlib.sha256(snippet.encode()).hexdigest(),machine=os.uname().release,
     python=sys.version,numpy=np.__version__,k9=vars(k9),L=L,rows=R,synthetic=True,windows=N,full_windows=N*len(keys),
     pair_norms_per_window=R*8*30,omitted_noneligible_slots=remainder//2)
def arrays():return [np.empty((N,8),dtype=t) for t in (int,float,float)]
out=[arrays(),arrays()]
elapsed=[0,0]
spans=[]
per=[]
for j,key in enumerate(keys):
    pos=np.arange(j,N,len(keys))
    dt=[0,0]
    for k in ([0,1] if j%2==0 else [1,0]):
        fn=(plain,split)[k]
        start=tick()
        fn(actions,pos,y,dev,*out[k],spans)
        dt[k]=tick()-start
        elapsed[k]+=dt[k]
    per.append((len(pos),*dt))
if len(spans)!=N or any(x.tobytes()!=z.tobytes() for x,z in zip(*out)):raise ValueError('timing parity')
sums=np.sum(spans,axis=0).tolist()
emit(blocks=len(keys),rows_per_block=[min(p[0] for p in per),max(p[0] for p in per)],plain_ns=elapsed[0],split_ns=elapsed[1],
     split_sections_ns=dict(zip(['paths_take_115_116','target_values_117_119','argmax_max_120_121','alt_utility_122_123'],sums)),
     split_loop_and_timer_ns=elapsed[1]-sum(sums),scaled_s=elapsed[0]*150/1e9,
     scaled_target_values_s=sums[1]*150/1e9,scaled_other_s=(elapsed[1]-sums[1])*150/1e9,
     evaluated_coefficients=N*8,projected_coefficients=N*8*150,byte_equal=True,
     output_sha=[hashlib.sha256(x.tobytes()).hexdigest() for x in out[0]],
     per_seed_view_plain_ns=[sum(p[1] for p in per[j:j+25]) for j in range(0,150,25)])
